#!/usr/bin/env python3
"""Offline video planning, side-by-side review and export checks. Python 3.9+."""
import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path


def number(s):
    try:
        n = Fraction(s)
        if n <= 0 or not math.isfinite(float(n)):
            raise ValueError()
        return n
    except (ValueError, ZeroDivisionError, OverflowError):
        raise argparse.ArgumentTypeError("请给出正数或分数，如 24 或 24000/1001") from None


def nonneg(s):
    n = int(s)
    if n < 0:
        raise argparse.ArgumentTypeError("数量不能为负数")
    return n


def nonnegative_time(s):
    n = float(s)
    if not math.isfinite(n) or n < 0:
        raise argparse.ArgumentTypeError("取样秒数应在片内")
    return n


def size_arg(s):
    try:
        w, h = map(int, s.lower().split('x'))
        if min(w, h) > 0:
            return w, h
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("画面尺寸示例 1920x1080")


def run(program, *args):
    exe = shutil.which(program)
    if not exe:
        raise ValueError(f"缺少 {program}，无法执行此项检查")
    result = subprocess.run([exe, "-v", "error", *map(str, args)],
                            capture_output=True, text=True, errors="replace")
    if result.returncode or result.stderr.strip():
        raise ValueError(f"{program} 执行异常 {result.stderr.strip()[-1400:]}")
    return result.stdout


def file_arg(value):
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        raise argparse.ArgumentTypeError(f"找不到本地文件 {value}")
    return path


def probe(path):
    info = json.loads(run("ffprobe", "-show_streams", "-show_format", "-of", "json", path))
    video = next((s for s in info["streams"] if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        raise ValueError(f"{path.name} 没有可检查的视频流")
    return info, video


def plan(args):
    count = args.seconds * args.fps
    n = math.floor(count + Fraction(1, 2))
    if n < 1:
        raise ValueError("时长不足一帧，请重新确认交付规格")
    print(f"恒定帧率 {args.fps}，取最近整帧数 {n}，编号 0–{n-1}，实际时长 {float(n/args.fps):.6f} 秒")
    if count != n:
        print("目标时长不落在帧边界，请按交付容差决定取整。")
    if args.seconds_per_frame:
        for cost in sorted(args.seconds_per_frame):
            print(f"实测每帧 {float(cost):g} 秒，预计单任务纯渲染 {float(n*cost/60):.2f} 分钟")
        print("未计入首次编译、资产准备、排队、转码及复核。")
    if args.mib_per_frame:
        print(f"一版图像序列约 {float(n*args.mib_per_frame/1024):.2f} GiB，不含缓存和其他版本。")
    if args.disk:
        free = shutil.disk_usage(args.disk).free / (1024 ** 3)
        print(f"{args.disk} 所在卷当前可用 {free:.2f} GiB")


def strip(args):
    if not 1 <= len(args.media) <= 2:
        raise ValueError("请提供一版或两版视频")
    if args.at is not None and args.offsets is not None:
        raise ValueError("--offsets 仅与 --on-frame 一起使用")
    if args.on_frame and len(args.on_frame) != len(args.media):
        raise ValueError("按输入顺序为每版视频各指定一个事件帧号，从 0 开始")
    points = args.at or args.offsets or [-4, -1, 0, 1, 4]
    if not 2 <= len(points) <= 8 or any(a >= b for a, b in zip(points, points[1:])):
        raise ValueError("请给出 2 到 8 个严格递增的取样秒数或偏移帧数")
    if args.on_frame and min(args.on_frame) + points[0] < 0:
        raise ValueError("最早的取样在首帧之前，请缩小负偏移")
    out = args.out.expanduser().absolute()
    if out.suffix.lower() != ".png" or out.exists() or out.is_symlink() or not out.parent.is_dir():
        raise ValueError("请在已有目录内指定新的 .png 文件，不覆盖已有文件")
    scale = ("scale=w='max(1,round(min(416,320*dar)))':h='max(1,round(min(320,416/dar)))',"
             "setsar=1,pad=416:320:(ow-iw)/2:(oh-ih)/2:color=0x16191b")
    with tempfile.TemporaryDirectory(prefix="shot-review-") as d:
        folder = Path(d)
        columns = len(points)
        for row, path in enumerate(args.media):
            print(f"第 {row+1} 行 {path.name}")
            if args.on_frame:
                # Count decoded frames, independent of nominal FPS, B-frames and seek rounding.
                indices = [args.on_frame[row] + offset for offset in points]
                print("实际请求帧号（从 0 开始）  " + " | ".join(map(str, indices)))
                select = "+".join(f"eq(n,{index})" for index in indices)
                run("ffmpeg", "-nostdin", "-n", "-xerror", "-i", path,
                    "-map", "0:V:0", "-vf", f"trim=end_frame={indices[-1]+1},select='{select}',{scale}",
                    "-fps_mode", "passthrough", "-frames:v", str(columns),
                    "-start_number", str(row*columns), "-threads", "1", folder/"%03d.png")
                for col, index in enumerate(indices):
                    tile = folder / f"{row*columns+col:03d}.png"
                    if not tile.is_file() or not tile.stat().st_size:
                        raise ValueError(f"{path.name} 取不到第 {index} 帧（从 0 开始）")
                continue
            for col, sec in enumerate(args.at):
                tile = folder / f"{row*columns+col:03d}.png"
                run("ffmpeg", "-nostdin", "-n", "-xerror", "-ss", f"{sec:.9f}", "-i", path,
                    "-map", "0:V:0", "-frames:v", "1", "-vf", scale,
                    "-threads", "1", tile)
                if not tile.is_file() or not tile.stat().st_size:
                    raise ValueError(f"{path.name} 在 {sec:g} 秒处没有可取的帧")
        run("ffmpeg", "-nostdin", "-n", "-xerror", "-start_number", "0", "-i", folder/"%03d.png",
            "-vf", f"tile={columns}x{len(args.media)}:padding=3:color=0x565c61",
            "-frames:v", "1", "-threads", "1", out)
    if args.on_frame:
        print("相对各自事件的帧数  " + " | ".join(f"{k:+d}" for k in points))
    else:
        print("从左到右的请求时间（秒）  " + " | ".join(f"{t:g}" for t in args.at))
    print(f"对照图 {out}。另按原速查看整个动作和声音。")


def check(args):
    info, video = probe(args.media)
    streams = info["streams"]
    audio = [s for s in streams if s["codec_type"] == "audio"]
    subs = [s for s in streams if s["codec_type"] == "subtitle"]
    dim = (video["width"], video["height"])
    problems = []
    duration = video.get("duration")
    container = info["format"].get("duration")
    print(f"视频流 {video['index']}  {dim[0]}×{dim[1]}  编码 {video.get('codec_name')}  "
          f"平均帧率 {video.get('avg_frame_rate')}  视频时长 {duration} 秒  封装时长 {container} 秒")
    for label, tracks in (("音轨", audio), ("字幕", subs)):
        print(label, len(tracks))
        for j, s in enumerate(tracks, 1):
            flags = s.get("disposition", {})
            print(f"  {j}  {s.get('codec_name')}  {s.get('tags',{}).get('language','-')}  "
                  f"默认 {flags.get('default',0)}  强制 {flags.get('forced',0)}  "
                  f"时长 {s.get('duration','未知')}")
    for label, actual, expected in (("编码画面尺寸",dim,args.size),
                                     ("音轨数",len(audio),args.audio),
                                     ("字幕轨数",len(subs),args.subtitles)):
        if expected is not None and actual != expected:
            problems.append(f"{label} 期望 {expected}，读到 {actual}")
    if args.audio_default is not None:
        actual = [i for i, s in enumerate(audio, 1) if s.get("disposition",{}).get("default")]
        if actual != [args.audio_default]:
            problems.append(f"默认音轨应仅为第 {args.audio_default} 条，读到 {actual}")
    if args.subs_off and any(s.get("disposition",{}).get(flag)
                             for s in subs for flag in ("default","forced")):
        problems.append("存在默认开启或强制显示的字幕轨")
    if args.seconds:
        tolerance = float(args.tolerance)
        for label, s in (("视频流", duration), ("封装", container)):
            if s in (None, "N/A"):
                problems.append(f"{label}缺少时长元数据，无法核对该项")
            elif abs(float(s)-float(args.seconds)) > tolerance + 1e-8:
                problems.append(f"{label}时长 {s} 秒超出目标 {float(args.seconds):g} ± {tolerance:g} 秒")

    # Passthrough avoids creating artificial duplicate frames when decoding.
    progress = run("ffmpeg", "-nostdin", "-xerror", "-nostats", "-progress", "pipe:1",
                   "-i", args.media, "-map", f"0:{video['index']}", "-map", "0:a?",
                   "-fps_mode", "passthrough", "-f", "null", "-")
    frames = [int(line.split("=",1)[1]) for line in progress.splitlines() if line.startswith("frame=")]
    if not frames or frames[-1] < 1 or "progress=end" not in progress:
        raise ValueError("未确认完整解码，不能判断通过")
    count = frames[-1]
    print(f"已解码第一路画面 {count} 帧及全部 {len(audio)} 条音频流")
    if args.frames is not None and count != args.frames:
        problems.append(f"期望 {args.frames} 帧，实际解码 {count} 帧")
    if args.cfr:
        # Inspect decoded presentation times. Do not infer uniform timing from the mean.
        frame_info = json.loads(run("ffprobe","-select_streams",str(video['index']),
                                   "-show_entries","frame=best_effort_timestamp",
                                   "-of","json",args.media)).get("frames",[])
        if len(frame_info)!=count or any("best_effort_timestamp" not in f for f in frame_info):
            problems.append("解码帧与显示时间戳数量不匹配，无法确认恒定帧率")
        else:
            pts = [int(f["best_effort_timestamp"]) for f in frame_info]
            tick = float(Fraction(video["time_base"]))
            period = 1 / float(args.cfr)
            diff = [abs((stamp-pts[0])*tick-i*period) for i,stamp in enumerate(pts)]
            limit = min(.49*period, max(tick*1.01, .00001))
            print(f"相对 {args.cfr} fps 的最大时间偏差 {max(diff):.7f} 秒")
            if len(pts) < 2 or any(b<=a for a,b in zip(pts,pts[1:])) or max(diff)>limit:
                problems.append(f"不能确认 {args.cfr} fps 恒定步进，请复查时间戳")
    print("未判定镜头美感、音画同步、字幕文意、播放器偏好或有意静止。")
    for problem in problems:
        print("不符  " + problem)
    if problems:
        return 1
    print("通过所选技术检查")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode",required=True)
    p=modes.add_parser("plan",help="按目标和实测单帧耗时估算规模")
    p.add_argument("--seconds",type=number,required=True)
    p.add_argument("--fps",type=number,required=True)
    p.add_argument("--seconds-per-frame",nargs="+",type=number)
    p.add_argument("--mib-per-frame",type=number)
    p.add_argument("--disk",type=Path,help="已存在的目标目录或文件")
    p.set_defaults(action=plan)
    p=modes.add_parser("strip",help="按相同秒数或各版事件帧生成对照图")
    p.add_argument("media",type=file_arg,nargs="+")
    points=p.add_mutually_exclusive_group(required=True)
    points.add_argument("--at",nargs="+",type=nonnegative_time,help="取样秒数")
    points.add_argument("--on-frame",nargs="+",type=nonneg,help="每版的事件帧号，从 0 开始")
    p.add_argument("--offsets",nargs="+",type=int,help="相对事件的帧数，默认 -4 -1 0 1 4")
    p.add_argument("--out",required=True,type=Path)
    p.set_defaults(action=strip)
    p=modes.add_parser("check",help="完整解码首个视频流和全部音频，按需核对规格")
    p.add_argument("media",type=file_arg)
    p.add_argument("--size",type=size_arg,help="编码尺寸，如 1920x1080")
    p.add_argument("--seconds",type=number)
    p.add_argument("--tolerance",type=nonnegative_time,default=.025,help="时长容差秒数，默认 0.025")
    p.add_argument("--frames",type=nonneg)
    p.add_argument("--cfr",type=number,help="仅限需检查恒定帧率的交付，支持 24000/1001")
    p.add_argument("--audio",type=nonneg)
    p.add_argument("--audio-default",type=nonneg,help="从 1 开始的默认音轨编号")
    p.add_argument("--subtitles",type=nonneg)
    p.add_argument("--subs-off",action="store_true")
    p.set_defaults(action=check)
    args=parser.parse_args()
    if getattr(args, "audio_default", None)==0:
        parser.error("默认音轨编号从 1 开始")
    try:
        return args.action(args) or 0
    except (OSError, ValueError, KeyError, ZeroDivisionError) as exc:
        print(f"检查未完成  {exc}",file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
