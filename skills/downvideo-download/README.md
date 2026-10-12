# DownVideo Download Skill

将公开的 TikTok、Instagram、Facebook 作品链接保存到本机，按指定规则命名；可选保存预览图，并输出成功和失败 CSV。适合整理已获授权的达人素材、竞品研究参考和个人内容备份。

## 安装

需要 Node.js / npm 来运行以下安装命令；实际下载脚本使用 Python 3.10+ 标准库，无需额外 Python 依赖。

```sh
npx skills add The-AlexLiu/Growth-Operations-Portfolio --skill downvideo-download
```

在安装器中选择目标客户端和安装范围。已验证的运行环境为 Codex 本地任务；其他客户端能否执行本地 Python、访问网络和写入文件需要实际确认。普通浏览器聊天不能直接访问本机保存目录。

也可下载 [ZIP 安装包](https://raw.githubusercontent.com/The-AlexLiu/Growth-Operations-Portfolio/main/assets/downvideo/downvideo-download-1.0.0.zip)，解压后把整个 `downvideo-download` 文件夹放入客户端支持的 Skill 目录。

## 在本地 AI 客户端中使用

安装后，重新打开会话或刷新技能列表，再发送：

> 使用 downvideo-download，将下面这些公开作品链接下载到我指定的本地素材文件夹，按“素材_平台_三位序号”命名，同时保存可用的预览图。逐项保留失败原因，完成后给我 CSV 清单。

附上真实链接和保存目录即可。Skill 只处理指定链接，不自动扩展抓取账号。

## 直接运行脚本

先创建 UTF-8 的 `links.txt`，每行放一个作品链接。下列路径需替换为你实际的 Skill、链接文件和输出目录。

```sh
# 只检查前三个命名示例，不访问下载服务、不保存视频
python3 "/absolute/path/downvideo-download/scripts/download.py" \
  --links "/absolute/path/links.txt" \
  --output "/absolute/path/materials" \
  --template '素材_{platform}_{index:03d}' --dry-run

# 下载视频、可用的预览图和 CSV 清单
python3 "/absolute/path/downvideo-download/scripts/download.py" \
  --links "/absolute/path/links.txt" \
  --output "/absolute/path/materials" \
  --template '素材_{platform}_{index:03d}' --preview
```

命名字段及限制见 [命名规则](references/naming.md)。超过十条链接时逐批顺序处理；已有文件添加后缀，避免覆盖。限流时有限等待和重试，不通过并发绕过限额。

CSV 使用 UTF-8 BOM，字段为 `index, source_url, type, status, file, error`，可用 Excel / Google Sheets 打开。`saved` 表示文件写入完成；`failed` 保留原因；没有预览图时可记录 `unavailable`，不影响已成功的视频。CSV 包含输入链接和本地路径，分享前请自行检查。

## 服务依赖与验证范围

脚本将输入作品链接发送到 `https://downvideo.top` 的解析接口，再通过该服务保存文件。当前脚本无需账号或 API Key，但依赖 DownVideo 及上游平台的可用性、接口和限流策略。网站以开源 [cobalt](https://github.com/imputnet/cobalt) 提供上游解析能力；此包只包含本地客户端 Skill，不包含 cobalt 或网站后端。

仅下载公开可访问且有权保存的内容，不处理私密作品或绕过登录限制。公开链接不意味着拥有广告使用授权，投放前仍需确认素材使用权。

本次发布检查了 Skill 格式、脚本行为、命名预览和打包内容；没有重新验收三平台的真实视频下载，不承诺每个链接都可用。

[查看 Skill 指令](SKILL.md) · [DownVideo 项目案例](../../case-studies/downvideo.md) · [在线工具](https://downvideo.top/) · [反馈问题](https://github.com/The-AlexLiu/Growth-Operations-Portfolio/issues)
