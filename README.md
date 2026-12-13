# 码上开拍 · UncleSnail

用一句话让 Codex 在本地写代码拍短片。拿到成片，也拿到能改颜色、动作、镜头和节奏的源文件。

**[看 9 支样片](https://snailyjerry.github.io/woniushushu-unclesnail/)**　·　**[下载 Skill](https://snailyjerry.github.io/woniushushu-unclesnail/downloads/woniushushu-unclesnail.zip)**　·　**[打开开拍指南](https://snailyjerry.github.io/woniushushu-unclesnail/guide.html)**

[![四支样片实帧，左上为霓虹出逃，右上为苹果隧道，左下为拆开一秒，右下为锦鲤衔月](docs/media/showcase.jpg)](https://snailyjerry.github.io/woniushushu-unclesnail/media/intro.mp4)

[播放 24 秒宣传片](https://snailyjerry.github.io/woniushushu-unclesnail/media/intro.mp4) · 每支样片 10 秒，1080p，24 fps。画面、配乐和音效都由代码生成，制作这组样片无需调用视频生成模型。

## 先试一次改片

打开[同一台相机的两种配色](https://snailyjerry.github.io/woniushushu-unclesnail/#change)，暂停后切换「橘子汽水」和「薄荷海盐」。镜片停在同一个位置，机身的颜色和反光一起改变。两个版本共用同一套动画，只改了材质。

| 橘子汽水 | 薄荷海盐 |
| --- | --- |
| [![橙色相机](docs/media/camera.jpg)](https://snailyjerry.github.io/woniushushu-unclesnail/media/camera.mp4) | [![薄荷色相机](docs/media/mint.jpg)](https://snailyjerry.github.io/woniushushu-unclesnail/media/mint.mp4) |

也可以直接打开[光的结 · 动画实验室](https://snailyjerry.github.io/woniushushu-unclesnail/first-film.html)。拖动滑块，点「保存我的动画」，得到一份能离线播放、含源码的 HTML。只需浏览器。

## 在 Codex 里拍第一支片

1. [下载并完整解压安装包](https://snailyjerry.github.io/woniushushu-unclesnail/downloads/woniushushu-unclesnail.zip)。找到直接包含 `SKILL.md` 的 `woniushushu-unclesnail` 文件夹，双击里面的 `00-开始使用.html`。
2. 把该文件夹拖进 Codex，发送下面的安装指令。

> 请检查我提供的 woniushushu-unclesnail 文件夹，确认内容后安装到 ~/.agents/skills/woniushushu-unclesnail。保留已有的不同版本，告诉我安装位置。

3. 在保存作品的项目里新建对话，发送下面这句。

> $woniushushu-unclesnail 用自带的《光的结》做 10 秒动画，主色橙红，绕行数 5。给我能双击打开的 HTML 和源码。能导出就附上 MP4，缺工具先告诉我。

4. 打开第一版，在原对话里继续说。

> 保留第一版。颜色、绕行数和 10 秒时长不变，只把速度调到 0.5 倍。另存为第二版，给我两个版本的预览链接。

第二版在 10 秒里走过半个运动周期。内置示例默认无声。导出 MP4 需要 Node.js 18+、`@napi-rs/canvas` 和支持 libx264 的 FFmpeg。AI 助手和渲染算力可能产生费用。

<details><summary>手动安装或仅给当前项目安装</summary>

把整个文件夹复制到 `~/.agents/skills/`，或在解压后含 `SKILL.md` 的目录运行下面的命令，二选一。

```sh
# 当前用户
python3 scripts/install.py
# 仅安装到指定的已有项目，请换成你的项目路径
python3 scripts/install.py --project "/path/to/project"
```

安装脚本只复制本地文件，遇到不同版本会停止。Windows 可用 `py` 代替 `python3`。如果找不到 Skill，请检查是否重复嵌套了同名文件夹，然后重启 Codex。克隆本仓库的用户请先进入 [Skill 目录](skills/woniushushu-unclesnail)。

</details>

## 从成片找到代码

Skill 自带《光的结》。其余样片和宣传片的工程可[单独下载](https://snailyjerry.github.io/woniushushu-unclesnail/downloads/UncleSnail-studio.zip)。解压后从[分镜与复现](studio/分镜与复现.md)开始。每个镜头都列出了时间点、动作和可调参数。

| 样片 | 先看哪里 | 源码 |
| --- | --- | --- |
| [苹果隧道](https://snailyjerry.github.io/woniushushu-unclesnail/?film=apple) | 小虫钻出果皮时，洞口透出天空 | [Blender](studio/src/apple.py) |
| [霓虹出逃](https://snailyjerry.github.io/woniushushu-unclesnail/?film=rush) | 跑车从霓虹隧道冲进落日 | [Canvas](studio/src/rush.js) |
| [拆开一秒](https://snailyjerry.github.io/woniushushu-unclesnail/?film=hour) | 机械表分成六层再合拢 | [Blender](studio/src/hour.py) |
| [锦鲤衔月](https://snailyjerry.github.io/woniushushu-unclesnail/?film=koi) | 鱼尾比鱼头晚半拍转弯 | [Canvas](studio/src/koi.js) |
| [远星潮汐](https://snailyjerry.github.io/woniushushu-unclesnail/?film=tide) | 星环在水面的倒影 | [C++17](studio/src/tide.cpp) |
| [借一点光](https://snailyjerry.github.io/woniushushu-unclesnail/?film=glow) | 蜗牛的视线跟随萤火虫 | [Blender](studio/src/glow.py) |
| [口袋相机](https://snailyjerry.github.io/woniushushu-unclesnail/?film=camera) | 四组镜片沿光轴归位 | [Blender](studio/src/camera.py) |
| [海风列车](https://snailyjerry.github.io/woniushushu-unclesnail/?film=train) | 近处花草和远处雪峰的速度差 | [Canvas](studio/src/train.js) |
| [光的结](https://snailyjerry.github.io/woniushushu-unclesnail/?film=knot) | 光轨侧转时收成一束 | [JavaScript](studio/src/knot.js) |

[下载高清合集、离线展厅与宣传片](https://github.com/SnailyJerry/woniushushu-unclesnail/releases/tag/v1.0.0) · [查看声音合成脚本](studio/src/score.py)

## 一起改进

欢迎[报告问题](https://github.com/SnailyJerry/woniushushu-unclesnail/issues/new)或提交改动。请附系统、复现步骤、预期效果与实际结果。画面问题请加上样片名和秒数。提交前请去掉个人路径、凭证及无权公开的素材。

代码和 Skill 文档采用 [MIT 许可](LICENSE)。头像、品牌、样片、剧照和成品音频保留权利，允许下载和本地体验。详见[许可范围](NOTICE.md)。

[蜗牛叔叔 · woniushushu](https://github.com/SnailyJerry)
