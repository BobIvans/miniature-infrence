"""Process-tree termination utilities (cross-platform).

Real termination is verified on actual local subprocess trees in tests.
No shell=True; fixed argv only.
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time

try:
    import psutil  # type: ignore
except Exception:  # pragma: no cover - optional
    psutil = None


def _children_of(pid: int) -> list[int]:
    if psutil is not None:
        try:
            proc = psutil.Process(pid)
            return [p.pid for p in proc.children(recursive=False)]
        except Exception:
            return []
    # Fallback: OS-specific discovery.
    if sys.platform == "win32":
        return _win_children(pid)
    return _unix_children(pid)


def _win_children(pid: int) -> list[int]:
    try:
        out = subprocess.run(
            [
                "wmic",
                "process",
                "where",
                f"ParentProcessId={pid}",
                "get",
                "ProcessId",
            ],
            capture_output=True,
            text=True,
            timeout=10,
            shell=False,
        )
        result = []
        for line in out.stdout.splitlines():
            line = line.strip()
            if line.isdigit():
                result.append(int(line))
        return result
    except Exception:
        return []


def _unix_children(pid: int) -> list[int]:
    result = []
    try:
        for entry in os.listdir("/proc"):
            if not entry.isdigit():
                continue
            try:
                with open(f"/proc/{entry}/stat") as f:
                    parts = f.read().split()
                # ppid is field 4 (index 3)
                if int(parts[3]) == pid:
                    result.append(int(entry))
            except Exception:
                continue
    except Exception:
        pass
    return result


def list_descendants(pid: int) -> list[int]:
    out: list[int] = []
    stack = [pid]
    seen: set[int] = set()
    while stack:
        cur = stack.pop()
        for c in _children_of(cur):
            if c in seen:
                continue
            seen.add(c)
            out.append(c)
            stack.append(c)
    return out


def terminate_process_tree(
    root_pid: int, *, timeout: float = 5.0
) -> tuple[list[int], bool]:
    pids: set[int] = {root_pid}
    pids.update(list_descendants(root_pid))

    for pid in list(pids):
        try:
            if psutil is not None:
                psutil.Process(pid).terminate()
            elif sys.platform == "win32":
                subprocess.run(
                    ["taskkill", "/PID", str(pid), "/T", "/F"],
                    capture_output=True,
                    timeout=10,
                    shell=False,
                )
            else:
                os.kill(pid, signal.SIGTERM)
        except Exception:
            pass

    deadline = time.time() + timeout
    while time.time() < deadline:
        alive = [pid for pid in pids if _is_alive(pid)]
        if not alive:
            break
        time.sleep(0.1)

    for pid in list(pids):
        if _is_alive(pid):
            try:
                if psutil is not None:
                    psutil.Process(pid).kill()
                elif sys.platform == "win32":
                    subprocess.run(
                        ["taskkill", "/PID", str(pid), "/F"],
                        capture_output=True,
                        timeout=10,
                        shell=False,
                    )
                else:
                    os.kill(pid, signal.SIGKILL)
            except Exception:
                pass

    time.sleep(0.3)
    survivors = [pid for pid in pids if _is_alive(pid)]
    confirmed = len(survivors) == 0
    terminated = [pid for pid in pids if pid not in survivors]
    return (sorted(terminated), confirmed)


def _is_alive(pid: int) -> bool:
    if psutil is not None:
        try:
            p = psutil.Process(pid)
            return p.is_running() and p.status() != psutil.STATUS_ZOMBIE
        except Exception:
            return False
    if sys.platform == "win32":
        try:
            out = subprocess.run(
                ["tasklist", "/FI", f"PID eq {pid}", "/NH"],
                capture_output=True,
                text=True,
                timeout=10,
                shell=False,
            )
            return str(pid) in out.stdout
        except Exception:
            return False
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False


def spawn_test_tree():
    code = (
        "import time, subprocess, sys\n"
        "child1 = subprocess.Popen(\n"
        "    [sys.executable, '-c', 'import time; time.sleep(60)']\n"
        ")\n"
        "child2 = subprocess.Popen(\n"
        "    [sys.executable, '-c', 'import time; time.sleep(60)']\n"
        ")\n"
        "print(child1.pid, child2.pid, flush=True)\n"
        "time.sleep(60)\n"
    )
    proc = subprocess.Popen(
        ["python", "-c", code],
        stdout=subprocess.PIPE,
        text=True,
    )
    line = proc.stdout.readline() if proc.stdout else ""
    child_pids = []
    try:
        parts = line.split()
        child_pids = [int(x) for x in parts]
    except Exception:
        pass
    return proc, child_pids
