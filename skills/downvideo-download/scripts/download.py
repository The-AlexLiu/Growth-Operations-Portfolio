#!/usr/bin/env python3
"""Sequential, bounded DownVideo downloads. Standard library only."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import string
import tempfile
import time
from datetime import datetime
from urllib.error import HTTPError
from urllib.parse import urlsplit, quote
from urllib.request import Request, urlopen

class DownloadError(RuntimeError):
    pass


API = 'https://downvideo.top'
HOSTS = {'tiktok.com': 'TikTok', 'instagram.com': 'Instagram', 'facebook.com': 'Facebook', 'fb.watch': 'Facebook'}
FIELDS = {'platform', 'index', 'date', 'original', 'id'}


def platform(url):
    u = urlsplit(url)
    if u.scheme != 'https' or u.username or u.password or u.port not in (None, 443):
        raise ValueError('仅接受支持平台的 HTTPS 链接')
    for host, name in HOSTS.items():
        if u.hostname == host or (u.hostname or '').endswith('.' + host):
            return name
    raise ValueError('不支持的平台')


def extract(text):
    found = re.findall(r'https?://[^\s<>"\u3000]+', text)
    links = list(dict.fromkeys(x.rstrip('.,;!?，。；！？、）)】]') for x in found))
    return links


def safe_name(value):
    value = re.sub(r'[\x00-\x1f\x7f/\\:*?"<>|]', '_', value).strip(' .')
    if not value or value in ('.', '..'):
        value = 'video'
    if value.split('.')[0].upper() in {'CON', 'PRN', 'AUX', 'NUL', *[f'COM{i}' for i in range(1, 10)], *[f'LPT{i}' for i in range(1, 10)]}:
        value = '_' + value
    # Bound UTF-8 bytes so long Chinese names remain valid on common filesystems.
    return value.encode('utf-8')[:150].decode('utf-8', 'ignore')


def validate_template(template):
    for _, field, spec, conversion in string.Formatter().parse(template):
        if field is not None and (field not in FIELDS or conversion or spec not in ('', '03d', '04d')):
            raise ValueError('命名规则包含不支持的字段或格式')
    template.format(platform='TikTok', index=1, date='20261008', original='video', id='123')


def stem(template, url, index, filename='original'):
    path = urlsplit(url).path
    match = re.search(r'/(?:video|reel|reels|p|videos)/([^/]+)', path)
    values = dict(platform=platform(url), index=index, date=datetime.now().strftime('%Y%m%d'),
                  original=Path(filename).stem, id=match.group(1) if match else hashlib.sha256(url.encode()).hexdigest()[:10])
    return safe_name(template.format(**values))


def suffix(filename, default):
    ext = Path(filename).suffix.lower()
    return ext if re.fullmatch(r'\.[a-z0-9]{2,5}', ext) else default


class Client:
    def __init__(self):
        self.next_call = 0

    def resolve(self, endpoint, url):
        for attempt in range(3):
            time.sleep(max(0, self.next_call - time.monotonic()))
            self.next_call = time.monotonic() + 6
            request = Request(API + endpoint, data=json.dumps({'url': url}).encode(),
                              headers={'Content-Type': 'application/json', 'Origin': API, 'User-Agent': 'DownVideo-Skill/1.0.0'})
            try:
                with urlopen(request, timeout=55) as response:
                    data = json.loads(response.read(1024 * 1024))
                return data
            except HTTPError as error:
                try:
                    detail = json.loads(error.read(65536))
                except (ValueError, OSError):
                    detail = {}
                if error.code == 429 and attempt < 2:
                    time.sleep(min(120, max(60, int(detail.get('retryAfter', 60)))))
                    continue
                raise RuntimeError(detail.get('code') or f'HTTP {error.code}') from None
        raise RuntimeError('重试次数已用尽')

    def save(self, item, kind, target):
        signed = item.get('id')
        if not isinstance(signed, str) or not signed:
            raise ValueError('缺少下载标识')
        request = Request(API + '/api/' + kind + '/' + quote(signed, safe=''), headers={'User-Agent': 'DownVideo-Skill/1.0.0'})
        fd, temporary = tempfile.mkstemp(prefix='.downvideo-', dir=target.parent)
        try:
            with os.fdopen(fd, 'wb') as output, urlopen(request, timeout=60) as response:
                total = 0
                while chunk := response.read(1024 * 1024):
                    output.write(chunk)
                    total += len(chunk)
                if not total:
                    raise ValueError('下载文件为空')
                expected = response.headers.get('Content-Length')
                if expected and total != int(expected):
                    raise ValueError('下载文件不完整')
            # Atomic creation without replacing existing files, even under races.
            os.link(temporary, target)
        except HTTPError as error:
            try:
                detail = json.loads(error.read(65536))
            except (ValueError, OSError):
                detail = {}
            raise DownloadError(detail.get('code') or f'HTTP {error.code}') from None
        finally:
            Path(temporary).unlink(missing_ok=True)


def free_stem(folder, base, video_ext, image_ext):
    candidate, number = base, 1
    while any((folder / (candidate + ext)).exists() for ext in {video_ext, image_ext}):
        number += 1
        candidate = f'{base}_{number}'
    return candidate


def run(links, folder, template, start=1, preview=False, client=None):
    folder.mkdir(parents=True, exist_ok=True)
    client = client or Client()
    rows = []
    fd, report = tempfile.mkstemp(prefix='download_results_', suffix='.csv', dir=folder)
    with os.fdopen(fd, 'w', encoding='utf-8-sig', newline='') as output:
        writer = csv.DictWriter(output, fieldnames=['index', 'source_url', 'type', 'status', 'file', 'error'])
        writer.writeheader()
        def record(index, source, kind, status, file='', error=''):
            row = dict(index=index, source_url=source, type=kind, status=status, file=str(file), error=str(error))
            rows.append(row)
            writer.writerow(row)
            output.flush()
        for position, url in enumerate(links):
            index = start + position
            if position % 10 == 0:
                print(f'批次 {position // 10 + 1}：最多 10 条', flush=True)
            try:
                platform(url)
                data = client.resolve('/api/resolve', url)
                media = data.get('media')
                if not isinstance(media, list) or not media:
                    raise ValueError('未返回可下载视频')
            except Exception as error:
                record(index, url, 'video', 'failed', error=str(error))
                continue
            artwork, artwork_error = None, ''
            if preview:
                try:
                    artwork = client.resolve('/api/resolve-preview', url).get('preview')
                except Exception as error:
                    artwork_error = str(error)
            for part, item in enumerate(media, 1):
                try:
                    ext = suffix(item.get('filename', ''), '.mp4')
                    image_ext = suffix((artwork or {}).get('filename', ''), '.jpg')
                    base = stem(template, url, index, item.get('filename', 'video'))
                    if len(media) > 1:
                        base += f'_{part:02d}'
                    base = free_stem(folder, base, ext, image_ext)
                    target = folder / (base + ext)
                    try:
                        client.save(item, 'download', target)
                    except DownloadError as error:
                        if str(error) not in ('download_expired', 'file_unavailable'):
                            raise
                        renewed = client.resolve('/api/resolve', url).get('media', [])
                        if len(renewed) != len(media):
                            raise ValueError('重新解析后文件数量变化，请重试此链接')
                        client.save(renewed[part - 1], 'download', target)
                    record(index, url, 'video', 'saved', target)
                except Exception as error:
                    record(index, url, 'video', 'failed', error=str(error))
                    continue
                if preview:
                    if artwork:
                        try:
                            image = folder / (base + image_ext)
                            try:
                                client.save(artwork, 'preview', image)
                            except DownloadError as error:
                                if str(error) not in ('download_expired', 'file_unavailable'):
                                    raise
                                renewed = client.resolve('/api/resolve-preview', url).get('preview')
                                if not renewed:
                                    raise ValueError('预览图已不可用')
                                client.save(renewed, 'preview', image)
                            record(index, url, 'preview', 'saved', image)
                        except Exception as error:
                            record(index, url, 'preview', 'failed', error=str(error))
                    else:
                        record(index, url, 'preview', 'unavailable', error=artwork_error or '来源未提供预览图')
    print(f'已保存 {sum(r["status"] == "saved" for r in rows)} 个文件；失败 {sum(r["status"] == "failed" for r in rows)} 项；清单：{report}', flush=True)
    return rows, Path(report)


def main():
    parser = argparse.ArgumentParser(description='DownVideo 批量下载与规则命名')
    parser.add_argument('--links', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--template', default='{platform}_{index:03d}')
    parser.add_argument('--start', type=int, default=1)
    parser.add_argument('--preview', action='store_true')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        validate_template(args.template)
        if args.start < 1:
            raise ValueError('起始序号必须大于零')
        links = extract(args.links.read_text(encoding='utf-8-sig'))
        if not links:
            raise ValueError('未找到链接')
        if args.dry_run:
            for i, url in enumerate(links[:3], args.start):
                try:
                    print(stem(args.template, url, i) + '.<来源扩展名>')
                except ValueError as error:
                    print(f'无效链接：{error}')
            return 0
        rows, _ = run(links, args.output.expanduser().resolve(), args.template, args.start, args.preview)
        return 1 if any(r['status'] == 'failed' for r in rows) else 0
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == '__main__':
    raise SystemExit(main())
