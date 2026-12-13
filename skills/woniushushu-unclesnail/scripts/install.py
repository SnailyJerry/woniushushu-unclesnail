"""Local Codex installation. No network and no file replacement."""
from pathlib import Path
import argparse
NAME = "woniushushu-unclesnail"
FILES = (
    "LICENSE", "NOTICE.md",
    "SKILL.md", "00-开始使用.html", "agents/openai.yaml", "assets/first-film.html", "assets/knot.js",
    "assets/woniushushu.svg", "scripts/install.py", "scripts/knot.cjs", "scripts/video_review.py",
    "references/四支新样片的拍法.md", "references/AI视频导演手册.md", "references/角色动画导演指南.md", "references/6.3-Astra视频实践调研.md",
)
def welcome(dst):
    print("双击打开使用指南  " + str(dst / "00-开始使用.html"))
    print("在 Codex 里打开要保存作品的项目。新建对话，发送下面这句话。")
    print("$woniushushu-unclesnail 用自带的《光的结》做 10 秒动画，主色橙红，绕行数 5。给我能双击打开的 HTML 和源码。能导出就附上 MP4，缺工具先告诉我。")
def main():
    arg=argparse.ArgumentParser(description="将码上开拍复制到 Codex 的 Skill 目录，不覆盖已有内容")
    arg.add_argument("--project",type=Path,help="仅安装到指定项目的 .agents/skills")
    opts=arg.parse_args()
    source=Path(__file__).resolve().parents[1]
    base=(opts.project or Path.home()).expanduser().resolve()
    if not base.is_dir():raise SystemExit("找不到目标项目目录")
    dst=base/".agents"/"skills"/NAME
    for name in FILES:
        p=source/name
        if not p.is_file() or p.is_symlink() or source not in p.resolve().parents:
            raise SystemExit("安装包不完整，请重新解压  "+name)
    if dst.is_symlink():raise SystemExit("已存在同名链接，保留原状")
    if dst.exists():
        same=all((dst/f).is_file() and (source/f).read_bytes()==(dst/f).read_bytes() for f in FILES)
        if not same:raise SystemExit("已存在不同版本，保留原状  "+str(dst))
        print("此版本已经安装  "+str(dst));welcome(dst);return
    dst.mkdir(parents=True,exist_ok=False)
    for name in FILES:
        target=dst/name
        target.parent.mkdir(exist_ok=True)
        with target.open("xb") as out:out.write((source/name).read_bytes())
        if target.read_bytes()!=(source/name).read_bytes():raise SystemExit("安装校验失败  "+str(target))
    print("安装完成  "+str(dst))
    welcome(dst)
if __name__=="__main__":main()
