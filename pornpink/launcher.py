import ctypes
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPILED_EXE = ROOT / "PornPink.exe"
COMPILED_INTERNAL = ROOT / "_internal"
STOP_FILENAME = "live.stop"
STATE_FILENAME = "live_state.json"
PROCESS_TERMINATE = 0x0001
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
STILL_ACTIVE = 259


def _data_dir():
    override = os.environ.get("PORNPINK_APP_DATA")
    if override:
        return Path(override)
    local = os.environ.get("LOCALAPPDATA")
    if local:
        return Path(local) / "PornPink Desktop"
    return Path.home() / ".pornpink-desktop"


def _kernel32():
    return ctypes.WinDLL("kernel32", use_last_error=True)


def _worker_pid():
    try:
        data = json.loads(
            (_data_dir() / STATE_FILENAME).read_text(encoding="utf-8")
        )
        return int((data or {}).get("worker_pid") or 0)
    except (OSError, ValueError, TypeError, OverflowError):
        return 0


def _open_process(pid):
    kernel32 = _kernel32()
    kernel32.OpenProcess.argtypes = [
        ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong,
    ]
    kernel32.OpenProcess.restype = ctypes.c_void_p
    return kernel32.OpenProcess(
        PROCESS_TERMINATE | PROCESS_QUERY_LIMITED_INFORMATION, False, int(pid),
    )


def _pid_alive(pid):
    if not pid:
        return False
    handle = _open_process(pid)
    if not handle:
        return False
    try:
        code = ctypes.c_ulong()
        kernel32 = _kernel32()
        kernel32.GetExitCodeProcess.argtypes = [
            ctypes.c_void_p, ctypes.POINTER(ctypes.c_ulong),
        ]
        kernel32.GetExitCodeProcess.restype = ctypes.c_int
        if not kernel32.GetExitCodeProcess(handle, ctypes.byref(code)):
            return False
        return code.value == STILL_ACTIVE
    finally:
        _close_handle(handle)


def _image_name(pid):
    if not pid:
        return ""
    handle = _open_process(pid)
    if not handle:
        return ""
    try:
        kernel32 = _kernel32()
        kernel32.QueryFullProcessImageNameW.argtypes = [
            ctypes.c_void_p,
            ctypes.c_ulong,
            ctypes.c_wchar_p,
            ctypes.POINTER(ctypes.c_ulong),
        ]
        kernel32.QueryFullProcessImageNameW.restype = ctypes.c_int
        buffer = ctypes.create_unicode_buffer(32768)
        size = ctypes.c_ulong(len(buffer))
        if not kernel32.QueryFullProcessImageNameW(
            handle, 0, buffer, ctypes.byref(size),
        ):
            return ""
        return Path(buffer.value).name.lower()
    finally:
        _close_handle(handle)


def _terminate(pid):
    handle = _open_process(pid)
    if not handle:
        return
    try:
        kernel32 = _kernel32()
        kernel32.TerminateProcess.argtypes = [
            ctypes.c_void_p, ctypes.c_uint,
        ]
        kernel32.TerminateProcess(handle, 1)
    finally:
        _close_handle(handle)


def _close_handle(handle):
    kernel32 = _kernel32()
    kernel32.CloseHandle.argtypes = [ctypes.c_void_p]
    kernel32.CloseHandle(handle)


def stop_legacy_worker():
    pid = _worker_pid()
    if not _pid_alive(pid) or _image_name(pid) == "pornpink.exe":
        return
    stop_file = _data_dir() / STOP_FILENAME
    try:
        stop_file.write_text("1", encoding="utf-8")
    except OSError:
        pass
    deadline = time.monotonic() + 3.0
    while time.monotonic() < deadline:
        if not _pid_alive(pid):
            break
        time.sleep(0.2)
    if _pid_alive(pid):
        _terminate(pid)
    try:
        stop_file.unlink()
    except OSError:
        pass


def cleanup_legacy_source():
    package = ROOT / "pornpink"
    if not package.is_dir():
        return
    for entry in package.iterdir():
        if entry.name == "launcher.py":
            continue
        try:
            if entry.is_dir():
                shutil.rmtree(entry, ignore_errors=True)
            else:
                entry.unlink()
        except OSError:
            pass


def launch_compiled():
    if not COMPILED_EXE.is_file():
        return False
    stop_legacy_worker()
    if COMPILED_INTERNAL.is_dir():
        cleanup_legacy_source()
    flags = 0
    if os.name == "nt":
        flags = getattr(subprocess, "DETACHED_PROCESS", 0)
        flags |= getattr(subprocess, "CREATE_NO_WINDOW", 0)
    subprocess.Popen(
        [str(COMPILED_EXE)],
        cwd=str(ROOT),
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=flags,
        close_fds=True,
    )
    return True


if __name__ == "__main__":
    if launch_compiled():
        raise SystemExit(0)
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from pornpink.app import main
    raise SystemExit(main())
