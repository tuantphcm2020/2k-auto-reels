#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
2K Auto Reels Cloud — GitHub Actions Runner v2.3
Nâng cấp v1.1:
- Hỗ trợ Logo Ảnh PNG/WebP/JPG tách nền (giải mã trực tiếp từ Cloudflare KV) & Logo Chữ
- Hỗ trợ chỉnh Độ mờ Logo (Opacity 10-100%), Kích thước Logo (Scale 8-38%) và Vị trí Bay xung quanh (bounce DVD)
- Sửa lớp phủ Gradient đáy thành dải chuyển sắc mượt thật sự (sinh ảnh PNG alpha gradient 0% -> 74% không cần thêm thư viện)
- Khi để trống Logo Chữ & không có Logo Ảnh -> không chèn bất kỳ chữ nào lên video
- Bộ lọc xóa sạch Link Shopee/URL 2 lớp cho Tiêu đề (trước khi đưa AI, cấm trong prompt & quét lại lần cuối kể cả khi tắt AI hoặc AI lỗi)
- Tự cắt 2 khung hình video gửi Gemini Vision viết tiêu đề chuẩn sản phẩm nếu tiêu đề gốc trống hoặc chỉ có link
- Tách độc lập hoàn toàn Chế độ Đổi giọng nói (Edge-TTS Nam/Nữ/Trẻ/Trầm, giữ nguyên nội dung) và Nút Hiện/Tắt phụ đề
- Nâng cấp chất lượng v1.4: Hỗ trợ xuất 2K (1440x2560), mở trần tải yt-dlp lên 2560px, phóng nét Lanczos + Unsharp + chuẩn nén CRF 18 (-preset faster) cho 1080p & 2K
- Nâng cấp phụ đề v1.5: Xuất trực tiếp file .ASS chuẩn độ phân giải (PlayResX/PlayResY khớp 720p/1080p/2K), tùy chỉnh kiểu (viền không nền / bóng mềm / nền mờ trong suốt / nền tối), màu chữ, cỡ chữ (12-36) và vị trí dọc (15%-92%)
- Vá khẩn cấp chống đăng nhầm video lạ v1.6-v1.7:
  + Cấm tuyệt đối gọi PA2 Render cho mọi link Facebook (tránh PA2 cào nhầm video gợi ý trên feed)
  + Hỗ trợ Cookie Facebook phụ (tự động nhận diện Netscape .txt, JSON Cookie-Editor, hoặc chuỗi c_user;xs)
  + Thử đa cổng Facebook có khóa đối chiếu Video ID chặt chẽ: URL gốc -> watch/?v=ID -> plugins/video.php (embed) -> bóc JSON đúng khung ID
- Nâng cấp v1.8:
  + Tự giải mã link rút gọn Facebook (/share/r/, /share/v/, fb.watch) để lấy Video ID chính xác & báo rõ nguyên nhân lỗi link (không báo nhầm 'Cookie hết hạn')
  + AI nhìn chuỗi khung hình theo mốc giây để tự tạo kịch bản phụ đề & lồng tiếng Edge-TTS cho video chỉ có nhạc nền (b3.visual_narration)
- Nâng cấp v1.9 (AI xem trực tiếp video MP4 nén 480p cho video chỉ có nhạc nền):
  + Nén đoạn video sang MP4 480p (2-3 fps, bỏ tiếng, CRF 32, kích thước chẵn tuyệt đối) để Gemini xem trọn vẹn chuyển động & chữ trên hình
  + Cơ chế 3 tầng tự dự phòng: Gửi inline MP4 (<=12MB) -> Tự chuyển Gemini Files API (chờ ACTIVE + tự xóa file sau khi xong) -> Dự phòng cắt 4-10 ảnh JPEG
  + Tự khử chồng lấn mốc thời gian giữa các câu phụ đề để chữ hiển thị và giọng đọc mượt mà hơn
- Nâng cấp v2.0 (Chống chết hàng loạt khi Cookie Facebook phụ bị khóa/Checkpoint):
  + Tự động chạy không Cookie trước cho video công khai (bảo vệ nick phụ ít bị quét khóa & vẫn đăng bình thường khi nick phụ die)
  + Chỉ gọi Cookie nick phụ khi Facebook chặn IP/đòi đăng nhập, sau đó tự dự phòng thêm cổng không Cookie cuối cùng
  + Tự nhận diện chính xác khi Cookie nick phụ bị redirect sang /checkpoint hoặc /login để cảnh báo đúng lỗi về Telegram
- Nâng cấp v2.1 (Chống treo Edge-TTS 45 giây/câu trên IP GitHub Actions):
  + Gắn bộ giới hạn timeout cứng 10 giây + Ngắt mạch tức thì (Circuit Breaker): nếu câu 1 bị Microsoft Edge-TTS chặn IP/đóng kết nối sẽ bỏ qua hẳn Edge-TTS từ câu 2 trở đi (giảm từ 5-7 phút xuống 2-4 giây)
  + Tự điều chỉnh cao độ & tốc độ bằng FFmpeg cho giọng dự phòng gTTS để vẫn phân biệt rõ 4 kiểu giọng (Nữ / Nữ trẻ / Nam / Nam trầm)
- Nâng cấp v2.2 (Hệ thống giọng tiếng Việt tự nhiên 4 tầng — KHÔNG bị chặn IP GitHub Actions):
  + Tầng 1: Gemini Native TTS (gemini-2.5-flash-preview-tts) dùng ngay dàn Gemini API Key sẵn có — giọng review cực tự nhiên, đủ 4 tông Nam/Nữ/Trẻ/Trầm, xoay vòng key + tự ngắt khi hết quota
  + Tầng 2: Piper Neural TTS Offline (vi_VN-vais1000-medium) chạy trực tiếp trên CPU GitHub Actions — 0đ, không giới hạn lượt, không bao giờ bị chặn IP
  + Tầng 3: Edge-TTS dự phòng (ngắt mạch cứng 8 giây)
  + Tầng 4: gTTS dự phòng an toàn cuối cùng (có tinh chỉnh 4 tông giọng bằng FFmpeg)
- Nâng cấp v2.3 (Chạy tạo giọng Gemini TTS song song đa luồng — nhanh gấp 3-4 lần & chống lệch giọng):
  + Tổng hợp song song 2-4 câu thoại cùng lúc (ThreadPoolExecutor), chia đều lên các Gemini API Key và giữ nguyên thứ tự mốc thời gian
  + Tăng timeout Gemini TTS lên 35 giây + tự thử lại 1 lượt khi gặp nghẽn mạng tạm thời -> tránh rơi 1-2 câu lẻ sang Piper gây lệch tông giọng
  + Khóa an toàn đa luồng (threading.Lock) cho bộ đếm xoay vòng Key, ngắt mạch và bước tải model Piper Offline
"""

import asyncio
import base64
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
import wave
import zlib
from typing import Any, Dict, List, Optional, Tuple

import requests
import yt_dlp

GRAPH_VER = "v21.0"
GRAPH_BASE = f"https://graph.facebook.com/{GRAPH_VER}"
CHROME_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

WORKER_URL = os.environ.get("WORKER_URL", "").strip().rstrip("/")
RUNNER_SECRET = os.environ.get("RUNNER_SECRET", "").strip()
JOB_IDS_INPUT = os.environ.get("JOB_IDS", "").strip()


_LOG_LOCK = threading.Lock()


def log(msg: str) -> None:
    with _LOG_LOCK:
        print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def find_vn_font() -> str:
    candidates = [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for p in candidates:
        if os.path.isfile(p):
            return p
    return ""


def escape_drawtext(s: str) -> str:
    return (
        str(s or "")
        .replace("\\", "\\\\")
        .replace(":", "\\:")
        .replace("'", "\\'")
        .replace("%", "\\%")
        .replace("\n", " ")
        .strip()
    )


def escape_sub_path(path: str) -> str:
    return path.replace("\\", "/").replace(":", "\\:").replace("'", "\\'")


def create_smooth_bottom_gradient_png(out_path: str, height: int = 384, max_alpha: int = 190) -> str:
    """
    Sinh nhanh 1 file ảnh PNG RGBA 1xH có dải chuyển sắc mượt (alpha 0 ở trên -> max_alpha ở sát đáy)
    bằng thư viện chuẩn Python (zlib + struct), không cần Pillow.
    """
    h = max(32, int(height))
    rows = bytearray()
    for y in range(h):
        ratio = y / max(1, h - 1)
        # Đường cong mượt (mờ nhẹ ở mép trên, đậm dần ở đáy để nổi chữ/sub)
        alpha = int(round(max_alpha * (ratio ** 1.45)))
        alpha = max(0, min(255, alpha))
        # Filter byte 0 + 1 RGBA pixel (0, 0, 0, alpha)
        rows.extend((0, 0, 0, 0, alpha))

    def _chunk(ctype: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack("!I", len(data)) + ctype + data + struct.pack("!I", crc)

    ihdr = struct.pack("!IIBBBBB", 1, h, 8, 6, 0, 0, 0)  # 1xH, 8-bit RGBA
    idat = zlib.compress(bytes(rows), level=6)
    png_bytes = b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")
    with open(out_path, "wb") as f:
        f.write(png_bytes)
    return out_path


def decode_data_url_image(data_url: str, work_dir: str) -> str:
    """Giải mã data:image/...;base64,... thành file ảnh tạm cho FFmpeg overlay."""
    s = str(data_url or "").strip()
    if not s:
        return ""
    m = re.match(r"^data:image/(png|webp|jpeg|jpg);base64,(.+)$", s, re.I | re.S)
    if not m:
        return ""
    ext = m.group(1).lower().replace("jpeg", "jpg")
    b64_data = re.sub(r"\s+", "", m.group(2))
    try:
        raw = base64.b64decode(b64_data)
        if len(raw) < 64 or len(raw) > 250_000:
            return ""
        out_p = os.path.join(work_dir, f"page_logo.{ext}")
        with open(out_p, "wb") as f:
            f.write(raw)
        return out_p
    except Exception:
        return ""


def ffprobe_video(mp4_path: str) -> Dict[str, Any]:
    out = {"ok": False, "duration": 0.0, "width": 0, "height": 0, "has_audio": False}
    try:
        pr = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration:stream=codec_type,width,height",
                "-of", "json", mp4_path,
            ],
            capture_output=True, text=True, timeout=20,
        )
        info = json.loads(pr.stdout or "{}")
        dur = float((info.get("format") or {}).get("duration") or 0)
        for s in info.get("streams") or []:
            if s.get("codec_type") == "video" and not out["width"]:
                out["width"] = int(s.get("width") or 0)
                out["height"] = int(s.get("height") or 0)
            elif s.get("codec_type") == "audio":
                out["has_audio"] = True
        out["duration"] = dur
        out["ok"] = bool(out["width"] > 0 and dur >= 1.5)
    except Exception as exc:
        log(f"ffprobe warn: {exc}")
    return out


# =============================================================================
# 1. TẢI VIDEO NGUỒN AN TOÀN v1.6 (CHỐNG TUYỆT ĐỐI TẢI NHẦM VIDEO LẠ / FEED)
# =============================================================================
def extract_expected_video_id(url: str) -> Tuple[str, str]:
    """
    Trích xuất (platform, expected_id) từ URL video gốc để đối chiếu sau khi tải.
    Trả về ("", "") nếu là link rút gọn chưa giải mã (VD: /share/r/..., v.douyin.com/...).
    """
    u = str(url or "").strip()
    low = u.lower()

    # Facebook Reels / Videos / Watch
    if any(d in low for d in ("facebook.com", "fb.watch", "fb.com")):
        for pat in (
            r"/reel/(\d{6,})",
            r"/videos/(?:[^/?#]+/)?(\d{6,})",
            r"[?&]v=(\d{6,})",
            r"/story\.php\?[^#]*story_fbid=(\d{6,})",
        ):
            m = re.search(pat, u, re.I)
            if m:
                return "facebook", m.group(1)
        return "facebook", ""

    # TikTok
    if "tiktok.com" in low:
        m = re.search(r"/(?:video|photo)/(\d{8,})", u, re.I)
        return "tiktok", (m.group(1) if m else "")

    # Douyin
    if "douyin.com" in low or "iesdouyin.com" in low:
        m = re.search(r"/(?:video|note)/(\d{8,})|[?&]modal_id=(\d{8,})", u, re.I)
        return "douyin", ((m.group(1) or m.group(2)) if m else "")

    # YouTube Shorts / Watch
    if "youtube.com" in low or "youtu.be" in low:
        m = re.search(r"(?:/shorts/|youtu\.be/|[?&]v=)([A-Za-z0-9_-]{11})", u)
        return "youtube", (m.group(1) if m else "")

    # Instagram Reels / Post
    if "instagram.com" in low:
        m = re.search(r"/(?:reel|reels|p)/([A-Za-z0-9_-]{5,})", u)
        return "instagram", (m.group(1) if m else "")

    return "", ""


def is_blocked_non_video_url(url: str) -> bool:
    """Chặn link bán hàng Shopee/rút gọn aff bị dán nhầm sang cột link video nguồn."""
    low = str(url or "").strip().lower()
    if any(d in low for d in ("s.shopee.vn/", "shp.ee/", "mycollection.shop/", "atplink.com/", "kol.eco/")):
        return True
    if "shopee.vn/" in low and not any(k in low for k in ("/video", "sv.shopee", "universal-link")):
        return True
    return False


def _clean_temp_downloads(work_dir: str, out_mp4: str) -> None:
    for fn in os.listdir(work_dir):
        if fn.startswith("ydl_src.") or fn == os.path.basename(out_mp4):
            try:
                os.remove(os.path.join(work_dir, fn))
            except Exception:
                pass


def prepare_fb_cookie_file(raw_cookies: str, work_dir: str) -> Tuple[str, Dict[str, str]]:
    """
    Chuẩn hóa Cookie Facebook phụ thành file Netscape cookies.txt cho yt-dlp và dict cho requests.
    Hỗ trợ tự động cả 3 định dạng phổ biến:
    1) Netscape HTTP Cookie File (Get cookies.txt LOCALLY)
    2) JSON array (Cookie-Editor / EditThisCookie)
    3) Chuỗi header thô (c_user=...; xs=...; datr=...)
    """
    s = str(raw_cookies or "").strip()
    if not s:
        return "", {}

    cookie_rows: List[Tuple[str, str, str, str, str, str, str]] = []
    cookie_dict: Dict[str, str] = {}

    # Định dạng 1: JSON array
    if s.startswith("[") or s.startswith("{"):
        try:
            parsed = json.loads(s)
            if isinstance(parsed, dict) and isinstance(parsed.get("cookies"), list):
                parsed = parsed["cookies"]
            if isinstance(parsed, list):
                for c in parsed:
                    if not isinstance(c, dict):
                        continue
                    name = str(c.get("name") or "").strip()
                    val = str(c.get("value") or "").strip()
                    if not name:
                        continue
                    dom = str(c.get("domain") or ".facebook.com").strip()
                    if not dom.startswith("."):
                        dom = "." + dom
                    path = str(c.get("path") or "/").strip() or "/"
                    sec = "TRUE" if c.get("secure", True) else "FALSE"
                    exp = str(int(float(c.get("expirationDate") or c.get("expiry") or (time.time() + 86400 * 180))))
                    cookie_rows.append((dom, "TRUE", path, sec, exp, name, val))
                    cookie_dict[name] = val
        except Exception:
            pass

    # Định dạng 2: Netscape cookies.txt (các dòng cách nhau bằng Tab)
    if not cookie_rows and ("\t" in s or "# Netscape" in s):
        for ln in s.splitlines():
            line = ln.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) >= 7:
                dom, inc_sub, path, sec, exp, name, val = parts[:7]
                cookie_rows.append((dom, inc_sub, path, sec, exp, name, val))
                cookie_dict[name.strip()] = val.strip()

    # Định dạng 3: Chuỗi cookie header thô (c_user=123; xs=abc; ...)
    if not cookie_rows and "=" in s:
        exp_default = str(int(time.time() + 86400 * 180))
        for part in re.split(r"[;\n]+", s):
            p = part.strip()
            if "=" not in p:
                continue
            k, v = p.split("=", 1)
            k, v = k.strip(), v.strip()
            if k and v and re.fullmatch(r"[A-Za-z0-9_.-]+", k):
                cookie_rows.append((".facebook.com", "TRUE", "/", "TRUE", exp_default, k, v))
                cookie_dict[k] = v

    if not cookie_rows:
        return "", {}

    ck_path = os.path.join(work_dir, "fb_cookies.txt")
    with open(ck_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("# Netscape HTTP Cookie File\n")
        for row in cookie_rows:
            f.write("\t".join(row) + "\n")
    return ck_path, cookie_dict


def _download_via_ytdlp(
    target_url: str,
    expected_plat: str,
    expected_id: str,
    work_dir: str,
    out_mp4: str,
    cookie_file: str = "",
) -> Tuple[str, str]:
    _clean_temp_downloads(work_dir, out_mp4)
    tmpl = os.path.join(work_dir, "ydl_src.%(ext)s")
    ydl_opts: Dict[str, Any] = {
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "playlist_items": "1",
        "socket_timeout": 25,
        "retries": 2,
        "outtmpl": tmpl,
        "merge_output_format": "mp4",
        "http_headers": {"User-Agent": CHROME_UA, "Accept-Language": "vi-VN,vi;q=0.9,en;q=0.8"},
        "format": (
            "bestvideo[ext=mp4][height<=2560]+bestaudio[ext=m4a]/"
            "bestvideo[height<=2560]+bestaudio/best[ext=mp4]/best"
        ),
    }
    if cookie_file and os.path.isfile(cookie_file) and expected_plat == "facebook":
        ydl_opts["cookiefile"] = cookie_file

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(target_url, download=False)
        if not info:
            raise RuntimeError("yt-dlp không đọc được thông tin video.")

        if info.get("_type") == "playlist" or ("entries" in info and info["entries"] is not None):
            entries = [e for e in (info.get("entries") or []) if e]
            if len(entries) != 1:
                raise RuntimeError(
                    f"Link nguồn trỏ về danh sách/feed ({len(entries)} video) thay vì 1 video đơn lẻ — đã chặn để tránh đăng nhầm!"
                )
            info = entries[0]

        got_id = str(info.get("id") or "").strip()
        got_webpage = str(info.get("webpage_url") or "")
        if expected_id and got_id:
            if expected_id not in got_id and got_id not in expected_id and expected_id not in got_webpage:
                raise RuntimeError(
                    f"CHẶN AN TOÀN: Video tải về có ID ({got_id}) KHÔNG KHỚP với ID gốc ({expected_id})!"
                )

        if expected_plat == "facebook" and got_webpage:
            low_wp = got_webpage.lower()
            if any(bad in low_wp for bad in ("/login", "/checkpoint", "/reels/?", "facebook.com/?")):
                raise RuntimeError("Link Facebook bị chuyển hướng về trang chủ/đăng nhập — đã chặn tránh lấy video lạ!")

        mode_lbl = "có Cookie" if ydl_opts.get("cookiefile") else "không Cookie"
        log(f"[yt-dlp • {mode_lbl}] Xác minh khớp video ID={got_id or 'N/A'} | Đang tải MP4...")
        ydl.process_ie_result(info, download=True)
        title = str(info.get("description") or info.get("title") or "").strip()

    for fn in os.listdir(work_dir):
        if fn.startswith("ydl_src.") and fn.endswith((".mp4", ".mkv", ".webm", ".mov")):
            cand = os.path.join(work_dir, fn)
            if os.path.getsize(cand) > 20000:
                shutil.move(cand, out_mp4)
                probe = ffprobe_video(out_mp4)
                if probe["ok"]:
                    log(f"[yt-dlp] Tải thành công ({probe['width']}x{probe['height']}, {probe['duration']:.1f}s)")
                    return out_mp4, title

    raise RuntimeError("yt-dlp tải xong nhưng không tạo được file MP4 hợp lệ.")


def _extract_id_scoped_fb_stream_url(html_text: str, expected_id: str) -> str:
    """
    Chỉ bóc link luồng MP4 (browser_native_hd_url / playable_url_quality_hd / playable_url)
    nằm SÁT NGAY CẠNH đúng expected_id trong HTML Facebook — tuyệt đối KHÔNG bốc link video gợi ý khác trên trang!
    """
    if not html_text or not expected_id:
        return ""
    id_pat = re.compile(rf'(?:"id"|"video_id"|"videoId")\s*:\s*"{re.escape(expected_id)}"')
    url_keys = (
        "browser_native_hd_url",
        "playable_url_quality_hd",
        "hd_src_no_ratelimit",
        "hd_src",
        "browser_native_sd_url",
        "playable_url",
        "sd_src_no_ratelimit",
        "sd_src",
    )
    for m in id_pat.finditer(html_text):
        # Chỉ tìm trong cửa sổ hẹp 3.500 ký tự xung quanh đúng node chứa expected_id
        lo = max(0, m.start() - 600)
        hi = min(len(html_text), m.end() + 3500)
        chunk = html_text[lo:hi]
        for key in url_keys:
            um = re.search(rf'"{key}"\s*:\s*"(https?:\\?/\\?/[^"]+)"', chunk)
            if um:
                raw_u = um.group(1).replace("\\/", "/").replace("\\u0025", "%").replace("\\u0026", "&")
                if raw_u.startswith("http") and ".mp4" in raw_u.lower():
                    return raw_u
    return ""


def _download_fb_strict_html(expected_id: str, cookie_dict: Optional[Dict[str, str]], work_dir: str, out_mp4: str) -> Tuple[str, str]:
    """Dự phòng bóc trực tiếp HTML Facebook CÓ KHÓA CHẶT ĐÚNG ID (không bao giờ lấy video gợi ý)."""
    if not expected_id:
        raise RuntimeError("Không có Video ID rõ ràng để bóc HTML an toàn.")
    headers = {
        "User-Agent": CHROME_UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "vi-VN,vi;q=0.9,en;q=0.8",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
    }
    urls_to_try = [
        f"https://www.facebook.com/watch/?v={expected_id}",
        f"https://www.facebook.com/reel/{expected_id}/",
        f"https://www.facebook.com/plugins/video.php?href={urllib.parse.quote(f'https://www.facebook.com/reel/{expected_id}/', safe='')}",
    ]
    use_ck = bool(cookie_dict)
    mode_lbl = "có Cookie" if use_ck else "không Cookie"
    saw_checkpoint = False
    for page_u in urls_to_try:
        try:
            r = requests.get(page_u, headers=headers, cookies=(cookie_dict if use_ck else None), timeout=25, allow_redirects=True)
            final_u = str(getattr(r, "url", "") or "").lower()
            if use_ck and any(bad in final_u for bad in ("/checkpoint", "/login", "login_attempt")):
                saw_checkpoint = True
                continue
            if not r.ok or not r.text:
                continue
            if use_ck and ("/checkpoint/" in r.text[:4000].lower() or "checkpoint_interstitial" in r.text[:8000].lower()):
                saw_checkpoint = True
                continue
            stream_u = _extract_id_scoped_fb_stream_url(r.text, expected_id)
            if not stream_u:
                continue
            log(f"[FB-Strict • {mode_lbl}] Khớp luồng MP4 của đúng ID={expected_id}, đang tải...")
            _clean_temp_downloads(work_dir, out_mp4)
            with requests.get(stream_u, headers={"User-Agent": CHROME_UA, "Referer": "https://www.facebook.com/"}, stream=True, timeout=90) as resp:
                if resp.ok:
                    with open(out_mp4, "wb") as f:
                        for chunk in resp.iter_content(chunk_size=131072):
                            if chunk:
                                f.write(chunk)
            if os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 20000:
                probe = ffprobe_video(out_mp4)
                if probe["ok"]:
                    tm = re.search(r'<meta[^>]+property="og:title"[^>]+content="([^"]+)"', r.text)
                    title = (tm.group(1) if tm else "").strip()
                    if title.lower() in ("facebook", "video", "reels"):
                        title = ""
                    log(f"[FB-Strict • {mode_lbl}] Tải thành công đúng ID={expected_id} ({probe['width']}x{probe['height']}, {probe['duration']:.1f}s)")
                    return out_mp4, title
        except Exception:
            continue
    if saw_checkpoint:
        raise RuntimeError("CHECKPOINT_COOKIE: Cookie nick Facebook phụ đang bị chuyển hướng sang Checkpoint/Đăng nhập!")
    raise RuntimeError(f"FB-Strict ({mode_lbl}) không tìm thấy luồng MP4 khớp chính xác ID gốc.")


def _download_via_pa2(source_url: str, pa2_url: str, expected_plat: str, expected_id: str, work_dir: str, out_mp4: str) -> Tuple[str, str]:
    _clean_temp_downloads(work_dir, out_mp4)
    log(f"[PA2] Đang bóc tách nguồn qua PA2 ({pa2_url})...")
    r = requests.post(f"{pa2_url}/api/extract", json={"url": source_url}, timeout=55)
    d = r.json() if r.ok else {}
    if not (d.get("ok") and (d.get("localPath") or d.get("videoUrl"))):
        raise RuntimeError(f"PA2 trả lỗi: {d.get('message') or d.get('error') or f'HTTP {r.status_code}'}")

    pa2_meta_blob = " ".join(str(d.get(k) or "") for k in ("id", "videoId", "canonicalUrl", "resolvedUrl", "sourceUrl", "url"))
    if expected_id:
        pa2_found_ids = re.findall(r"\b\d{10,22}\b", pa2_meta_blob)
        if pa2_found_ids and expected_id not in pa2_found_ids:
            raise RuntimeError(
                f"CHẶN AN TOÀN PA2: Server PA2 trả về ID ({pa2_found_ids[0]}) KHÔNG KHỚP ID gốc ({expected_id})!"
            )

    title = str(d.get("title") or "").strip()
    if d.get("localPath"):
        dl_url = pa2_url + d["localPath"]
    else:
        qs = urllib.parse.urlencode({
            "u": d["videoUrl"],
            "ref": d.get("referer") or "",
            "ua": d.get("ua") or "",
        })
        dl_url = f"{pa2_url}/api/proxy?{qs}"

    log("[PA2] Đang tải file MP4 từ PA2...")
    with requests.get(dl_url, stream=True, timeout=90) as resp:
        if resp.ok:
            with open(out_mp4, "wb") as f:
                for chunk in resp.iter_content(chunk_size=131072):
                    if chunk:
                        f.write(chunk)
    if os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 20000:
        probe = ffprobe_video(out_mp4)
        if probe["ok"]:
            log(f"[PA2] Tải thành công ({probe['width']}x{probe['height']}, {probe['duration']:.1f}s)")
            return out_mp4, title

    raise RuntimeError("PA2 không trả được file MP4 hợp lệ.")


def download_source_video(source_url: str, pa2_url: str, work_dir: str, fb_cookies_raw: str = "") -> Tuple[str, str]:
    """
    Trả về (local_mp4_path, extracted_title).
    Quy trình an toàn tuyệt đối v1.7:
    - Chặn link bán hàng Shopee nạp nhầm làm link video.
    - Với FACEBOOK: CẤM TUYỆT ĐỐI gửi sang PA2 Render (nguyên nhân chính gây tải nhầm video gợi ý lạ!).
      Thay vào đó chạy lần lượt:
      1) yt-dlp URL gốc (có Cookie FB phụ nếu đã nạp) + đối chiếu Video ID
      2) yt-dlp watch/?v=ID và plugins/video.php (embed) + đối chiếu Video ID
      3) Bóc HTML khóa chặt đúng node chứa expected_id
    - Với DOUYIN: ưu tiên PA2 trước rồi yt-dlp.
    - Với TikTok/YouTube/Instagram: ưu tiên yt-dlp trước (có đối chiếu ID) rồi dự phòng PA2.
    """
    src = str(source_url or "").strip()
    log(f"Link video nguồn: {src}")
    if is_blocked_non_video_url(src):
        raise RuntimeError("Link nguồn là link bán hàng Shopee (không phải link video) — đã chặn!")

    out_mp4 = os.path.join(work_dir, "source.mp4")
    expected_plat, expected_id = extract_expected_video_id(src)
    log(f"Nhận diện nền tảng={expected_plat or 'khác'} | Expected Video ID={expected_id or '(rút gọn)'}")

    fb_cookie_file, fb_cookie_dict = ("", {})
    if expected_plat == "facebook" and fb_cookies_raw:
        fb_cookie_file, fb_cookie_dict = prepare_fb_cookie_file(fb_cookies_raw, work_dir)
        log(f"Cookie Facebook phụ: {'ĐÃ NẠP (' + str(len(fb_cookie_dict)) + ' trường)' if fb_cookie_file else 'không hợp lệ'}")

    # NHÁNH RIÊNG CHO FACEBOOK v2.0 — CẤM GỌI PA2 100% + TỰ DỰ PHÒNG KHÔNG COOKIE!
    if expected_plat == "facebook":
        # Nếu là link rút gọn (/share/r/..., /share/v/..., fb.watch/...) chưa thấy Video ID -> giải mã redirect lấy ID thật!
        if not expected_id:
            for ck_try in (None, fb_cookie_dict if fb_cookie_dict else None):
                try:
                    rr = requests.get(
                        src,
                        headers={"User-Agent": CHROME_UA, "Accept-Language": "vi-VN,vi;q=0.9,en;q=0.8"},
                        cookies=ck_try,
                        timeout=15,
                        allow_redirects=True,
                    )
                    resolved_u = str(rr.url or "").strip()
                    if resolved_u and resolved_u != src:
                        _, res_id = extract_expected_video_id(resolved_u)
                        if res_id:
                            expected_id = res_id
                            log(f"[FB Redirect] Giải mã link rút gọn thành công -> ID={expected_id}")
                            src = f"https://www.facebook.com/reel/{expected_id}/"
                            break
                except Exception:
                    pass
                if not fb_cookie_dict:
                    break

        watch_u = f"https://www.facebook.com/watch/?v={expected_id}" if expected_id else ""
        embed_u = (
            f"https://www.facebook.com/plugins/video.php?href={urllib.parse.quote(f'https://www.facebook.com/reel/{expected_id}/', safe='')}"
            if expected_id
            else ""
        )

        fb_errs: List[str] = []
        cookie_checkpoint_hit = False

        # TẦNG 1: Thử tải KHÔNG COOKIE trước (URL gốc + Embed công khai)
        # -> Bảo vệ nick Facebook phụ đỡ bị Facebook quét khóa & vẫn đăng bình thường ngay cả khi Cookie phụ bị khóa!
        no_ck_fast = [src]
        if embed_u and embed_u not in no_ck_fast:
            no_ck_fast.append(embed_u)
        for idx, cand_u in enumerate(no_ck_fast, 1):
            try:
                log(f"[FB Không-Cookie {idx}/{len(no_ck_fast)}] Thử yt-dlp: {cand_u[:85]}")
                return _download_via_ytdlp(cand_u, "facebook", expected_id, work_dir, out_mp4, cookie_file="")
            except Exception as exc:
                msg = str(exc)
                fb_errs.append(f"NoCK{idx}:{msg[:90]}")
                if "CHẶN AN TOÀN" in msg:
                    raise RuntimeError(msg)

        # TẦNG 2: Nếu không Cookie bị Facebook chặn IP / đòi đăng nhập và có Cookie nick phụ -> chạy đủ 3 cổng + Strict CÓ Cookie
        if fb_cookie_file:
            ck_candidates = [src]
            if watch_u and watch_u not in ck_candidates:
                ck_candidates.append(watch_u)
            if embed_u and embed_u not in ck_candidates:
                ck_candidates.append(embed_u)

            for idx, cand_u in enumerate(ck_candidates, 1):
                try:
                    log(f"[FB Có-Cookie {idx}/{len(ck_candidates)}] Thử yt-dlp: {cand_u[:85]}")
                    return _download_via_ytdlp(cand_u, "facebook", expected_id, work_dir, out_mp4, cookie_file=fb_cookie_file)
                except Exception as exc:
                    msg = str(exc)
                    fb_errs.append(f"CK{idx}:{msg[:90]}")
                    if "CHẶN AN TOÀN" in msg:
                        raise RuntimeError(msg)
                    if any(k in msg.lower() for k in ("checkpoint", "trang chủ/đăng nhập", "login required", "must log in")):
                        cookie_checkpoint_hit = True
                        log("[FB Có-Cookie] Phát hiện Cookie phụ có dấu hiệu bị khóa/Checkpoint -> chuyển nhanh sang dự phòng không Cookie!")
                        break

            if expected_id and not cookie_checkpoint_hit:
                try:
                    return _download_fb_strict_html(expected_id, fb_cookie_dict, work_dir, out_mp4)
                except Exception as exc:
                    msg = str(exc)
                    fb_errs.append(f"StrictCK:{msg[:90]}")
                    if "CHECKPOINT_COOKIE" in msg:
                        cookie_checkpoint_hit = True

        # TẦNG 3: Dự phòng cuối KHÔNG COOKIE (watch/?v=ID + FB-Strict không Cookie)
        if watch_u and watch_u not in no_ck_fast:
            try:
                log(f"[FB Dự phòng Không-Cookie] Thử yt-dlp: {watch_u[:85]}")
                return _download_via_ytdlp(watch_u, "facebook", expected_id, work_dir, out_mp4, cookie_file="")
            except Exception as exc:
                msg = str(exc)
                fb_errs.append(f"NoCKWatch:{msg[:90]}")
                if "CHẶN AN TOÀN" in msg:
                    raise RuntimeError(msg)

        if expected_id:
            try:
                return _download_fb_strict_html(expected_id, None, work_dir, out_mp4)
            except Exception as exc:
                fb_errs.append(f"StrictNoCK:{str(exc)[:90]}")

        first_err = fb_errs[0] if fb_errs else "No video found"
        err_low = " ".join(fb_errs).lower()
        if not fb_cookie_file:
            ck_hint = "Facebook đang chặn IP máy chủ GitHub / yêu cầu đăng nhập cho Reel này — hãy dán Cookie nick Facebook phụ vào tab ⚙️ Cấu hình."
        elif cookie_checkpoint_hit or any(k in err_low for k in ("checkpoint", "must log in", "login required", "registered users")):
            ck_hint = "⚠️ Cookie nick Facebook phụ đang bị khóa/Checkpoint (và chế độ dự phòng không Cookie cũng bị FB chặn cho bài này) — hãy thay Cookie nick phụ mới!"
        else:
            ck_hint = "Link video gốc không tải được cả ở chế độ Không Cookie lẫn Có Cookie (bài có thể đã xóa, riêng tư/nhóm kín hoặc nick phụ bị khóa)."
        raise RuntimeError(f"{ck_hint} ({first_err})")

    pa2_enabled = bool(pa2_url and pa2_url.startswith("http") and pa2_url.lower() not in ("off", "none", "disabled"))
    prefer_pa2_first = pa2_enabled and expected_plat == "douyin"

    errs: List[str] = []
    if prefer_pa2_first:
        try:
            return _download_via_pa2(src, pa2_url, expected_plat, expected_id, work_dir, out_mp4)
        except Exception as exc:
            errs.append(f"PA2: {str(exc)[:110]}")
            log(f"PA2 Douyin lỗi ({str(exc)[:100]}), thử yt-dlp...")
        try:
            return _download_via_ytdlp(src, expected_plat, expected_id, work_dir, out_mp4)
        except Exception as exc:
            errs.append(f"yt-dlp: {str(exc)[:110]}")
    else:
        try:
            return _download_via_ytdlp(src, expected_plat, expected_id, work_dir, out_mp4)
        except Exception as exc:
            err_s = str(exc)
            errs.append(f"yt-dlp: {err_s[:120]}")
            if "CHẶN AN TOÀN" in err_s or "danh sách/feed" in err_s:
                raise RuntimeError(err_s)
            log(f"yt-dlp không tải được ({err_s[:100]}), thử dự phòng PA2...")

        if pa2_enabled:
            try:
                return _download_via_pa2(src, pa2_url, expected_plat, expected_id, work_dir, out_mp4)
            except Exception as exc:
                errs.append(f"PA2: {str(exc)[:110]}")

    raise RuntimeError("Không tải được video nguồn an toàn (" + " | ".join(errs) + ").")


# =============================================================================
# 2. GEMINI AI (XOAY VÒNG KEY + VIẾT TIÊU ĐỀ + XOAY BÌNH LUẬN + B3 SPEECH-TO-SRT)
# =============================================================================
GEMINI_MODELS = [
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-3.1-flash-lite",
    "gemini-3.5-flash-lite",
    "gemini-3-flash-preview",
]
_DISCOVERED_MODELS_CACHE: Dict[str, List[str]] = {}


def _discover_gemini_models(key: str) -> List[str]:
    if key in _DISCOVERED_MODELS_CACHE:
        return _DISCOVERED_MODELS_CACHE[key]
    try:
        r = requests.get(
            f"https://generativelanguage.googleapis.com/v1beta/models?key={urllib.parse.quote(key)}&pageSize=100",
            timeout=10,
        )
        if r.ok:
            skip = ("embedding", "aqa", "imagen", "veo", "tts", "audio", "live", "robotics", "computer-use", "image", "deep-research", "learnlm", "gemma")
            ranked = []
            for m in (r.json() or {}).get("models") or []:
                if "generateContent" not in (m.get("supportedGenerationMethods") or []):
                    continue
                name = str(m.get("name") or "").replace("models/", "")
                low = name.lower()
                if "gemini" not in low or any(b in low for b in skip):
                    continue
                sc = 100 if "flash" in low else (30 if "pro" in low else 0)
                if "flash-lite" in low:
                    sc += 20
                vm = re.search(r"gemini-(\d+)(?:\.(\d+))?", low)
                if vm:
                    sc += int(vm.group(1)) * 25 + int(vm.group(2) or 0) * 4
                if "preview" in low or "exp" in low:
                    sc -= 8
                if sc > 0:
                    ranked.append((sc, name))
            ranked.sort(key=lambda x: x[0], reverse=True)
            picked = [n for _, n in ranked[:6]]
            if picked:
                _DISCOVERED_MODELS_CACHE[key] = picked
                return picked
    except Exception:
        pass
    _DISCOVERED_MODELS_CACHE[key] = list(GEMINI_MODELS)
    return _DISCOVERED_MODELS_CACHE[key]


def call_gemini(
    keys: List[str],
    parts: List[Dict[str, Any]],
    json_mode: bool = False,
    timeout: int = 40,
) -> str:
    if not keys:
        return ""
    payload: Dict[str, Any] = {"contents": [{"parts": parts}]}
    if json_mode:
        payload["generationConfig"] = {"temperature": 0.25, "maxOutputTokens": 4096, "responseMimeType": "application/json"}
    else:
        payload["generationConfig"] = {"temperature": 0.65, "maxOutputTokens": 512}

    for key in keys:
        models = _discover_gemini_models(key)
        for model in models:
            try:
                r = requests.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={urllib.parse.quote(key)}",
                    json=payload,
                    timeout=timeout,
                )
                if r.status_code == 413:
                    return ""
                rj = r.json() if r.content else {}
                text = (((rj.get("candidates") or [{}])[0].get("content") or {}).get("parts") or [{}])[0].get("text") or ""
                if r.ok and text:
                    return text.strip()
                if r.status_code in (401, 403):
                    break
            except Exception:
                continue
    return ""


def call_gemini_with_video_file(
    keys: List[str],
    mp4_path: str,
    prompt: str,
    json_mode: bool = True,
    timeout: int = 120,
) -> str:
    """
    Tải video MP4 nén lên Gemini Files API (giao thức resumable), chờ trạng thái ACTIVE,
    gọi generateContent bằng ĐÚNG API Key đã upload, và LUÔN xóa file trên máy chủ Gemini trong khối finally.
    """
    if not keys or not mp4_path or not os.path.isfile(mp4_path):
        return ""
    file_size = os.path.getsize(mp4_path)
    if file_size < 10_000 or file_size > 45_000_000:
        return ""

    gen_cfg = (
        {"temperature": 0.25, "maxOutputTokens": 4096, "responseMimeType": "application/json"}
        if json_mode
        else {"temperature": 0.65, "maxOutputTokens": 512}
    )

    for key in keys:
        qkey = urllib.parse.quote(key)
        file_name = ""
        try:
            # 1. Khởi tạo phiên upload resumable
            r_start = requests.post(
                f"https://generativelanguage.googleapis.com/upload/v1beta/files?key={qkey}",
                headers={
                    "X-Goog-Upload-Protocol": "resumable",
                    "X-Goog-Upload-Command": "start",
                    "X-Goog-Upload-Header-Content-Length": str(file_size),
                    "X-Goog-Upload-Header-Content-Type": "video/mp4",
                    "Content-Type": "application/json",
                },
                json={"file": {"display_name": "2kar_narration.mp4"}},
                timeout=30,
            )
            if r_start.status_code in (401, 403):
                continue
            upload_url = r_start.headers.get("x-goog-upload-url") or ""
            if not r_start.ok or not upload_url:
                continue

            # 2. Đẩy toàn bộ bytes MP4 & chốt phiên
            with open(mp4_path, "rb") as f:
                r_up = requests.post(
                    upload_url,
                    headers={
                        "Content-Length": str(file_size),
                        "X-Goog-Upload-Offset": "0",
                        "X-Goog-Upload-Command": "upload, finalize",
                    },
                    data=f,
                    timeout=120,
                )
            if not r_up.ok:
                continue
            up_json = r_up.json() if r_up.content else {}
            f_obj = up_json.get("file") or up_json
            file_name = str(f_obj.get("name") or "").strip()
            file_uri = str(f_obj.get("uri") or "").strip()
            state = str(f_obj.get("state") or "").upper()
            if not file_name or not file_uri:
                continue

            res_path = file_name if file_name.startswith("files/") else f"files/{file_name}"

            # 3. Chờ Gemini xử lý video sang trạng thái ACTIVE (tối đa ~60 giây)
            for _ in range(24):
                if state == "ACTIVE":
                    break
                if state == "FAILED":
                    break
                time.sleep(2.5)
                r_st = requests.get(
                    f"https://generativelanguage.googleapis.com/v1beta/{res_path}?key={qkey}",
                    timeout=15,
                )
                if not r_st.ok:
                    break
                st_obj = (r_st.json() or {}) if r_st.content else {}
                st_file = st_obj.get("file") or st_obj
                state = str(st_file.get("state") or "").upper()
                if st_file.get("uri"):
                    file_uri = str(st_file["uri"]).strip()

            if state != "ACTIVE" or not file_uri:
                log(f"[Gemini Files API] Video chưa ACTIVE (state={state or 'UNKNOWN'}), chuyển dự phòng...")
                continue

            # 4. Gọi generateContent bằng chính API Key sở hữu file_uri đó
            payload = {
                "contents": [
                    {
                        "parts": [
                            {"file_data": {"mime_type": "video/mp4", "file_uri": file_uri}},
                            {"text": prompt},
                        ]
                    }
                ],
                "generationConfig": gen_cfg,
            }
            models = _discover_gemini_models(key)
            for model in models:
                try:
                    r_gen = requests.post(
                        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={qkey}",
                        json=payload,
                        timeout=timeout,
                    )
                    rj = r_gen.json() if r_gen.content else {}
                    text = (((rj.get("candidates") or [{}])[0].get("content") or {}).get("parts") or [{}])[0].get("text") or ""
                    if r_gen.ok and text:
                        return text.strip()
                    if r_gen.status_code in (401, 403):
                        break
                except Exception:
                    continue
        except Exception as exc:
            log(f"[Gemini Files API] Lỗi tạm ({str(exc)[:80]}), thử key/phương án tiếp...")
        finally:
            # LUÔN dọn file đã upload trên máy chủ Gemini để không tồn đọng bộ nhớ
            if file_name:
                try:
                    del_path = file_name if file_name.startswith("files/") else f"files/{file_name}"
                    requests.delete(
                        f"https://generativelanguage.googleapis.com/v1beta/{del_path}?key={qkey}",
                        timeout=10,
                    )
                except Exception:
                    pass
    return ""


def strip_urls_and_promo_links(raw_text: str) -> str:
    """
    Bộ lọc xóa sạch 100% đường link (Shopee, shp.ee, bit.ly, http/https, tên miền trần...)
    và mọi cụm dẫn mua hàng rác ("mua ở đây", "đặt mua ở đây nha", "link sp dưới cmt"...)
    khỏi tiêu đề video gốc hoặc đầu ra của AI.
    """
    s = str(raw_text or "").replace("\r", " ").replace("\n", " ")
    if not s.strip():
        return ""

    # 1. Xóa mọi URL có http://, https:// hoặc www.
    s = re.sub(r"https?://[^\s\"'<>()\[\]]+", " ", s, flags=re.I)
    s = re.sub(r"\bwww\.[^\s\"'<>()\[\]]+", " ", s, flags=re.I)

    # 2. Xóa các link rút gọn / link sàn TMĐT không có http (VD: s.shopee.vn/abc, vn.shp.ee/xyz, bit.ly/123)
    s = re.sub(
        r"\b(?:[a-z0-9-]+\.)*(?:shopee\.vn|shopee\.co\.[a-z]{2}|shopee\.com\.[a-z]{2}|shp\.ee|bit\.ly|tinyurl\.com|t\.me|zalo\.me|lazada\.vn|tiki\.vn|tiktok\.com|fb\.watch|youtu\.be|linktr\.ee|beacons\.ai|bio\.link|kol\.eco|passio\.eco|mycollection\.shop|atplink\.com|goeco\.mobi|shorten\.asia|s\.net\.vn|rg\.link)(?:/[^\s\"'<>()\[\]]*)?\b",
        " ",
        s,
        flags=re.I,
    )

    # 3. Xóa mọi đường dẫn dạng domain.tld/path còn sót lại (nhưng KHÔNG xóa #hashtag hay @tag)
    s = re.sub(
        r"(?<![#@\w])[a-z0-9-]{2,}\.(?:vn|com|net|org|co|io|me|ly|ee|shop|store|site|bio|link|top|xyz|app)/[^\s\"'<>()\[\]]+",
        " ",
        s,
        flags=re.I,
    )

    # 4. Dọn các cụm dẫn link / kêu gọi mua hàng rác bị đứt đuôi sau khi cắt URL
    promo_pats = (
        r"\b(?:link\s*(?:mua(?:\s*hàng|\s*sản\s*phẩm)?|sp|sản\s*phẩm|shopee|chính\s*hãng)?(?:\s*(?:ở\s*đây|tại\s*đây|bên\s*dưới|ở\s*dưới|dưới\s*cmt|dưới\s*bình\s*luận|trong\s*bio|ở\s*bio|bio|nha|nhé|ạ))?)\s*[:：\-–👉👇⬇️🔗🛒]*",
        r"\b(?:đặt\s*mua|săn\s*sale|mua\s*hàng|mua\s*ngay|mua|xem\s*giá|bấm\s*mua|inbox|ib)\s*(?:hàng|ngay|chính\s*hãng|giá\s*tốt|ưu\s*đãi)?\s*(?:ở\s*đây|tại\s*đây|bên\s*dưới|ở\s*dưới|dưới\s*cmt|dưới\s*bình\s*luận|trong\s*giỏ\s*hàng|giỏ\s*hàng|góc\s*trái)\s*(?:nha|nhé|ạ|nè|ngay)?\s*[:：\-–👉👇⬇️🔗🛒]*",
        r"\b(?:xem|bấm|nhấn)\s*(?:ngay\s*)?(?:vào\s*)?(?:giỏ\s*hàng(?:\s*(?:ở\s*)?góc\s*trái)?|góc\s*trái|bình\s*luận|cmt)(?:\s*(?:bên\s*dưới|ở\s*dưới))?\s*(?:nha|nhé|ạ|nè)?\s*[:：\-–👉👇⬇️🔗🛒]*",
    )
    for pp in promo_pats:
        s = re.sub(pp, " ", s, flags=re.I)

    # 5. Xóa ngoặc rỗng, mũi tên/biểu tượng link thừa & chuẩn hóa khoảng trắng
    s = re.sub(r"\(\s*\)|\[\s*\]", " ", s)
    s = re.sub(r"[🔗👇⬇️👉🛒]+\s*$", "", s)
    s = re.sub(r"^\s*[🔗👇⬇️👉🛒]+", "", s)
    s = re.sub(r"\s+", " ", s).strip(" \t\r\n:：-–—|•·/\\,.;!?")
    return s


def extract_video_preview_frames_b64(src_mp4: str, duration: float, work_dir: str) -> List[str]:
    """Cắt 2 khung hình đại diện (25% và 65% thời lượng, rộng 480px) để Gemini Vision nhìn sản phẩm khi tiêu đề gốc trống."""
    frames: List[str] = []
    if not src_mp4 or not os.path.isfile(src_mp4):
        return frames
    dur = max(2.0, float(duration or 6.0))
    stamps = [max(0.4, dur * 0.25), max(1.0, dur * 0.65)]
    for idx, ts in enumerate(stamps):
        out_jpg = os.path.join(work_dir, f"vis_f{idx}.jpg")
        try:
            subprocess.run(
                [
                    "ffmpeg", "-y", "-ss", f"{ts:.2f}", "-i", src_mp4,
                    "-vframes", "1", "-vf", "scale='min(480,iw)':-2", "-q:v", "6", out_jpg,
                ],
                capture_output=True, timeout=15,
            )
            if os.path.isfile(out_jpg) and 1000 < os.path.getsize(out_jpg) < 250_000:
                with open(out_jpg, "rb") as f:
                    frames.append(base64.b64encode(f.read()).decode("ascii"))
        except Exception:
            continue
    return frames


def rewrite_title_with_ai(
    orig_title: str,
    page_name: str,
    keys: List[str],
    src_mp4: str = "",
    duration: float = 0.0,
    work_dir: str = "",
    transcript_hint: str = "",
) -> str:
    # Lớp 1: Quét sạch mọi link Shopee / URL / cụm "mua ở đây" khỏi tiêu đề gốc
    clean_orig = strip_urls_and_promo_links(orig_title)[:180]
    tag = re.sub(r"[^a-zA-Z0-9]", "", page_name.lower()) or "reels"
    fallback_title = clean_orig if len(clean_orig) >= 4 else f"Chia sẻ hay mỗi ngày #{tag} #reels"

    if not keys:
        return fallback_title

    parts: List[Dict[str, Any]] = []
    # Nếu tiêu đề gốc rỗng hoặc quá ngắn (<8 ký tự, VD bài gốc chỉ ghi "mua ở đây + link shopee")
    # -> Tự cắt 2 khung hình video gửi Gemini Vision nhìn sản phẩm thật để viết tiêu đề chuẩn 100%!
    use_vision = len(clean_orig) < 8 and bool(src_mp4 and work_dir)
    vision_frames = extract_video_preview_frames_b64(src_mp4, duration, work_dir) if use_vision else []

    if vision_frames:
        log(f"Tiêu đề gốc trống/chỉ có link -> dùng Gemini Vision nhìn {len(vision_frames)} khung hình video để viết tiêu đề!")
        hint_line = f'Lời thoại trong video: "{transcript_hint[:200]}"\n' if transcript_hint else ""
        prompt = (
            f"Bạn là biên tập viên Facebook Reels cho kênh '{page_name}'.\n"
            f"Hãy nhìn các khung hình cắt từ video dưới đây để nhận diện chính xác sản phẩm / chủ đề đang quay.\n"
            f"{hint_line}"
            f"Viết 1 tiêu đề tiếng Việt tự nhiên, hấp dẫn (<85 ký tự) đúng với sản phẩm trong hình, kèm 3 hashtag sát chủ đề.\n"
            f"QUY TẮC BẮT BUỘC: TUYỆT ĐỐI KHÔNG chèn đường link, URL, tên miền, số điện thoại hay câu kêu gọi bấm link mua hàng.\n"
            f"Chỉ trả đúng 1 dòng duy nhất gồm Tiêu đề + Hashtag."
        )
        parts.append({"text": prompt})
        for fb64 in vision_frames:
            parts.append({"inline_data": {"mime_type": "image/jpeg", "data": fb64}})
    else:
        safe_base = clean_orig or transcript_hint[:180] or "Video review sản phẩm tiện ích"
        prompt = (
            f"Bạn là biên tập viên Facebook Reels cho kênh '{page_name}'.\n"
            f'Tiêu đề gốc: "{safe_base}"\n'
            f"Hãy viết lại 1 tiêu đề tiếng Việt mới hoàn toàn, tự nhiên, cuốn hút (<85 ký tự) kèm 3 hashtag sát chủ đề.\n"
            f"QUY TẮC BẮT BUỘC: TUYỆT ĐỐI KHÔNG chèn bất kỳ đường link, URL, tên miền (shopee, shp.ee, http...), số điện thoại hay lời kêu gọi bấm link mua hàng.\n"
            f"Chỉ trả đúng 1 dòng duy nhất gồm Tiêu đề + Hashtag, không giải thích thêm."
        )
        parts.append({"text": prompt})

    res = call_gemini(keys, parts, json_mode=False)
    if res:
        raw_line = re.sub(r"^[\"'*`]+|[\"'*`]+$", "", res.splitlines()[0].strip())
        # Lớp 2: Quét sạch lần cuối đầu ra của AI để bảo đảm 100% không lọt link
        clean_ai = strip_urls_and_promo_links(raw_line)
        if len(clean_ai) >= 4:
            return clean_ai[:220]
    return fallback_title


def spin_shopee_comment(raw_comment: str, video_title: str, keys: List[str], enable_spin: bool) -> str:
    raw = (raw_comment or "").strip()
    if not raw or not enable_spin or not keys:
        return raw

    m_url = re.search(r"https?://[^\s\"'<>]+", raw)
    if not m_url:
        return raw
    exact_url = m_url.group(0)

    prompt = (
        f'Viết 1 câu bình luận tiếng Việt cực kỳ ngắn gọn (6-14 từ), tự nhiên như người dùng thật chia sẻ link mua hàng cho video có tiêu đề: "{video_title}".\n'
        f"BẮT BUỘC giữ nguyên chính xác đường link sau ở cuối câu: {exact_url}\n"
        f"Không dùng từ cấm spam, chỉ trả đúng 1 dòng bình luận."
    )
    res = call_gemini(keys, [{"text": prompt}], json_mode=False)
    if res:
        line = res.splitlines()[0].strip().strip('"').strip("'")
        if exact_url in line and len(line) <= 260:
            return line
    return raw


def sec_to_srt_ts(sec: float) -> str:
    ms_tot = max(0, int(round(sec * 1000)))
    h = ms_tot // 3600000
    m = (ms_tot % 3600000) // 60000
    s = (ms_tot % 60000) // 1000
    ms = ms_tot % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def sec_to_ass_ts(sec: float) -> str:
    cs_tot = max(0, int(round(sec * 100)))
    h = cs_tot // 360000
    m = (cs_tot % 360000) // 6000
    s = (cs_tot % 6000) // 100
    cs = cs_tot % 100
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def hex_to_ass_color(hex_rgb: str, alpha_hex: str = "00") -> str:
    """Chuyển mã màu #RRGGBB sang định dạng ASS &HAABBGGRR (AA=00 là đục 100%, FF là trong suốt 100%)."""
    s = str(hex_rgb or "#FFFFFF").strip().lstrip("#")
    if len(s) != 6 or not re.fullmatch(r"[0-9A-Fa-f]{6}", s):
        s = "FFFFFF"
    rr, gg, bb = s[0:2].upper(), s[2:4].upper(), s[4:6].upper()
    aa = str(alpha_hex or "00").upper()[:2].zfill(2)
    return f"&H{aa}{bb}{gg}{rr}"


def resolve_output_dims(b2: Dict[str, Any]) -> Tuple[str, int, int]:
    raw_q = str(b2.get("quality") or "720p").strip().lower()
    if raw_q == "2k":
        return "2k", 1440, 2560
    if raw_q == "1080p":
        return "1080p", 1080, 1920
    return "720p", 720, 1280


def write_styled_ass_subtitles(
    cues: List[Tuple[float, float, str]],
    out_path: str,
    out_w: int,
    out_h: int,
    b3: Dict[str, Any],
) -> str:
    """
    Xuất file phụ đề .ASS có PlayResX/PlayResY khớp 100% độ phân giải xuất (720p / 1080p / 2K),
    khắc phục hoàn toàn lỗi chữ quá to và nền đen thô của .SRT mặc định.
    """
    sub_style = str(b3.get("sub_style") or "outline").strip().lower()
    if sub_style not in ("outline", "shadow", "glass", "box"):
        sub_style = "outline"
    sub_color = str(b3.get("sub_color") or "#FFFFFF").strip()
    sub_size = max(12, min(36, int(round(float(b3.get("sub_size") or 20)))))
    sub_pos_y = max(15, min(92, int(round(float(b3.get("sub_pos_y") or 78)))))

    # Tỉ lệ cỡ chữ giống hệt khung Xem trước 9:16 trên web: fs = out_w * (sub_size / 480)
    fs = max(16, int(round(out_w * (sub_size / 480.0))))
    primary_ass = hex_to_ass_color(sub_color, "00")

    if sub_style == "shadow":
        border_style = 1
        outline_ass = "&H55000000"
        back_ass = "&H50000000"
        outline_w = round(max(0.8, fs * 0.03), 1)
        shadow_w = round(max(1.5, fs * 0.08), 1)
    elif sub_style == "glass":
        border_style = 3
        outline_ass = "&H96000000"  # Nền mờ trong suốt nhẹ (~41% opacity)
        back_ass = "&H00000000"
        outline_w = round(max(4.0, fs * 0.22), 1)
        shadow_w = 0.0
    elif sub_style == "box":
        border_style = 3
        outline_ass = "&H40000000"  # Nền tối đậm dễ đọc (~75% opacity)
        back_ass = "&H00000000"
        outline_w = round(max(4.0, fs * 0.22), 1)
        shadow_w = 0.0
    else:
        # outline: Viền chữ sắc nét, KHÔNG nền (mặc định đẹp nhất cho Reels)
        border_style = 1
        outline_ass = "&H00000000"
        back_ass = "&H78000000"
        outline_w = round(max(1.6, fs * 0.085), 1)
        shadow_w = round(max(1.0, fs * 0.05), 1)

    margin_l = max(24, int(round(out_w * 0.08)))
    margin_r = margin_l
    margin_v = max(16, min(int(out_h * 0.88), int(round(out_h * (100.0 - sub_pos_y) / 100.0))))

    header = (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {out_w}\n"
        f"PlayResY: {out_h}\n"
        "WrapStyle: 0\n"
        "ScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"Style: Default,Noto Sans,{fs},{primary_ass},&H000000FF,{outline_ass},{back_ass},"
        f"-1,0,0,0,100,100,0,0,{border_style},{outline_w},{shadow_w},2,{margin_l},{margin_r},{margin_v},1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    )

    lines = [header]
    for st, en, txt in cues:
        clean_txt = (
            str(txt or "")
            .replace("\r\n", "\n")
            .replace("\r", "\n")
            .replace("{", "(")
            .replace("}", ")")
            .replace("\n", "\\N")
            .strip()
        )
        if not clean_txt:
            continue
        lines.append(f"Dialogue: 0,{sec_to_ass_ts(st)},{sec_to_ass_ts(en)},Default,,0,0,0,,{clean_txt}\n")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(lines)
    return out_path


VOICE_PROFILES: Dict[str, Tuple[str, str, str]] = {
    "vi_female": ("vi-VN-HoaiMyNeural", "+4%", "+0Hz"),
    "vi_male": ("vi-VN-NamMinhNeural", "+4%", "+0Hz"),
    "vi_female_bright": ("vi-VN-HoaiMyNeural", "+6%", "+6Hz"),
    "vi_male_deep": ("vi-VN-NamMinhNeural", "+3%", "-6Hz"),
}

# Ánh xạ 4 kiểu giọng gốc tự nhiên trên Gemini 2.5 Flash Native TTS
GEMINI_TTS_MODELS: List[str] = ["gemini-2.5-flash-preview-tts"]
GEMINI_TTS_VOICES: Dict[str, str] = {
    "vi_female": "Kore",          # Nữ rõ ràng, tự nhiên
    "vi_female_bright": "Leda",   # Nữ trẻ trung, sáng giọng
    "vi_male": "Puck",            # Nam tự nhiên, sôi nổi
    "vi_male_deep": "Charon",     # Nam trầm ấm
}

# Mô hình Piper Neural TTS tiếng Việt chạy Offline 100% trên CPU GitHub Actions
PIPER_VI_MODEL_NAME = "vi_VN-vais1000-medium"
PIPER_VI_BASE_URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/vi/vi_VN/vais1000/medium"

# Hồ sơ tinh chỉnh cao độ (pitch_factor) và tốc độ nền (base_speed) cho Piper (giọng nữ gốc) & gTTS
PIPER_VOICE_SHAPING: Dict[str, Tuple[float, float]] = {
    "vi_female": (1.00, 1.06),
    "vi_female_bright": (1.06, 1.08),
    "vi_male": (0.83, 1.05),
    "vi_male_deep": (0.76, 1.03),
}

GTTS_VOICE_SHAPING: Dict[str, Tuple[float, float]] = {
    "vi_female": (1.00, 1.08),
    "vi_female_bright": (1.07, 1.10),
    "vi_male": (0.81, 1.06),
    "vi_male_deep": (0.74, 1.04),
}

_TTS_STATE_LOCK = threading.Lock()
_PIPER_DOWNLOAD_LOCK = threading.Lock()

_GEMINI_TTS_EXHAUSTED_KEYS: set = set()
_GEMINI_TTS_RR_IDX = 0
_PIPER_CIRCUIT_OPEN = False
_PIPER_MODEL_CACHE: Optional[str] = None
_EDGE_TTS_CIRCUIT_OPEN = False


def _probe_audio_duration(audio_path: str) -> float:
    try:
        pr = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", audio_path],
            capture_output=True, text=True, timeout=10,
        )
        return max(0.1, float((pr.stdout or "").strip() or 0.0))
    except Exception:
        return 0.0


def _synthesize_gemini_tts_clip(text: str, voice_mode: str, out_base: str, keys: List[str]) -> Tuple[bool, str]:
    """
    Tầng 1 (An toàn đa luồng v2.3): Gọi Gemini 2.5 Flash Native TTS bằng dàn Gemini API Key sẵn có.
    - Chạy qua HTTPS API chính chủ Google -> 100% không bị chặn IP GitHub Actions.
    - Xoay vòng đều các Key dưới khóa threading.Lock để các luồng song song phân tải vào từng Key khác nhau.
    - Timeout 35 giây + tự thử lại 1 lượt nếu chỉ gặp nghẽn mạng tạm thời -> tránh rơi câu lẻ sang Piper gây lệch giọng.
    """
    global _GEMINI_TTS_RR_IDX
    if not keys:
        return False, ""

    voice_name = GEMINI_TTS_VOICES.get(voice_mode, "Kore")
    clean_text = str(text or "").strip()
    if not clean_text:
        return False, ""
    if clean_text[-1] not in ".!?…":
        clean_text += "."

    payload = {
        "contents": [{"parts": [{"text": clean_text}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {
                    "prebuiltVoiceConfig": {
                        "voiceName": voice_name,
                    }
                }
            },
        },
    }

    for attempt in range(2):
        with _TTS_STATE_LOCK:
            available = [k for k in keys if k and k not in _GEMINI_TTS_EXHAUSTED_KEYS]
            if not available:
                return False, ""
            start_i = _GEMINI_TTS_RR_IDX % len(available)
            _GEMINI_TTS_RR_IDX += 1
        ordered_keys = available[start_i:] + available[:start_i]

        saw_transient_err = False
        for key in ordered_keys:
            with _TTS_STATE_LOCK:
                if key in _GEMINI_TTS_EXHAUSTED_KEYS:
                    continue
            for model in GEMINI_TTS_MODELS:
                try:
                    r = requests.post(
                        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={urllib.parse.quote(key)}",
                        json=payload,
                        timeout=35,
                    )
                    if r.status_code in (401, 403, 429):
                        with _TTS_STATE_LOCK:
                            first_mark = key not in _GEMINI_TTS_EXHAUSTED_KEYS
                            _GEMINI_TTS_EXHAUSTED_KEYS.add(key)
                        if first_mark:
                            log(f"[TTS • Gemini] Key ...{key[-6:]} tạm hết lượt/từ chối (HTTP {r.status_code}) -> chuyển key/tầng tiếp.")
                        break
                    if not r.ok:
                        saw_transient_err = True
                        continue

                    rj = r.json() if r.content else {}
                    parts = (((rj.get("candidates") or [{}])[0].get("content") or {}).get("parts") or [])
                    inline = None
                    for p in parts:
                        if isinstance(p, dict) and (p.get("inlineData") or p.get("inline_data")):
                            inline = p.get("inlineData") or p.get("inline_data")
                            break
                    if not inline or not inline.get("data"):
                        saw_transient_err = True
                        continue

                    raw_bytes = base64.b64decode(inline["data"])
                    if len(raw_bytes) < 800:
                        saw_transient_err = True
                        continue

                    mime = str(inline.get("mimeType") or inline.get("mime_type") or "audio/L16;codec=pcm;rate=24000").lower()
                    if "pcm" in mime or "l16" in mime:
                        m_rate = re.search(r"rate=(\d+)", mime)
                        sample_rate = int(m_rate.group(1)) if m_rate else 24000
                        out_wav = out_base + ".wav"
                        with wave.open(out_wav, "wb") as wf:
                            wf.setnchannels(1)
                            wf.setsampwidth(2)
                            wf.setframerate(sample_rate)
                            wf.writeframes(raw_bytes)
                        if os.path.isfile(out_wav) and os.path.getsize(out_wav) > 1000:
                            return True, out_wav
                    else:
                        ext = ".mp3" if ("mpeg" in mime or "mp3" in mime) else ".wav"
                        out_p = out_base + ext
                        with open(out_p, "wb") as f:
                            f.write(raw_bytes)
                        if os.path.isfile(out_p) and os.path.getsize(out_p) > 800:
                            return True, out_p
                except Exception as exc:
                    saw_transient_err = True
                    log(f"[TTS • Gemini] Lỗi tạm ({str(exc)[:65]}), thử key/tầng tiếp...")
                    continue

        if not saw_transient_err:
            break
        if attempt == 0:
            time.sleep(1.0)

    return False, ""


def _ensure_piper_vi_model() -> str:
    """Tải 1 lần mô hình giọng Neural tiếng Việt vi_VN-vais1000-medium (~60MB) cho Piper chạy Offline (an toàn đa luồng)."""
    global _PIPER_MODEL_CACHE, _PIPER_CIRCUIT_OPEN
    with _TTS_STATE_LOCK:
        if _PIPER_CIRCUIT_OPEN:
            return ""
        if _PIPER_MODEL_CACHE and os.path.isfile(_PIPER_MODEL_CACHE):
            return _PIPER_MODEL_CACHE

    with _PIPER_DOWNLOAD_LOCK:
        with _TTS_STATE_LOCK:
            if _PIPER_CIRCUIT_OPEN:
                return ""
            if _PIPER_MODEL_CACHE and os.path.isfile(_PIPER_MODEL_CACHE):
                return _PIPER_MODEL_CACHE

        cache_dir = os.path.join(os.path.expanduser("~"), ".cache", "2k_piper_voices")
        os.makedirs(cache_dir, exist_ok=True)
        onnx_p = os.path.join(cache_dir, f"{PIPER_VI_MODEL_NAME}.onnx")
        cfg_p = onnx_p + ".json"

        if os.path.isfile(onnx_p) and os.path.getsize(onnx_p) > 5_000_000 and os.path.isfile(cfg_p) and os.path.getsize(cfg_p) > 100:
            with _TTS_STATE_LOCK:
                _PIPER_MODEL_CACHE = onnx_p
            return onnx_p

        try:
            log(f"[TTS • Piper Offline] Đang tải mô hình giọng Việt Neural ({PIPER_VI_MODEL_NAME})...")
            for url, dst, min_sz in (
                (f"{PIPER_VI_BASE_URL}/{PIPER_VI_MODEL_NAME}.onnx.json", cfg_p, 100),
                (f"{PIPER_VI_BASE_URL}/{PIPER_VI_MODEL_NAME}.onnx", onnx_p, 5_000_000),
            ):
                tmp_dst = dst + ".tmp"
                with requests.get(url, headers={"User-Agent": CHROME_UA}, stream=True, timeout=60) as r:
                    if not r.ok:
                        raise RuntimeError(f"HTTP {r.status_code} khi tải {os.path.basename(dst)}")
                    with open(tmp_dst, "wb") as f:
                        for chunk in r.iter_content(chunk_size=131072):
                            if chunk:
                                f.write(chunk)
                if not os.path.isfile(tmp_dst) or os.path.getsize(tmp_dst) < min_sz:
                    raise RuntimeError(f"File {os.path.basename(dst)} tải về không đủ dung lượng")
                shutil.move(tmp_dst, dst)

            with _TTS_STATE_LOCK:
                _PIPER_MODEL_CACHE = onnx_p
            log(f"[TTS • Piper Offline] Đã sẵn sàng mô hình giọng Việt Neural ({os.path.getsize(onnx_p)/1048576:.1f} MB)!")
            return onnx_p
        except Exception as exc:
            with _TTS_STATE_LOCK:
                _PIPER_CIRCUIT_OPEN = True
            log(f"[TTS • Piper Offline] Không tải được model ({str(exc)[:80]}) -> chuyển tầng dự phòng.")
            return ""


def _synthesize_piper_tts_clip(text: str, out_base: str) -> Tuple[bool, str]:
    """
    Tầng 2: Chạy Piper Neural TTS Offline trực tiếp trên CPU GitHub Actions.
    - 0đ, không giới hạn số lượng, KHÔNG BAO GIỜ bị chặn IP.
    """
    global _PIPER_CIRCUIT_OPEN
    with _TTS_STATE_LOCK:
        if _PIPER_CIRCUIT_OPEN:
            return False, ""

    piper_bin = shutil.which("piper")
    if not piper_bin:
        try:
            import importlib.util as _iu
            if _iu.find_spec("piper") is None:
                with _TTS_STATE_LOCK:
                    _PIPER_CIRCUIT_OPEN = True
                return False, ""
        except Exception:
            with _TTS_STATE_LOCK:
                _PIPER_CIRCUIT_OPEN = True
            return False, ""

    model_path = _ensure_piper_vi_model()
    if not model_path:
        return False, ""

    out_wav = out_base + ".wav"
    cmd = (
        [piper_bin, "--model", model_path, "--output_file", out_wav]
        if piper_bin
        else [sys.executable, "-m", "piper", "--model", model_path, "--output_file", out_wav]
    )
    try:
        pr = subprocess.run(
            cmd,
            input=(str(text or "").strip() + "\n").encode("utf-8"),
            capture_output=True,
            timeout=25,
        )
        if pr.returncode == 0 and os.path.isfile(out_wav) and os.path.getsize(out_wav) > 1000:
            return True, out_wav
        err_tail = (pr.stderr or b"").decode("utf-8", errors="ignore").strip()[-120:]
        with _TTS_STATE_LOCK:
            _PIPER_CIRCUIT_OPEN = True
        log(f"[TTS • Piper Offline] Lỗi chạy Piper ({err_tail or f'code={pr.returncode}'}) -> bật ngắt mạch, chuyển tầng dự phòng.")
    except Exception as exc:
        with _TTS_STATE_LOCK:
            _PIPER_CIRCUIT_OPEN = True
        log(f"[TTS • Piper Offline] Ngoại lệ ({str(exc)[:80]}) -> bật ngắt mạch, chuyển tầng dự phòng.")
    return False, ""


def _synthesize_tts_clip(text: str, voice_mode: str, out_base: str, gemini_keys: Optional[List[str]] = None) -> Tuple[bool, str, str]:
    """
    Hệ thống giọng tiếng Việt tự nhiên 4 tầng v2.3 (an toàn đa luồng, 0đ, chống chặn IP GitHub Actions):
    1) Gemini Native TTS (timeout 35s + thử lại 1 lượt + phân tải song song đều các Gemini API Key)
    2) Piper Neural TTS Offline (vi_VN-vais1000-medium chạy trực tiếp trên CPU — không giới hạn lượt, không chặn IP)
    3) Edge-TTS (dự phòng timeout cứng 8s + ngắt mạch tức thì)
    4) gTTS (dự phòng an toàn cuối cùng có chỉnh cao độ 4 tông giọng bằng FFmpeg)
    Trả về (ok, engine, actual_audio_path).
    """
    global _EDGE_TTS_CIRCUIT_OPEN

    # Tầng 1: Gemini 2.5 Flash Native TTS
    if gemini_keys:
        ok_gem, gem_path = _synthesize_gemini_tts_clip(text, voice_mode, out_base, gemini_keys)
        if ok_gem:
            return True, "gemini", gem_path

    # Tầng 2: Piper Neural TTS Offline (chạy CPU cục bộ, không cần mạng sau lần tải model đầu)
    ok_pip, pip_path = _synthesize_piper_tts_clip(text, out_base)
    if ok_pip:
        return True, "piper", pip_path

    # Tầng 3: Edge-TTS dự phòng (timeout 8s + Circuit Breaker an toàn đa luồng)
    out_mp3 = out_base + ".mp3"
    voice_name, rate_str, pitch_str = VOICE_PROFILES.get(voice_mode, VOICE_PROFILES["vi_female"])
    with _TTS_STATE_LOCK:
        edge_open = _EDGE_TTS_CIRCUIT_OPEN
    if not edge_open:
        try:
            import edge_tts

            async def _gen() -> None:
                comm = edge_tts.Communicate(text=text, voice=voice_name, rate=rate_str, pitch=pitch_str)
                await asyncio.wait_for(comm.save(out_mp3), timeout=8.0)

            asyncio.run(_gen())
            if os.path.isfile(out_mp3) and os.path.getsize(out_mp3) > 400:
                return True, "edge", out_mp3
        except Exception as exc:
            err_txt = str(exc) or exc.__class__.__name__
            with _TTS_STATE_LOCK:
                first_trip = not _EDGE_TTS_CIRCUIT_OPEN
                _EDGE_TTS_CIRCUIT_OPEN = True
            if first_trip:
                log(f"[TTS • Edge] Bị ngắt/chặn IP ({err_txt[:70]}) -> ngắt mạch tức thì, bỏ qua Edge-TTS.")
            if os.path.isfile(out_mp3):
                try:
                    os.remove(out_mp3)
                except Exception:
                    pass

    # Tầng 4: gTTS dự phòng an toàn cuối cùng
    try:
        from gtts import gTTS
        gTTS(text=text, lang="vi", slow=False).save(out_mp3)
        if os.path.isfile(out_mp3) and os.path.getsize(out_mp3) > 400:
            return True, "gtts", out_mp3
    except Exception as exc:
        log(f"[TTS • gTTS] Lỗi: {str(exc)[:80]}")
    return False, "", ""


INLINE_VIDEO_MAX_BYTES = 12 * 1024 * 1024  # 12 MB raw (~16 MB base64, an toàn dưới trần 20 MB của Gemini)


def _parse_gemini_cue_json(raw: str, trim_dur: float) -> List[Tuple[float, float, str]]:
    if not raw:
        return []
    cleaned = re.sub(r"```json\s*|```", "", raw, flags=re.I).strip()
    s_idx = cleaned.find("[")
    e_idx = cleaned.rfind("]")
    if s_idx == -1 or e_idx <= s_idx:
        return []
    try:
        items = json.loads(cleaned[s_idx : e_idx + 1])
    except Exception:
        return []
    if not isinstance(items, list) or not items:
        return []

    out: List[Tuple[float, float, str]] = []
    for it in items[:45]:
        if not isinstance(it, dict):
            continue
        txt = str(it.get("trans") or it.get("orig") or it.get("text") or "").strip()
        if not txt:
            continue
        try:
            st = max(0.0, float(it.get("start") or 0.0))
            en = max(st + 0.65, min(trim_dur, float(it.get("end") or (st + 2.4))))
        except Exception:
            continue
        if st >= trim_dur - 0.25:
            continue
        out.append((st, en, txt))

    if not out:
        return []

    # Sắp xếp tăng dần & tự cắt mép chống chồng lấn thời gian giữa 2 câu phụ đề liên tiếp
    out.sort(key=lambda x: x[0])
    sanitized: List[Tuple[float, float, str]] = []
    for idx, (st, en, txt) in enumerate(out):
        if idx + 1 < len(out):
            nxt_st = out[idx + 1][0]
            if en > nxt_st - 0.05:
                en = max(st + 0.35, nxt_st - 0.05)
        en = min(trim_dur, en)
        if en > st + 0.15:
            sanitized.append((st, en, txt))
    return sanitized


def _compute_480p_even_dims(src_w: int, src_h: int) -> Tuple[int, int]:
    """Tính kích thước chẵn chuẩn 480p (cạnh ngắn <= 480, cạnh dài <= 960) — tuyệt đối tránh lỗi số lẻ của libx264."""
    if src_w <= 0 or src_h <= 0:
        return 480, -2
    short_side = min(src_w, src_h)
    if short_side > 480:
        sc = 480.0 / short_side
        tw = int(round(src_w * sc))
        th = int(round(src_h * sc))
    else:
        tw, th = src_w, src_h

    long_side = max(tw, th)
    if long_side > 960:
        sc2 = 960.0 / long_side
        tw = int(round(tw * sc2))
        th = int(round(th * sc2))

    tw = max(64, tw - (tw % 2))
    th = max(64, th - (th % 2))
    return tw, th


def _compress_video_for_ai(
    src_mp4: str,
    trim_start: float,
    trim_dur: float,
    work_dir: str,
    src_w: int = 0,
    src_h: int = 0,
) -> str:
    """
    Nén đoạn video cần phân tích sang MP4 480p (2-3 fps, bỏ tiếng -an, CRF 32)
    để gửi trực tiếp cho Gemini xem trọn vẹn diễn biến & chữ trên màn hình.
    """
    out_mp4 = os.path.join(work_dir, "ai_preview_480p.mp4")
    if os.path.isfile(out_mp4):
        try:
            os.remove(out_mp4)
        except Exception:
            pass

    ai_fps = 3 if trim_dur <= 35.0 else 2
    tw, th = _compute_480p_even_dims(src_w, src_h)
    scale_expr = f"scale={tw}:{th}" if th > 0 else "scale=480:-2"
    vf = f"fps={ai_fps},{scale_expr}"

    cmd = [
        "ffmpeg", "-y",
        "-ss", f"{trim_start:.2f}",
        "-t", f"{trim_dur:.2f}",
        "-i", src_mp4,
        "-an",
        "-vf", vf,
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "32",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        out_mp4,
    ]
    try:
        pr = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        if pr.returncode == 0 and os.path.isfile(out_mp4) and os.path.getsize(out_mp4) > 10_000:
            mb = os.path.getsize(out_mp4) / 1048576.0
            log(f"[B3 Video 480p] Đã nén video gửi AI ({tw}x{th if th > 0 else 'auto'}, {ai_fps}fps, {mb:.2f} MB)")
            return out_mp4
        log(f"[B3 Video 480p] Nén thất bại: {(pr.stderr or '')[-160:]}")
    except Exception as exc:
        log(f"[B3 Video 480p] Ngoại lệ khi nén: {str(exc)[:120]}")
    return ""


def _build_visual_narration_prompt(
    trim_dur: float,
    target_lang: str,
    page_name: str,
    orig_title: str,
    is_video_mode: bool,
    frame_count: int = 0,
) -> str:
    clean_hint = strip_urls_and_promo_links(orig_title)[:140]
    target_lines = max(3, min(14, int(round(trim_dur / 2.7))))
    source_desc = (
        "Hãy xem toàn bộ đoạn video dưới đây (chú ý kỹ sản phẩm, từng thao tác test/sử dụng, kết quả trước-sau và các dòng chữ xuất hiện trên màn hình)"
        if is_video_mode
        else f"Hãy nhìn lần lượt {frame_count} khung hình theo đúng mốc giây dưới đây"
    )
    return (
        f"Bạn là người review sản phẩm / biên tập viên Facebook Reels cho kênh '{page_name or 'Review'}'.\n"
        f"Video này dài {trim_dur:.1f} giây và CHỈ CÓ NHẠC NỀN (không có lời người nói).\n"
        + (f'Gợi ý tiêu đề gốc: "{clean_hint}"\n' if clean_hint else "")
        + f"{source_desc} để viết lời bình {target_lang} review cuốn hút, CHÍNH XÁC sát nội dung thật, tự nhiên như người thật đang thuyết minh theo từng cảnh.\n"
        f"QUY TẮC BẮT BUỘC:\n"
        f"- Tạo khoảng {target_lines} câu ngắn trải đều từ 0.3s đến {max(1.5, trim_dur - 0.3):.1f}s (mỗi câu dài 2.0-3.2 giây, KHÔNG chồng lấn thời gian, khớp đúng cảnh đang diễn ra ở giây đó).\n"
        f"- Mỗi câu tối đa 11 từ, ngôn ngữ gần gũi, mô tả đúng sản phẩm và thao tác thực tế trong video (TUYỆT ĐỐI không bịa chi tiết không có trong hình).\n"
        f"- Câu đầu tiên gây tò mò (hook); câu cuối cùng kêu gọi xem link ở bình luận một cách tự nhiên.\n"
        f"- TUYỆT ĐỐI KHÔNG đọc hay viết đường link URL, số điện thoại.\n"
        'Chỉ trả về mảng JSON hợp lệ: [{"start": 0.3, "end": 2.9, "trans": "câu lời bình ngắn gọn"}]'
    )


def _generate_visual_narration_frames(
    src_mp4: str,
    trim_start: float,
    trim_dur: float,
    target_lang: str,
    keys: List[str],
    work_dir: str,
    page_name: str = "",
    orig_title: str = "",
) -> List[Tuple[float, float, str]]:
    """Lớp dự phòng cuối: cắt đều 4..10 khung hình JPEG nếu không gửi được video MP4."""
    num_frames = max(4, min(10, int(round(trim_dur / 3.0))))
    step = trim_dur / num_frames
    frame_parts: List[Dict[str, Any]] = []
    frame_count = 0

    for i in range(num_frames):
        rel_t = min(max(0.2, (i + 0.5) * step), max(0.3, trim_dur - 0.2))
        abs_t = trim_start + rel_t
        jpg_p = os.path.join(work_dir, f"vnar_f{i}.jpg")
        try:
            subprocess.run(
                [
                    "ffmpeg", "-y", "-ss", f"{abs_t:.2f}", "-i", src_mp4,
                    "-vframes", "1", "-vf", "scale='min(440,iw)':-2", "-q:v", "6", jpg_p,
                ],
                capture_output=True, timeout=15,
            )
            if os.path.isfile(jpg_p) and 800 < os.path.getsize(jpg_p) < 220_000:
                with open(jpg_p, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode("ascii")
                frame_parts.append({"text": f"[Khung hình tại mốc {rel_t:.1f} giây]"})
                frame_parts.append({"inline_data": {"mime_type": "image/jpeg", "data": b64}})
                frame_count += 1
        except Exception:
            continue

    if frame_count < 2:
        return []

    log(f"[B3 Dự phòng Ảnh] Đã cắt {frame_count} khung hình JPEG, đang viết kịch bản...")
    prompt = _build_visual_narration_prompt(
        trim_dur=trim_dur,
        target_lang=target_lang,
        page_name=page_name,
        orig_title=orig_title,
        is_video_mode=False,
        frame_count=frame_count,
    )
    raw = call_gemini(keys, [{"text": prompt}] + frame_parts, json_mode=True, timeout=60)
    cues = _parse_gemini_cue_json(raw, trim_dur)
    if cues:
        log(f"[B3 Dự phòng Ảnh] Tạo thành công {len(cues)} câu kịch bản lồng tiếng & phụ đề!")
    return cues


def _generate_visual_narration_cues(
    src_mp4: str,
    trim_start: float,
    trim_dur: float,
    target_lang: str,
    keys: List[str],
    work_dir: str,
    page_name: str = "",
    orig_title: str = "",
    src_w: int = 0,
    src_h: int = 0,
) -> List[Tuple[float, float, str]]:
    """
    Chế độ AI xem trực tiếp video MP4 nén 480p (dành cho video CHỈ CÓ NHẠC NỀN / không lời thoại) v1.9:
    - Tầng 1: Nén MP4 480p (2-3fps, bỏ tiếng, CRF 32) -> gửi inline base64 nếu <= 12 MB (nhanh, 1 request).
    - Tầng 2: Nếu file > 12 MB hoặc gửi inline lỗi -> tải lên Gemini Files API (chờ ACTIVE + tự xóa sau khi xong).
    - Tầng 3: Dự phòng cuối -> cắt 4-10 ảnh JPEG theo mốc giây nếu cả 2 tầng video không khả dụng.
    """
    if not keys or trim_dur < 2.0:
        return []

    ai_mp4 = _compress_video_for_ai(src_mp4, trim_start, trim_dur, work_dir, src_w=src_w, src_h=src_h)
    try:
        if ai_mp4 and os.path.isfile(ai_mp4):
            fsize = os.path.getsize(ai_mp4)
            prompt = _build_visual_narration_prompt(
                trim_dur=trim_dur,
                target_lang=target_lang,
                page_name=page_name,
                orig_title=orig_title,
                is_video_mode=True,
            )

            # Tầng 1: Inline video/mp4 base64 (<= 12 MB)
            if fsize <= INLINE_VIDEO_MAX_BYTES:
                try:
                    log(f"[B3 Video 480p -> Tầng 1 Inline] Đang gửi video {fsize/1048576:.2f} MB cho Gemini xem...")
                    with open(ai_mp4, "rb") as f:
                        vid_b64 = base64.b64encode(f.read()).decode("ascii")
                    raw = call_gemini(
                        keys,
                        [
                            {"inline_data": {"mime_type": "video/mp4", "data": vid_b64}},
                            {"text": prompt},
                        ],
                        json_mode=True,
                        timeout=120,
                    )
                    cues = _parse_gemini_cue_json(raw, trim_dur)
                    if cues:
                        log(f"[B3 Video 480p -> Tầng 1 Inline] Tạo thành công {len(cues)} câu kịch bản chuẩn theo video!")
                        return cues
                    log("[B3 Video 480p -> Tầng 1 Inline] Không nhận được kịch bản hợp lệ, chuyển sang Tầng 2 (Files API)...")
                except Exception as exc:
                    log(f"[B3 Video 480p -> Tầng 1 Inline] Lỗi ({str(exc)[:80]}), chuyển sang Tầng 2 (Files API)...")
            else:
                log(f"[B3 Video 480p] File {fsize/1048576:.2f} MB > 12 MB -> chuyển thẳng sang Tầng 2 (Gemini Files API)...")

            # Tầng 2: Gemini Files API (hỗ trợ video dài/nặng hơn, tự động xóa file sau khi xong)
            try:
                log("[B3 Video 480p -> Tầng 2 Files API] Đang upload video lên Gemini Files API...")
                raw_f = call_gemini_with_video_file(keys, ai_mp4, prompt, json_mode=True, timeout=120)
                cues_f = _parse_gemini_cue_json(raw_f, trim_dur)
                if cues_f:
                    log(f"[B3 Video 480p -> Tầng 2 Files API] Tạo thành công {len(cues_f)} câu kịch bản chuẩn theo video!")
                    return cues_f
                log("[B3 Video 480p -> Tầng 2 Files API] Không nhận được kịch bản hợp lệ, chuyển sang Tầng 3 (Ảnh JPEG)...")
            except Exception as exc:
                log(f"[B3 Video 480p -> Tầng 2 Files API] Lỗi ({str(exc)[:80]}), chuyển sang Tầng 3 (Ảnh JPEG)...")
    finally:
        # Dọn ngay file MP4 480p tạm để giải phóng ổ cứng trước bước render FFmpeg 2K
        if ai_mp4 and os.path.isfile(ai_mp4):
            try:
                os.remove(ai_mp4)
            except Exception:
                pass

    # Tầng 3: Dự phòng cắt 4-10 khung hình JPEG
    return _generate_visual_narration_frames(
        src_mp4=src_mp4,
        trim_start=trim_start,
        trim_dur=trim_dur,
        target_lang=target_lang,
        keys=keys,
        work_dir=work_dir,
        page_name=page_name,
        orig_title=orig_title,
    )


def build_b3_sub_and_dub(
    src_mp4: str,
    trim_start: float,
    trim_dur: float,
    target_lang: str,
    keys: List[str],
    work_dir: str,
    want_sub: bool = False,
    voice_mode: str = "keep",
    out_w: int = 1080,
    out_h: int = 1920,
    b3_cfg: Optional[Dict[str, Any]] = None,
    page_name: str = "",
    orig_title: str = "",
    src_w: int = 0,
    src_h: int = 0,
) -> Tuple[str, str, str]:
    """
    B3 Độc lập v1.8 — Hỗ trợ đầy đủ cả 4 tổ hợp + AI nhìn hình tạo lời bình cho video chỉ có nhạc nền:
    1. want_sub=False, voice_mode="keep"  -> Không chạy AI lời thoại.
    2. want_sub=True,  voice_mode="keep"  -> Chép lời/dịch (hoặc AI nhìn hình nếu chỉ có nhạc nền) tạo .ASS hiện phụ đề, GIỮ NGUYÊN âm gốc.
    3. want_sub=False, voice_mode!="keep" -> Tạo giọng mới Edge-TTS Nam/Nữ, KHÔNG hiện phụ đề.
    4. want_sub=True,  voice_mode!="keep" -> Vừa hiện phụ đề .ASS vừa lồng giọng mới khớp timeline 100%.
    Trả về (srt_path, dub_wav_path, transcript_summary).
    """
    need_dub = voice_mode in VOICE_PROFILES
    if (not want_sub and not need_dub) or not keys:
        return "", "", ""

    allow_visual_narration = bool((b3_cfg or {}).get("visual_narration"))
    valid_cues: List[Tuple[float, float, str]] = []

    # Bước 1: Thử tách lời thoại có sẵn từ âm thanh gốc (nếu video có audio)
    wav_path = os.path.join(work_dir, "b3_src.wav")
    try:
        subprocess.run(
            [
                "ffmpeg", "-y", "-ss", f"{trim_start:.2f}", "-t", f"{trim_dur:.2f}",
                "-i", src_mp4, "-vn", "-ac", "1", "-ar", "8000", "-c:a", "pcm_s16le", wav_path,
            ],
            capture_output=True, timeout=30,
        )
    except Exception:
        pass

    if os.path.isfile(wav_path) and 2000 <= os.path.getsize(wav_path) <= 7_500_000:
        with open(wav_path, "rb") as f:
            audio_b64 = base64.b64encode(f.read()).decode("ascii")

        prompt = (
            f"Nghe đoạn âm thanh dài {trim_dur:.1f} giây này và tách lời thoại người nói theo đúng mốc thời gian (giây).\n"
            f"- Nếu lời nói vốn đã là {target_lang}: chép lại CHÍNH XÁC nội dung đó, giữ nguyên ý nghĩa tự nhiên.\n"
            f"- Nếu lời nói là ngôn ngữ khác (VD: tiếng Trung/Anh): dịch sang {target_lang} ngắn gọn, tự nhiên kiểu review.\n"
            f"- QUY TẮC: Chia câu gọn gàng (mỗi câu tối đa 11 từ) để hiển thị phụ đề đẹp và lồng tiếng kịp nhịp.\n"
            f"- Nếu đoạn âm thanh CHỈ có nhạc nền / tiếng động / lời bài hát (không có giọng người thuyết minh): trả về mảng rỗng [].\n"
            'Chỉ trả về mảng JSON hợp lệ: [{"start": 0.2, "end": 2.8, "trans": "nội dung câu nói"}]'
        )
        raw = call_gemini(
            keys,
            [{"text": prompt}, {"inline_data": {"mime_type": "audio/wav", "data": audio_b64}}],
            json_mode=True,
        )
        valid_cues = _parse_gemini_cue_json(raw, trim_dur)

    # Bước 2: Nếu video không có lời thoại (chỉ có nhạc nền / im lặng) và đã bật visual_narration -> AI nhìn hình tạo kịch bản!
    if not valid_cues and allow_visual_narration:
        valid_cues = _generate_visual_narration_cues(
            src_mp4=src_mp4,
            trim_start=trim_start,
            trim_dur=trim_dur,
            target_lang=target_lang,
            keys=keys,
            work_dir=work_dir,
            page_name=page_name,
            orig_title=orig_title,
            src_w=src_w,
            src_h=src_h,
        )

    if not valid_cues:
        return "", "", ""

    # Sắp xếp mốc thời gian tăng dần để tránh lộn thứ tự phụ đề & giọng đọc
    valid_cues.sort(key=lambda x: x[0])
    transcript_summary = " ".join(c[2] for c in valid_cues)[:260]

    # Chỉ xuất file .ASS đúng kiểu dáng, màu, cỡ chữ và vị trí khi người dùng TICK Hiện phụ đề!
    srt_path = ""
    if want_sub:
        srt_path = write_styled_ass_subtitles(
            valid_cues,
            os.path.join(work_dir, "b3_sub.ass"),
            out_w=out_w,
            out_h=out_h,
            b3=b3_cfg or {},
        )

    # Tổng hợp giọng nói 4 tầng song song v2.3 (Gemini Native TTS -> Piper Neural Offline -> Edge-TTS -> gTTS)
    dub_wav = ""
    if need_dub:
        tts_t0 = time.time()
        n_cues = len(valid_cues)
        n_workers = max(1, min(4, max(2, len(keys)), n_cues))
        log(f"[TTS v2.3] Đang tổng hợp song song {n_cues} câu thoại ({n_workers} luồng, giọng={voice_mode})...")

        ordered_results: List[Optional[Tuple[float, float, str, str]]] = [None] * n_cues

        def _worker_task(idx: int, st: float, en: float, txt: str) -> Tuple[int, Optional[Tuple[float, float, str, str]]]:
            base_i = os.path.join(work_dir, f"tts_{idx}")
            ok_tts, eng_tts, audio_i = _synthesize_tts_clip(txt, voice_mode, base_i, gemini_keys=keys)
            if ok_tts and audio_i:
                return idx, (st, en, audio_i, eng_tts)
            return idx, None

        if n_workers == 1:
            for idx, (st, en, txt) in enumerate(valid_cues):
                _, res_item = _worker_task(idx, st, en, txt)
                ordered_results[idx] = res_item
        else:
            with ThreadPoolExecutor(max_workers=n_workers) as ex:
                futs = [ex.submit(_worker_task, idx, st, en, txt) for idx, (st, en, txt) in enumerate(valid_cues)]
                for fut in as_completed(futs):
                    try:
                        r_idx, res_item = fut.result()
                        ordered_results[r_idx] = res_item
                    except Exception as exc:
                        log(f"[TTS v2.3] Lỗi 1 luồng phụ: {str(exc)[:80]}")

        tts_entries: List[Tuple[float, float, str, str]] = []
        eng_counts: Dict[str, int] = {}
        for item in ordered_results:
            if item:
                tts_entries.append(item)
                eng_counts[item[3]] = eng_counts.get(item[3], 0) + 1

        if tts_entries:
            elapsed_tts = time.time() - tts_t0
            eng_summary = ", ".join(f"{k}:{v}" for k, v in eng_counts.items())
            log(f"[TTS v2.3 • {n_workers} luồng] Đã tổng hợp xong {len(tts_entries)}/{n_cues} câu thoại trong {elapsed_tts:.1f}s (nguồn: {eng_summary})")
            dub_wav = os.path.join(work_dir, "b3_dub.wav")
            cmd = ["ffmpeg", "-y", "-f", "lavfi", "-t", f"{trim_dur:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
            fc_parts = []
            mix_inputs = ["[0:a]"]
            for i, (st, en, audio_i, eng_tts) in enumerate(tts_entries, 1):
                cmd += ["-i", audio_i]
                next_st = tts_entries[i][0] if i < len(tts_entries) else trim_dur
                avail = max(0.7, next_st - st - 0.06)
                clip_dur = _probe_audio_duration(audio_i)
                delay_ms = int(round(st * 1000))

                if eng_tts in ("piper", "gtts"):
                    shape_map = PIPER_VOICE_SHAPING if eng_tts == "piper" else GTTS_VOICE_SHAPING
                    v_pitch, v_base_speed = shape_map.get(voice_mode, (1.00, 1.06))
                    target_speed = v_base_speed
                    if clip_dur > 0 and (clip_dur / target_speed) > avail:
                        target_speed = min(1.42, max(v_base_speed, clip_dur / avail))
                    atempo_val = max(0.52, min(1.96, target_speed / v_pitch))
                    if abs(v_pitch - 1.0) > 0.01:
                        sr_pitch = int(round(44100 * v_pitch))
                        chain = f"aresample=44100,asetrate={sr_pitch},aresample=44100,atempo={atempo_val:.3f}"
                    else:
                        chain = f"atempo={atempo_val:.3f}"
                    fc_parts.append(f"[{i}:a]{chain},adelay={delay_ms}|{delay_ms},volume=1.35[t{i}]")
                else:
                    # Gemini Native TTS và Edge-TTS đã có giọng Nam/Nữ/Trẻ/Trầm gốc tự nhiên -> chỉ căn nhịp chống chồng câu
                    tempo = 1.0
                    if clip_dur > avail:
                        tempo = min(1.38, max(1.0, clip_dur / avail))
                    tempo_f = f"atempo={tempo:.3f}," if tempo > 1.02 else ""
                    fc_parts.append(f"[{i}:a]{tempo_f}adelay={delay_ms}|{delay_ms},volume=1.35[t{i}]")
                mix_inputs.append(f"[t{i}]")
            fc_parts.append(f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:normalize=0[aout]")
            cmd += ["-filter_complex", ";".join(fc_parts), "-map", "[aout]", "-ac", "2", "-ar", "44100", dub_wav]
            pr = subprocess.run(cmd, capture_output=True, timeout=70)
            if pr.returncode != 0 or not os.path.isfile(dub_wav):
                dub_wav = ""

    return srt_path, dub_wav, transcript_summary


# =============================================================================
# 3. RENDER FFMPEG B2 + B3 v1.1 (GRADIENT MƯỢT + LOGO ẢNH/CHỮ + ĐỘ MỜ + BAY XUNG QUANH)
# =============================================================================
COLOR_FILTERS = {
    "Clean": "eq=contrast=1.03:saturation=1.06:brightness=0.01",
    "Vivid": "eq=contrast=1.16:saturation=1.35:brightness=0.03",
    "Warm": "eq=contrast=1.08:saturation=1.22:brightness=0.02,colorbalance=rs=0.06:gs=0.02:bs=-0.06",
    "Cinema": "eq=contrast=1.22:saturation=0.84:brightness=-0.03",
    "Soft": "eq=contrast=0.93:saturation=0.94:brightness=0.05",
    "Dark": "eq=contrast=1.25:saturation=0.88:brightness=-0.08",
}


def build_ffmpeg_render_cmd(
    src_mp4: str,
    out_mp4: str,
    probe: Dict[str, Any],
    b2: Dict[str, Any],
    b3: Dict[str, Any],
    work_dir: str = "",
    srt_path: str = "",
    dub_wav: str = "",
    logo_img_path: str = "",
) -> Tuple[List[str], float, float]:
    use_b2 = bool(b2.get("enabled", True))
    quality, out_w, out_h = resolve_output_dims(b2)
    hi_sharp = quality in ("1080p", "2k")

    total_dur = max(3.0, float(probe.get("duration") or 10.0))
    trim_s = float(b2.get("trim_start") or 0.0) if use_b2 else 0.0
    trim_e = float(b2.get("trim_end") or 0.0) if use_b2 else 0.0
    trim_s = max(0.0, min(trim_s, max(0.0, total_dur - 3.5)))
    trim_dur = max(3.0, min(88.0, total_dur - trim_s - trim_e))

    speed = float(b2.get("speed") or 1.0) if use_b2 else 1.0
    speed = max(0.8, min(1.5, speed))
    if dub_wav:
        speed = 1.0

    orig_vol = max(0.0, min(2.0, float(b2.get("orig_volume", 100)) / 100.0)) if use_b2 else 1.0
    has_audio = bool(probe.get("has_audio"))

    # Quản lý chỉ số input động sạch sẽ cho FFmpeg
    cmd = ["ffmpeg", "-y", "-ss", f"{trim_s:.2f}", "-t", f"{trim_dur:.2f}", "-i", src_mp4]
    next_idx = 1

    dub_idx = -1
    silent_idx = -1
    if dub_wav and os.path.isfile(dub_wav):
        dub_idx = next_idx
        cmd += ["-i", dub_wav]
        next_idx += 1
    elif not has_audio:
        silent_idx = next_idx
        cmd += ["-f", "lavfi", "-t", f"{trim_dur / speed:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
        next_idx += 1

    grad_idx = -1
    grad_h = int(out_h * 0.30)
    if use_b2 and b2.get("gradient_enabled"):
        g_dir = work_dir or tempfile.gettempdir()
        grad_png = create_smooth_bottom_gradient_png(os.path.join(g_dir, "smooth_grad.png"), height=grad_h, max_alpha=190)
        grad_idx = next_idx
        cmd += ["-i", grad_png]
        next_idx += 1

    logo_idx = -1
    if use_b2 and logo_img_path and os.path.isfile(logo_img_path):
        logo_idx = next_idx
        cmd += ["-i", logo_img_path]
        next_idx += 1

    fc: List[str] = []

    # 1. Nền gương mờ + khung chính 9:16
    mirror_on = bool(use_b2 and b2.get("mirror_enabled", True))
    margin_pct = max(0, min(20, int(b2.get("mirror_margin", 6)))) if mirror_on else 0
    color_vf = COLOR_FILTERS.get(str(b2.get("color_preset") or "Clean"), "") if use_b2 else ""
    flip_vf = "hflip" if (use_b2 and b2.get("flip_h")) else ""

    fg_w = int(round(out_w * (1.0 - 2.0 * margin_pct / 100.0)))
    fg_h = int(round(out_h * (1.0 - 2.0 * margin_pct / 100.0)))
    fg_w -= fg_w % 2
    fg_h -= fg_h % 2

    sharp_vf = "unsharp=5:5:0.45:3:3:0.0" if hi_sharp else ""

    if mirror_on and margin_pct > 0:
        bg_chain = f"[0:v]scale={out_w}:{out_h}:force_original_aspect_ratio=increase:flags=lanczos,crop={out_w}:{out_h},hflip,boxblur=16:2"
        if color_vf:
            bg_chain += "," + color_vf
        fc.append(bg_chain + "[bg]")

        fg_parts = [f"scale={fg_w}:{fg_h}:force_original_aspect_ratio=decrease:flags=lanczos"]
        if flip_vf:
            fg_parts.append(flip_vf)
        if color_vf:
            fg_parts.append(color_vf)
        if sharp_vf:
            fg_parts.append(sharp_vf)
        fc.append(f"[0:v]{','.join(fg_parts)}[fg]")
        fc.append("[bg][fg]overlay=(W-w)/2:(H-h)/2[v0]")
    else:
        base_parts = [
            f"scale={out_w}:{out_h}:force_original_aspect_ratio=decrease:flags=lanczos",
            f"pad={out_w}:{out_h}:(ow-iw)/2:(oh-ih)/2:black",
        ]
        if flip_vf:
            base_parts.append(flip_vf)
        if color_vf:
            base_parts.append(color_vf)
        if sharp_vf:
            base_parts.append(sharp_vf)
        fc.append(f"[0:v]{','.join(base_parts)}[v0]")

    cur_v = "v0"

    # 2. Làm mờ dải phụ đề gốc phía dưới (B3 blur_bottom)
    if b3.get("blur_bottom"):
        bh = int(out_h * 0.14)
        by = int(out_h * 0.75)
        fc.append(f"[{cur_v}]split[v_main][v_bsrc]")
        fc.append(f"[v_bsrc]crop={out_w}:{bh}:0:{by},boxblur=18:2[v_bl]")
        fc.append(f"[v_main][v_bl]overlay=0:{by}[v1]")
        cur_v = "v1"

    # 3. Lớp phủ Gradient đáy chuyển sắc mượt (SỬA LỖI #2!)
    if grad_idx >= 0:
        gy = out_h - grad_h
        fc.append(f"[{grad_idx}:v]scale={out_w}:{grad_h}[vgrad]")
        fc.append(f"[{cur_v}][vgrad]overlay=0:{gy}[v2]")
        cur_v = "v2"

    # 4. In phụ đề Việt hóa B3 (nếu có) — đặt TRƯỚC bước setpts tốc độ
    if srt_path and os.path.isfile(srt_path):
        esc_srt = escape_sub_path(srt_path)
        if srt_path.lower().endswith(".ass"):
            # File .ASS đã mang sẵn PlayResX/PlayResY, kiểu viền/bóng/nền mờ, màu chữ, cỡ chữ & vị trí dọc chuẩn xác
            fc.append(f"[{cur_v}]subtitles='{esc_srt}'[vsub]")
        else:
            style = "FontName=Noto Sans,FontSize=10,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BackColour=&H78000000,BorderStyle=1,Outline=1.5,Shadow=1,Alignment=2,MarginV=48"
            fc.append(f"[{cur_v}]subtitles='{esc_srt}':force_style='{style}'[vsub]")
        cur_v = "vsub"

    # 5. Áp tốc độ & fps=30 trước khi chèn Logo bay (để thời gian `t` của chuyển động bay luôn đều mượt!)
    if abs(speed - 1.0) > 0.005:
        fc.append(f"[{cur_v}]setpts=PTS/{speed:.4f},fps=30[vspd]")
    else:
        fc.append(f"[{cur_v}]fps=30[vspd]")
    cur_v = "vspd"

    # 6. Logo đóng dấu (Ưu tiên Ảnh PNG -> nếu không có mới dùng Chữ; hỗ trợ Độ mờ, Kích thước & Bay xung quanh!)
    logo_pos = str(b2.get("logo_pos") or "top-right")
    logo_op = max(0.10, min(1.0, float(b2.get("logo_opacity", 85)) / 100.0))
    logo_scale = max(0.08, min(0.38, float(b2.get("logo_scale", 18)) / 100.0))
    logo_txt = escape_drawtext(b2.get("logo_text") or "") if use_b2 else ""

    if logo_idx >= 0:
        lw = max(48, int(round(out_w * logo_scale)))
        lw -= lw % 2
        fc.append(f"[{logo_idx}:v]scale={lw}:-1:flags=lanczos,format=rgba,colorchannelmixer=aa={logo_op:.2f}[vlogo]")
        if logo_pos == "bounce":
            vx = int(round(out_w * 0.14))
            vy = int(round(out_h * 0.055))
            ox = f"'20+abs(mod(t*{vx}\\,2*max(2\\,W-w-40))-max(2\\,W-w-40))'"
            oy = f"'36+abs(mod(t*{vy}\\,2*max(2\\,H-h-96))-max(2\\,H-h-96))'"
        else:
            ox = "W-w-26" if "right" in logo_pos else "26"
            oy = "H-h-40" if "bottom" in logo_pos else "36"
        fc.append(f"[{cur_v}][vlogo]overlay=x={ox}:y={oy}[vout]")
    elif logo_txt:
        font_path = find_vn_font()
        font_opt = f"fontfile='{escape_sub_path(font_path)}':" if font_path else ""
        fs = max(18, int(round(out_w * logo_scale * 0.22)))
        box_op = max(0.05, min(0.70, logo_op * 0.58))
        if logo_pos == "bounce":
            vx = int(round(out_w * 0.14))
            vy = int(round(out_h * 0.055))
            px = f"'20+abs(mod(t*{vx}\\,2*max(2\\,w-tw-40))-max(2\\,w-tw-40))'"
            py = f"'36+abs(mod(t*{vy}\\,2*max(2\\,h-th-96))-max(2\\,h-th-96))'"
        else:
            px = "w-tw-26" if "right" in logo_pos else "26"
            py = "h-th-40" if "bottom" in logo_pos else "36"
        fc.append(
            f"[{cur_v}]drawtext={font_opt}text='{logo_txt}':fontsize={fs}:fontcolor=white@{logo_op:.2f}:"
            f"box=1:boxcolor=black@{box_op:.2f}:boxborderw=10:x={px}:y={py}[vout]"
        )
    else:
        fc.append(f"[{cur_v}]null[vout]")

    # 7. Âm thanh (Gốc / Lồng tiếng B3 / Im lặng)
    if dub_idx >= 0:
        if has_audio and b3.get("keep_orig_audio_when_dub"):
            fc.append("[0:a]volume=0.15[aorig]")
            fc.append(f"[aorig][{dub_idx}:a]amix=inputs=2:duration=first:normalize=0[aout]")
        else:
            fc.append(f"[{dub_idx}:a]acopy[aout]")
    elif has_audio:
        a_parts = []
        if abs(speed - 1.0) > 0.005:
            a_parts.append(f"atempo={speed:.4f}")
        if abs(orig_vol - 1.0) > 0.01:
            a_parts.append(f"volume={orig_vol:.2f}")
        fc.append(f"[0:a]{','.join(a_parts) if a_parts else 'anull'}[aout]")
    else:
        fc.append(f"[{silent_idx}:a]acopy[aout]")

    v_preset = "faster" if hi_sharp else "veryfast"
    v_crf = "18" if hi_sharp else "22"
    a_bitrate = "192k" if hi_sharp else "128k"

    cmd += [
        "-filter_complex", ";".join(fc),
        "-map", "[vout]", "-map", "[aout]",
        "-map_metadata", "-1",
        "-c:v", "libx264", "-preset", v_preset, "-crf", v_crf, "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", a_bitrate, "-ar", "44100",
        "-movflags", "+faststart",
        "-shortest",
        out_mp4,
    ]
    return cmd, trim_s, trim_dur


# =============================================================================
# 4. ĐĂNG NGAY FACEBOOK REELS QUA META GRAPH API v21.0 (PUBLISHED)
# =============================================================================
def publish_facebook_reel_now(page_id: str, page_token: str, mp4_path: str, description: str) -> Tuple[str, str]:
    file_size = os.path.getsize(mp4_path)

    r1 = requests.post(
        f"{GRAPH_BASE}/{page_id}/video_reels",
        data={"upload_phase": "start", "access_token": page_token},
        timeout=30,
    )
    d1 = r1.json() if r1.content else {}
    if not r1.ok or not d1.get("video_id"):
        raise RuntimeError(f"Meta start lỗi: {d1.get('error', {}).get('message') or r1.text[:180]}")

    video_id = str(d1["video_id"])
    upload_url = d1.get("upload_url") or f"https://rupload.facebook.com/video-upload/{GRAPH_VER}/{video_id}"

    with open(mp4_path, "rb") as f:
        r2 = requests.post(
            upload_url,
            data=f,
            headers={
                "Authorization": f"OAuth {page_token}",
                "offset": "0",
                "file_size": str(file_size),
                "Content-Type": "application/octet-stream",
            },
            timeout=240,
        )
    d2 = r2.json() if r2.content else {}
    if not r2.ok or not d2.get("success"):
        raise RuntimeError(f"Meta upload lỗi: {d2.get('error', {}).get('message') or r2.text[:180]}")

    r3 = requests.post(
        f"{GRAPH_BASE}/{page_id}/video_reels",
        data={
            "upload_phase": "finish",
            "video_id": video_id,
            "video_state": "PUBLISHED",
            "description": description,
            "access_token": page_token,
        },
        timeout=45,
    )
    d3 = r3.json() if r3.content else {}
    if not r3.ok or not d3.get("success"):
        raise RuntimeError(f"Meta publish lỗi: {d3.get('error', {}).get('message') or r3.text[:180]}")

    post_id = str(d3.get("post_id") or "")
    return video_id, post_id


# =============================================================================
# 5. VÒNG LẶP CHÍNH XỬ LÝ TỪNG JOB
# =============================================================================
def report_job(payload: Dict[str, Any]) -> None:
    try:
        requests.post(
            f"{WORKER_URL}/api/runner/report",
            headers={"X-Runner-Secret": RUNNER_SECRET, "Content-Type": "application/json"},
            json=payload,
            timeout=30,
        )
    except Exception as exc:
        log(f"Cảnh báo không gửi được report về Worker: {exc}")


def process_one_job(item: Dict[str, Any], gemini_keys: List[str], pa2_url: str, fb_cookies: str = "") -> None:
    job = item["job"]
    page = item["page"]
    job_id = job["id"]
    log(f"=== BẮT ĐẦU JOB {job_id} | Fanpage: {page['name']} ===")

    with tempfile.TemporaryDirectory(prefix="2kar_") as work_dir:
        try:
            src_mp4, orig_title = download_source_video(job["source_url"], pa2_url, work_dir, fb_cookies_raw=fb_cookies)
            probe = ffprobe_video(src_mp4)
            if not probe["ok"]:
                raise RuntimeError("Video nguồn bị lỗi hoặc quá ngắn (<1.5s).")

            b2 = page.get("b2") or {}
            b3 = page.get("b3") or {}

            voice_mode = str(b3.get("voice_mode") or ("vi_female" if b3.get("dub_enabled") else "keep"))
            if voice_mode not in VOICE_PROFILES:
                voice_mode = "keep"
            want_sub = bool(b3.get("sub_enabled")) if "sub_enabled" in b3 else bool(b3.get("dub_enabled"))

            _, out_w, out_h = resolve_output_dims(b2)
            srt_path, dub_wav, transcript_hint = "", "", ""
            if want_sub or voice_mode != "keep":
                total_dur = max(3.0, float(probe["duration"]))
                ts = max(0.0, min(float(b2.get("trim_start") or 0.0), max(0.0, total_dur - 3.5))) if b2.get("enabled", True) else 0.0
                td = max(3.0, min(88.0, total_dur - ts - (float(b2.get("trim_end") or 0.0) if b2.get("enabled", True) else 0.0)))
                sub_desc = f"BẬT ({b3.get('sub_style','outline')}, cỡ {b3.get('sub_size',20)}, Y={b3.get('sub_pos_y',78)}%)" if want_sub else "Tắt"
                vnar_desc = "BẬT" if b3.get("visual_narration") else "Tắt"
                log(f"Đang chạy B3 (Phụ đề={sub_desc}, Giọng={voice_mode}, AI bình nhạc nền={vnar_desc})...")
                srt_path, dub_wav, transcript_hint = build_b3_sub_and_dub(
                    src_mp4,
                    ts,
                    td,
                    b3.get("target_lang") or "Tiếng Việt",
                    gemini_keys,
                    work_dir,
                    want_sub=want_sub,
                    voice_mode=voice_mode,
                    out_w=out_w,
                    out_h=out_h,
                    b3_cfg=b3,
                    page_name=page["name"],
                    orig_title=orig_title,
                    src_w=int(probe.get("width") or 0),
                    src_h=int(probe.get("height") or 0),
                )

            final_title = (
                rewrite_title_with_ai(
                    orig_title,
                    page["name"],
                    gemini_keys,
                    src_mp4=src_mp4,
                    duration=float(probe["duration"]),
                    work_dir=work_dir,
                    transcript_hint=transcript_hint,
                )
                if b3.get("ai_title", True)
                else (strip_urls_and_promo_links(orig_title) or page["name"])
            )
            final_comment = spin_shopee_comment(
                job.get("comment_text") or "",
                final_title,
                gemini_keys,
                bool(b3.get("ai_comment_spin", True)),
            )

            logo_img_path = decode_data_url_image(b2.get("logo_img") or "", work_dir) if b2.get("enabled", True) else ""

            out_mp4 = os.path.join(work_dir, "output_reels.mp4")
            cmd, _, _ = build_ffmpeg_render_cmd(
                src_mp4,
                out_mp4,
                probe,
                b2,
                b3,
                work_dir=work_dir,
                srt_path=srt_path,
                dub_wav=dub_wav,
                logo_img_path=logo_img_path,
            )
            q_lbl = str(b2.get("quality") or "720p").upper()
            log(f"Đang render FFmpeg B2/B3 v2.3 ({q_lbl} • Lanczos/CRF18) chuẩn 9:16 H.264/AAC...")
            pr = subprocess.run(cmd, capture_output=True, text=True, timeout=360)
            if pr.returncode != 0 or not os.path.isfile(out_mp4) or os.path.getsize(out_mp4) < 20000:
                raise RuntimeError(f"FFmpeg render lỗi: {(pr.stderr or '')[-240:]}")

            log(f"Render xong ({os.path.getsize(out_mp4)/1048576:.2f} MB). Đang ĐĂNG NGAY lên Fanpage {page['name']}...")
            video_id, post_id = publish_facebook_reel_now(page["page_id"], page["token"], out_mp4, final_title)
            reel_url = f"https://www.facebook.com/reel/{video_id}/"
            log(f"✅ ĐÃ ĐĂNG NGAY THÀNH CÔNG: {reel_url}")

            report_job({
                "job_id": job_id,
                "ok": True,
                "video_id": video_id,
                "post_id": post_id,
                "reel_url": reel_url,
                "final_title": final_title,
                "final_comment": final_comment,
            })
        except Exception as exc:
            err_msg = str(exc)[:280]
            log(f"❌ JOB {job_id} THẤT BẠI: {err_msg}")
            report_job({"job_id": job_id, "ok": False, "error": err_msg})


def main() -> None:
    if not WORKER_URL or not RUNNER_SECRET:
        log("❌ Thiếu biến môi trường WORKER_URL hoặc RUNNER_SECRET trong GitHub Secrets!")
        sys.exit(1)

    r = requests.post(
        f"{WORKER_URL}/api/runner/claim",
        headers={"X-Runner-Secret": RUNNER_SECRET, "Content-Type": "application/json"},
        json={"job_ids": JOB_IDS_INPUT},
        timeout=30,
    )
    if not r.ok:
        log(f"❌ Không kết nối được Worker /api/runner/claim: HTTP {r.status_code} {r.text[:160]}")
        sys.exit(1)

    data = r.json()
    jobs = data.get("jobs") or []
    gemini_keys = data.get("gemini_keys") or []
    pa2_url = str(data.get("pa2_url") or "").strip().rstrip("/")
    fb_cookies = str(data.get("fb_cookies") or os.environ.get("FB_COOKIES", "")).strip()

    if not jobs:
        log("ℹ️ Không có bài viết nào cần xử lý trong phiên này.")
        return

    log(f"Nhận {len(jobs)} bài viết cần Edit & Đăng ngay.")
    for item in jobs:
        process_one_job(item, gemini_keys, pa2_url, fb_cookies=fb_cookies)


if __name__ == "__main__":
    main()
