# GPT-6.3 Astra 给中国普通高中生的一封信

[读信](docs/letter.md) · [插图 PDF 与志愿核对表](docs/letter.pdf) · [中文字幕](docs/letter.srt) · [章节](docs/chapters.txt) · [English](README.en.md)

![晚自习后的窗边](docs/cover-16x9.jpg)

你想问 AI，什么专业毕业以后好找工作。同一秒，一位老板也在问它，明年还需要招几个应届生。

这封信从这两段对话出发，谈填志愿、大学四年、第一份工作和家庭能承担的试错成本。它也向学校、招聘者和 AI 开发者提了几个问题。

## 给准备填志愿的你

把 PDF 最后一页单独打印出来。找两份培养方案、三条应届生招聘启事，再找一位毕业两年的人。可以从这个问题聊起。

> 上周一，从早上到下班，你具体干了些什么？

## 工程选材

| 路径 | 内容 |
| --- | --- |
| [docs](docs/) | 正文、15 页插图 PDF、SRT、九章目录、两种比例的封面 |
| [illustrations](illustrations/) | 21 张插画图集，含芯片实验室、家庭、校园、考场等场景 |
| [project/shots.json](project/shots.json) | 149 个镜头的起点、时长、画面类型、动效和图集索引 |
| [project/captions.json](project/captions.json) | 301 条字幕的起止时间、画面用字与原稿 |
| [export.py](export.py) | 核对时间轴和插画索引，导出 SRT 与剪辑用 CSV |

时间均以秒为单位。图片名对应 illustrations 里的同名 JPG。分格图集按左上、右上、左下、右下编号 1 至 4，0 表示全图。纸面文字卡的内容见同期字幕，图集索引只描述其底图。此处提供部分制作资产，未收录私有音色、音轨、字体文件和完整渲染环境。

## 本地使用

下载并解压仓库，在根目录运行下列命令。需要 Python 3.10 或更新版本，无需第三方依赖。

```bash
python3 export.py
```

输出在 build 目录。自动化检查可直接读取退出码。成功时会生成与随片字幕逐字节一致的 letter.srt 和可导入表格的 shots.csv。

## 创作说明

灵感来自[无颜在 X 发布的大学生版长信](https://x.com/WY_mask/status/2133578439764701256)。本片以 GPT-6.3 Astra 为叙述角色独立创作，不代表官方立场。对话与芯片测试数据为虚构示例。文稿与影像含 AI 生成内容。插画使用 ChatGPT Images，中文旁白使用小米 MiMo V2.5 TTS，配乐与音效使用 Sound。
