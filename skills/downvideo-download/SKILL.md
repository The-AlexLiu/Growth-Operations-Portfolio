---
name: downvideo-download
description: Download public TikTok, Instagram and Facebook videos with DownVideo, optionally save preview images, and name individual files according to the user's rules. Use for link lists and material download tasks.
metadata:
  version: "1.0.0"
---
# DownVideo 素材下载助手

理解用户给出的链接、保存文件夹和命名规则，使用附带脚本下载真实文件。仅支持 TikTok、Instagram、Facebook 的公开链接。来源平台不可用时报告真实失败，不声称已下载。

## 执行环境与脚本路径

优先在 Codex 本地任务中执行，需要 Python 3.10+、网络访问和目标文件夹写入权限。其他客户端尚未完成兼容性验收。

先定位当前已加载的 SKILL.md；将它所在目录解析为 Skill 根目录，使用该目录下 `scripts/download.py` 的绝对路径。不得假设任务工作目录就是 Skill 目录。用户级安装默认位于 `~/.agents/skills/downvideo-download`；项目级安装也可能位于项目的 `.agents/skills`，以实际加载路径为准。对脚本、链接文件和保存文件夹的路径分别加引号，支持中文和空格。

## 使用流程

1. 从链接列表或分享文案提取链接，按首次出现顺序去重。保留原查询参数。只下载用户指定的链接，不扩展抓取账号主页。
2. 收集保存文件夹和命名规则。缺少文件夹时询问一次；命名默认 `{platform}_{index:03d}`。支持用户自定义文字、平台、序号、下载日期、原文件名和作品 ID，详见 [命名规则](references/naming.md)。不猜测作者、标题或发布日期。
3. 将链接写到任务工作目录中的文本文件，每行一条。使用 `python3 "<Skill 根目录>/scripts/download.py" --links "<链接文件绝对路径>" --output "<保存文件夹绝对路径>" --template "<规则>" --dry-run` 展示前三个命名示例。遇到规则有歧义或缺少字段时先询问；用户已明确授权下载且规则无歧义时直接执行。
4. 去掉 `--dry-run` 执行；用户要求预览图时加 `--preview`。超过十条时脚本按每批十条处理，顺序下载。429 自动等待，有限重试；不启动额外进程绕过限额。
5. 汇报实际完成的文件、失败条数和 CSV 清单位置。未提供预览图不影响视频成功。未完成文件不能称为已保存。不得覆盖已有文件。

示例：

```sh
python3 "/absolute/path/to/downvideo-download/scripts/download.py" --links "/absolute/path/to/links.txt" --output "/path/to/materials" --template '素材_{platform}_{index:03d}' --preview
```

脚本通过 DownVideo 接口解析，设置同源 Origin 是该接口的客户端协议要求，不是身份凭证。下载链接约十分钟过期，脚本逐条解析后立即保存。不要记录或公开临时签名下载地址；CSV 仅保留用户输入链接、状态和本地文件路径。

首次使用检查 Python 和网络权限。执行失败应说明原因和可行下一步，不更改系统安全设置或自动安装大型依赖。浏览器聊天无法访问本机文件夹时，提示需要本地执行环境，不宣称所有 AI 聊天客户端都能直接运行。
