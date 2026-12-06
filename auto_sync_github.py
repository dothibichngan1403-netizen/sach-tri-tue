# -*- coding: utf-8 -*-
"""
Trình tự động đồng bộ Tủ Sách Trí Tuệ lên GitHub Pages (Dành cho PC Windows - Jenifer_DoNa).
Theo dõi tệp data/books_library.json (siêu nhẹ, tối ưu RAM 8 GB).
Mỗi khi tệp thay đổi, tự động git add -> git commit -> git push origin main.
Dừng an toàn bằng Ctrl + C.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "books_library.json"
POLL_SECONDS = 3.0


def find_git() -> str:
    portable = Path(r"D:\AntiGravity\Tools\MinGit\cmd\git.exe")
    if portable.exists():
        return str(portable)
    found = shutil.which("git")
    if found:
        return found
    raise FileNotFoundError("Không tìm thấy git.exe (đã kiểm tra D:\\AntiGravity\\Tools\\MinGit\\cmd\\git.exe và PATH).")


def file_sha256(path: Path) -> str:
    if not path.exists():
        return ""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_git(git_exe: str, args: list[str]) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    gh_bin = r"D:\AntiGravity\Tools\gh\bin"
    if Path(gh_bin).exists():
        env["PATH"] = gh_bin + os.pathsep + env.get("PATH", "")
    return subprocess.run(
        [git_exe, *args],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def sync_once(git_exe: str) -> bool:
    try:
        payload = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        total = len(payload.get("books", []))
    except Exception as e:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ⚠️ Tệp JSON đang ghi dở hoặc chưa hợp lệ ({e}), đợi lượt kế tiếp...")
        return False

    run_git(git_exe, ["add", "data/books_library.json"])
    st = run_git(git_exe, ["diff", "--cached", "--quiet", "data/books_library.json"])
    if st.returncode == 0:
        return True  # Không có thay đổi cần commit

    msg = f"Tu dong dong bo Tu Sach Tri Tue ({total} cuon) - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    c = run_git(git_exe, ["commit", "-m", msg])
    if c.returncode != 0:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ⚠️ Lỗi commit: {c.stderr.strip()}")
        return False

    p = run_git(git_exe, ["push", "origin", "main"])
    if p.returncode != 0:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] ⚠️ Lỗi push lên GitHub: {p.stderr.strip()}")
        return False

    print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ Đã đồng bộ thành công ({total} cuốn) lên GitHub Pages!")
    return True


def main():
    git_exe = find_git()
    print("=" * 68)
    print("☁️  AUTO SYNC GITHUB — SÁCH TRÍ TUỆ (Jenifer_DoNa)")
    print(f"📂 Theo dõi tệp: {DATA_FILE}")
    print(f"🔧 Git: {git_exe}")
    print("💡 Nhấn Ctrl + C để dừng an toàn bất cứ lúc nào.")
    print("=" * 68)

    if "--once" in sys.argv:
        ok = sync_once(git_exe)
        sys.exit(0 if ok else 1)

    last_hash = file_sha256(DATA_FILE)
    try:
        while True:
            time.sleep(POLL_SECONDS)
            cur_hash = file_sha256(DATA_FILE)
            if cur_hash and cur_hash != last_hash:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] 🔄 Phát hiện thay đổi trong books_library.json -> Đang đồng bộ lên GitHub...")
                if sync_once(git_exe):
                    last_hash = cur_hash
    except KeyboardInterrupt:
        print("\n🛑 Đã dừng trình đồng bộ an toàn.")


if __name__ == "__main__":
    main()
