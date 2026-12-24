#!/usr/bin/env python3
"""
douyin-ai-commerce-skill v2.0 — 480p Draft Video Runner & Cost Estimator

Zero third-party dependencies (Python 3 standard library only).
Supports:
  - byteplus-seedance-flash : BytePlus ModelArk Seedance 2.6 Flash (480p ~$0.040/s)
  - fal-kling-45            : fal.ai Kling 4.5 Preview Image-to-Video (480p $0.066/s)

Safety gate:
  Runs in --dry-run mode by default. Pass --execute explicitly after checking
  the printed USD cost estimate to send real paid API requests.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

PROVIDERS: Dict[str, Dict[str, Any]] = {
    "byteplus-seedance-flash": {
        "display_name": "BytePlus ModelArk Seedance 2.6 Flash",
        "model": "dreamina-seedance-2-6-flash-261215",
        "env_key": "ARK_API_KEY",
        "base_url": "https://ark.ap-southeast.bytepluses.com/api/v3/contents/generations/tasks",
        "price_per_sec_480p": 0.040,
        "price_per_sec_1080p": 0.163,
        "min_sec": 4,
        "max_sec": 30,
        "note": "官网标价 480p 含 20% 折扣约 $0.040/秒，支持多张 reference_image 与原生声音。",
    },
    "fal-kling-45": {
        "display_name": "fal.ai Kling 4.5 Preview (Image-to-Video)",
        "model": "kling/v4.5-preview/image-to-video",
        "env_key": "FAL_KEY",
        "base_url": "https://queue.fal.run/kling/v4.5-preview/image-to-video",
        "price_per_sec_480p": 0.066,
        "price_per_sec_1080p": 0.246,
        "min_sec": 3,
        "max_sec": 45,
        "note": "fal 公开 API 实测 480p 草稿 $0.066/秒（官方网页草稿约 $0.014/秒，API 不享网页价）；返回 draft_id 14 天内可升级 1080p。",
    },
}


def load_shots(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or "shots" not in data or not isinstance(data["shots"], list):
        raise ValueError("shots JSON 必须包含数组字段 'shots'")
    return data


def is_http_url(value: str) -> bool:
    return value.startswith("http://") or value.startswith("https://") or value.startswith("data:")


def validate_shots(data: Dict[str, Any], provider_key: str) -> List[str]:
    cfg = PROVIDERS[provider_key]
    warnings: List[str] = []
    for idx, shot in enumerate(data["shots"], start=1):
        sid = shot.get("id", f"shot_{idx:02d}")
        dur = int(shot.get("duration_sec", 0))
        if dur < cfg["min_sec"] or dur > cfg["max_sec"]:
            warnings.append(
                f"[{sid}] duration_sec={dur} 超出 {provider_key} 支持范围 ({cfg['min_sec']}–{cfg['max_sec']}s)"
            )
        if not shot.get("prompt", "").strip():
            warnings.append(f"[{sid}] 缺少 prompt 字段")
        refs = shot.get("reference_images", [])
        if not refs:
            warnings.append(f"[{sid}] 未绑定参考图（建议至少传入角色表图或商品锚点图以防变形/换脸）")
        for ref in refs:
            if not is_http_url(ref):
                warnings.append(
                    f"[{sid}] 参考图 '{ref}' 不是公网 URL 或 data URI；正式 --execute 前请上传到对象存储/图床"
                )
    return warnings


def build_byteplus_payload(shot: Dict[str, Any], ratio: str, resolution: str) -> Dict[str, Any]:
    media: List[Dict[str, str]] = [{"type": "text", "text": shot["prompt"].strip()}]
    refs = shot.get("reference_images", [])
    if shot.get("first_frame_url"):
        media.append({"type": "first_frame", "url": shot["first_frame_url"]})
    for url in refs:
        media.append({"type": "reference_image", "url": url})
    return {
        "model": PROVIDERS["byteplus-seedance-flash"]["model"],
        "media": media,
        "seconds": str(int(shot["duration_sec"])),
        "size": resolution,
        "ratio": ratio,
        "generate_audio": bool(shot.get("generate_audio", True)),
        "watermark": False,
    }


def build_fal_kling_payload(shot: Dict[str, Any], resolution: str) -> Dict[str, Any]:
    refs = shot.get("reference_images", [])
    start_url = shot.get("first_frame_url") or (refs[0] if refs else None)
    payload: Dict[str, Any] = {
        "prompt": shot["prompt"].strip(),
        "duration": int(shot["duration_sec"]),
        "resolution": resolution,
    }
    if start_url:
        payload["start_image_url"] = start_url
    if shot.get("end_image_url"):
        payload["end_image_url"] = shot["end_image_url"]
    return payload


def http_json(url: str, method: str = "GET", headers: Optional[Dict[str, str]] = None, body: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    req_headers = {"Accept": "application/json"}
    if headers:
        req_headers.update(headers)
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        req_headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=req_headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code} 请求失败 ({url}): {detail}") from e


def download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "douyin-ai-commerce-skill/2.0"})
    with urllib.request.urlopen(req, timeout=180) as resp, dest.open("wb") as out:
        shutil.copyfileobj(resp, out)


def run_byteplus_shot(shot: Dict[str, Any], ratio: str, resolution: str, api_key: str, poll_sec: int) -> Dict[str, Any]:
    base = PROVIDERS["byteplus-seedance-flash"]["base_url"]
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = build_byteplus_payload(shot, ratio=ratio, resolution=resolution)
    created = http_json(base, method="POST", headers=headers, body=payload)
    task_id = created.get("id")
    if not task_id:
        raise RuntimeError(f"未返回任务 id: {created}")
    print(f"  -> 任务已提交 id={task_id}，等待渲染...")
    while True:
        status_resp = http_json(f"{base}/{task_id}", method="GET", headers=headers)
        state = str(status_resp.get("status", "")).lower()
        if state in {"succeeded", "completed"}:
            video_url = (status_resp.get("content") or {}).get("video_url")
            return {"task_id": task_id, "video_url": video_url, "raw": status_resp}
        if state in {"failed", "cancelled", "expired"}:
            raise RuntimeError(f"任务失败 ({task_id}): {status_resp}")
        time.sleep(poll_sec)


def run_fal_kling_shot(shot: Dict[str, Any], resolution: str, api_key: str, poll_sec: int) -> Dict[str, Any]:
    base = PROVIDERS["fal-kling-45"]["base_url"]
    headers = {"Authorization": f"Key {api_key}"}
    payload = build_fal_kling_payload(shot, resolution=resolution)
    queued = http_json(base, method="POST", headers=headers, body=payload)
    status_url = queued.get("status_url")
    response_url = queued.get("response_url")
    request_id = queued.get("request_id", "unknown")
    if not status_url or not response_url:
        raise RuntimeError(f"fal 队列返回缺少 status_url/response_url: {queued}")
    print(f"  -> 队列已提交 request_id={request_id}，等待渲染...")
    while True:
        st = http_json(status_url, method="GET", headers=headers)
        state = str(st.get("status", "")).upper()
        if state == "COMPLETED":
            res = http_json(response_url, method="GET", headers=headers)
            video_url = (res.get("video") or {}).get("url")
            draft_id = res.get("draft_id")
            return {"request_id": request_id, "draft_id": draft_id, "video_url": video_url, "raw": res}
        if state in {"FAILED", "CANCELLED"}:
            raise RuntimeError(f"fal 任务失败 ({request_id}): {st}")
        time.sleep(poll_sec)


def extract_qc_frames(video_path: Path, frames_dir: Path, duration_sec: int) -> List[Path]:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("  ! 未检测到 ffmpeg，跳过自动抽帧（可手动安装 brew install ffmpeg）")
        return []
    frames_dir.mkdir(parents=True, exist_ok=True)
    # 抽头、中、尾 3 个关键验收帧，核查换脸、商品变形、多指与边缘白线
    timestamps = [
        max(0.2, round(duration_sec * 0.15, 2)),
        max(0.5, round(duration_sec * 0.50, 2)),
        max(0.8, round(duration_sec * 0.85, 2)),
    ]
    outputs: List[Path] = []
    for i, ts in enumerate(timestamps, start=1):
        out_img = frames_dir / f"{video_path.stem}_qc_{i}_t{ts}s.jpg"
        cmd = [
            ffmpeg, "-y", "-loglevel", "error",
            "-ss", str(ts), "-i", str(video_path),
            "-frames:v", "1", "-q:v", "2", str(out_img),
        ]
        subprocess.run(cmd, check=False)
        if out_img.exists():
            outputs.append(out_img)
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(
        description="抖音 AI 带货 480p 草稿算账与批量试跑脚本（默认 --dry-run 不扣费）"
    )
    parser.add_argument("--shots", required=True, help="结构化分镜 JSON 文件路径（参考 examples/thermos-shots.json）")
    parser.add_argument(
        "--provider",
        choices=list(PROVIDERS.keys()),
        default="byteplus-seedance-flash",
        help="视频 API 渠道（默认 byteplus-seedance-flash）",
    )
    parser.add_argument("--resolution", choices=["480p", "1080p"], default="480p", help="分辨率档位（强烈建议先 480p 草稿验收）")
    parser.add_argument("--output-dir", default="output", help="草稿视频与验收帧输出目录")
    parser.add_argument("--poll-seconds", type=int, default=6, help="异步任务轮询间隔秒数")
    parser.add_argument("--dry-run", action="store_true", help="仅做参数检查与美元预算预估（默认行为）")
    parser.add_argument("--execute", action="store_true", help="显式确认发起真实付费 API 请求")
    parser.add_argument("--extract-frames", action="store_true", help="下载草稿后自动调用 ffmpeg 每段抽 3 帧验收")
    args = parser.parse_args()

    shots_path = Path(args.shots)
    data = load_shots(shots_path)
    cfg = PROVIDERS[args.provider]
    rate = cfg["price_per_sec_480p"] if args.resolution == "480p" else cfg["price_per_sec_1080p"]
    ratio = data.get("aspect_ratio", "9:16")
    shots = data["shots"]

    total_sec = sum(int(s.get("duration_sec", 0)) for s in shots)
    total_usd = total_sec * rate
    total_cny = total_usd * 7.25

    print("=" * 68)
    print(f"项目：{data.get('project_name', shots_path.stem)}")
    print(f"渠道：{cfg['display_name']}  |  画幅：{ratio}  |  档位：{args.resolution}")
    print(f"单价参考：${rate:.3f}/秒  |  {cfg['note']}")
    print("-" * 68)
    for idx, s in enumerate(shots, start=1):
        sid = s.get("id", f"shot_{idx:02d}")
        dur = int(s.get("duration_sec", 0))
        cost = dur * rate
        refs = len(s.get("reference_images", []))
        title = s.get("title", "")
        print(f"  {idx:02d}. [{sid}] {title:<18} | {dur:>2d}s | 参考图 {refs} 张 | 约 ${cost:.3f}")
    print("-" * 68)
    print(f"合计：{len(shots)} 段 / {total_sec} 秒  =>  预估约 ${total_usd:.3f}（约 ¥{total_cny:.2f}，按 7.25 汇率折算）")
    if args.resolution == "1080p":
        draft_usd = total_sec * cfg["price_per_sec_480p"]
        print(f"提示：当前选的是 1080p 终渲染；先跑 480p 草稿只需约 ${draft_usd:.3f}，强烈建议草稿验收通过再升清晰度。")
    print("=" * 68)

    warnings = validate_shots(data, args.provider)
    if warnings:
        print("\n[检查发现以下待修正项]")
        for w in warnings:
            print(f"  - {w}")

    if not args.execute or args.dry_run:
        print("\n当前为安全干跑模式（未发送任何付费请求）。")
        print(f"确认预算并把参考图换成公网 URL 后，配置环境变量 {cfg['env_key']} 并加 --execute 即可正式跑草稿。")
        return 0

    if any("不是公网 URL" in w for w in warnings):
        print("\n错误：存在非公网 URL 的参考图路径，已阻止发起付费请求。请先上传参考图并替换 shots.json 中的链接。", file=sys.stderr)
        return 2

    api_key = os.environ.get(cfg["env_key"], "").strip()
    if not api_key:
        print(f"\n错误：未检测到环境变量 {cfg['env_key']}，请先执行 export {cfg['env_key']}=你的密钥", file=sys.stderr)
        return 2

    out_root = Path(args.output_dir)
    drafts_dir = out_root / "drafts"
    frames_dir = out_root / "qc_frames"
    manifest: List[Dict[str, Any]] = []

    for idx, shot in enumerate(shots, start=1):
        sid = shot.get("id", f"shot_{idx:02d}")
        dur = int(shot["duration_sec"])
        print(f"\n[{idx}/{len(shots)}] 正在提交 {sid} ({dur}s, {args.resolution})...")
        if args.provider == "byteplus-seedance-flash":
            result = run_byteplus_shot(shot, ratio=ratio, resolution=args.resolution, api_key=api_key, poll_sec=args.poll_seconds)
        else:
            result = run_fal_kling_shot(shot, resolution=args.resolution, api_key=api_key, poll_sec=args.poll_seconds)

        video_url = result.get("video_url")
        saved_video = None
        qc_imgs: List[str] = []
        if video_url:
            saved_video = drafts_dir / f"{sid}_{args.resolution}.mp4"
            download_file(video_url, saved_video)
            print(f"  -> 已下载：{saved_video}")
            if args.extract_frames:
                frames = extract_qc_frames(saved_video, frames_dir, dur)
                qc_imgs = [str(p) for p in frames]
                if qc_imgs:
                    print(f"  -> 已抽 3 张验收帧：{frames_dir}")

        manifest.append(
            {
                "id": sid,
                "duration_sec": dur,
                "provider": args.provider,
                "resolution": args.resolution,
                "video_url": video_url,
                "draft_id": result.get("draft_id"),
                "local_video": str(saved_video) if saved_video else None,
                "qc_frames": qc_imgs,
            }
        )

    manifest_path = out_root / f"run_manifest_{args.provider}_{args.resolution}.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n全部完成！任务清单已保存：{manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
