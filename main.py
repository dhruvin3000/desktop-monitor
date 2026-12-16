import sys
import os
import tempfile
import warnings

# Suppress deprecation warnings from pynvml shim
warnings.filterwarnings("ignore", category=FutureWarning)

# Ensure the project root is on the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt

from ui.app import MonitorWindow

# Single-instance lock file
LOCK_FILE = os.path.join(tempfile.gettempdir(), "desktop_monitor.lock")


def acquire_lock():
    """Return a lock file handle if we are the only instance, else None."""
    import msvcrt
    try:
        fh = open(LOCK_FILE, "w")
        msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
        return fh
    except (OSError, IOError):
        return None


def main():
    lock = acquire_lock()
    if lock is None:
        print("Desktop Monitor is already running.")
        sys.exit(0)

    try:
        QApplication.setHighDpiScaleFactorRoundingPolicy(
            Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
        )
        app = QApplication(sys.argv)
        app.setApplicationName("Desktop Monitor")
        app.setOrganizationName("SysMonitor")

        window = MonitorWindow()
        window.show()

        sys.exit(app.exec())
    finally:
        try:
            import msvcrt
            msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
            lock.close()
            os.remove(LOCK_FILE)
        except Exception:
            pass


if __name__ == "__main__":
    main()
