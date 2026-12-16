from PyQt6.QtWidgets import QMainWindow, QApplication
from PyQt6.QtCore import Qt, QRect
import sys

from ui.dashboard import Dashboard, NAV_H
from ui.styles.theme import GLOBAL_STYLE

MARGIN       = 0
MIN_PANEL_W  = 400   # minimum window width when a panel is open (increased from 320)


class MonitorWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self._setup_window()
    
    def setGeometry(self, x, y, w, h):
        """Override to ensure window size exactly matches content."""
        super().setGeometry(x, y, w, h)
        # Force size constraints
        self.setFixedSize(w, h)

    def _pin_to_desktop(self):
        """Pin widget to desktop level (behind all windows) on Windows."""
        if sys.platform == 'win32':
            try:
                import ctypes
                from ctypes import wintypes
                
                # Get window handle
                hwnd = int(self.winId())
                
                # Windows API constants
                GWL_EXSTYLE = -20
                WS_EX_NOACTIVATE = 0x08000000  # Window won't be activated on click
                
                # Get current extended style
                GetWindowLongW = ctypes.windll.user32.GetWindowLongW
                SetWindowLongW = ctypes.windll.user32.SetWindowLongW
                SetWindowPos = ctypes.windll.user32.SetWindowPos
                
                ex_style = GetWindowLongW(hwnd, GWL_EXSTYLE)
                
                # Add WS_EX_NOACTIVATE so it doesn't steal focus
                ex_style |= WS_EX_NOACTIVATE
                SetWindowLongW(hwnd, GWL_EXSTYLE, ex_style)
                
                # HWND_BOTTOM = 1 - place at bottom of Z-order (above desktop, below normal windows)
                SWP_NOMOVE = 0x0002
                SWP_NOSIZE = 0x0001
                SWP_NOACTIVATE = 0x0010
                
                HWND_BOTTOM = 1
                SetWindowPos(hwnd, HWND_BOTTOM, 0, 0, 0, 0, 
                           SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE)
                
            except Exception as e:
                print(f"Could not pin to desktop: {e}")

    def _setup_window(self):
        self.setWindowTitle("Desktop Monitor")
        
        # Remove WindowStaysOnTopHint to allow it to stay behind normal windows
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)
        self.setStyleSheet(GLOBAL_STYLE)

        # Build dashboard first so sizeHint reflects real nav content
        dashboard = Dashboard(self)
        self.setCentralWidget(dashboard)
        
        # Remove default margins from central widget
        self.setContentsMargins(0, 0, 0, 0)

        self.adjustSize()
        nav_w = max(self.width(), MIN_PANEL_W)

        screen: QRect = QApplication.primaryScreen().availableGeometry()
        x = screen.width() - nav_w
        y = screen.y()
        self.setGeometry(x, y, nav_w, NAV_H)
        
        # Set size policy to allow shrinking
        from PyQt6.QtWidgets import QSizePolicy
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        
        # Pin to desktop level on Windows (behind all normal windows)
        self._pin_to_desktop()
