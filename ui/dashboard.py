from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame,
    QPushButton, QApplication, QSizePolicy
)
from PyQt6.QtCore import Qt, QTimer, QDateTime, QPropertyAnimation, QEasingCurve

from ui.widgets.cpu_widget import CpuWidget
from ui.widgets.memory_widget import MemoryWidget
from ui.widgets.disk_widget import DiskWidget
from ui.widgets.network_widget import NetworkWidget
from ui.widgets.battery_widget import BatteryWidget
from ui.widgets.process_widget import ProcessWidget
from ui.widgets.sysinfo_widget import SysInfoWidget
from ui.styles.theme import (
    BG_DEEP, BG_CARD, BG_CARD2, BLUE, BLUE_BRIGHT, BLUE_DIM,
    TEXT_SECONDARY, TEXT_PRIMARY, BORDER
)

from core.cpu import get_cpu_info
from core.memory import get_memory_info
from core.disk import get_disk_info
from core.network import get_network_info
from core.battery import get_battery_info
from core.processes import get_top_processes
from core.system_info import get_system_info

NAV_H       = 56   # height of the slim horizontal nav bar (increased from 46)
PANEL_W     = 380  # width of each drop-down panel (increased from 300)
PANEL_PAD   = 8    # padding inside panel


class NavTab(QPushButton):
    """A single tab button in the nav bar."""

    def __init__(self, icon: str, label: str, parent=None):
        super().__init__(parent)
        self.setText(f"{icon}\n{label}")
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(NAV_H)
        self._apply_style(False)

    def _apply_style(self, active: bool):
        bg     = BLUE_DIM  if active else "transparent"
        color  = BLUE_BRIGHT if active else TEXT_SECONDARY
        border = f"border-bottom: 2px solid {BLUE};" if active else "border-bottom: 2px solid transparent;"
        self.setStyleSheet(f"""
            QPushButton {{
                background: {bg};
                color: {color};
                font-size: 10px;
                font-family: 'Segoe UI';
                border: none;
                {border}
                border-radius: 0px;
                padding: 4px 14px;
            }}
            QPushButton:hover {{
                background: {BLUE_DIM};
                color: {BLUE_BRIGHT};
            }}
        """)

    def setChecked(self, checked: bool):
        super().setChecked(checked)
        self._apply_style(checked)


class Dashboard(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._active_idx  = None   # index of currently open panel, or None
        self._panels      = []
        self._tabs        = []
        self._setup_ui()
        self._setup_timers()

    # ── Build UI ──────────────────────────────────────────────────────────────
    def _setup_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── Nav bar ───────────────────────────────────────────────────────────
        self._nav = QFrame()
        self._nav.setFixedHeight(NAV_H)
        self._nav.setStyleSheet(f"""
            QFrame {{
                background: {BG_CARD};
                border-bottom: 1px solid {BORDER};
            }}
        """)
        nav_layout = QHBoxLayout(self._nav)
        nav_layout.setContentsMargins(6, 0, 6, 0)
        nav_layout.setSpacing(0)

        # Brand dot + name on the left
        dot = QLabel("●")
        dot.setStyleSheet(f"color: {BLUE}; font-size: 11px; background: transparent; border: none; padding-right: 4px;")
        nav_layout.addWidget(dot)

        brand = QLabel("SYS")
        brand.setStyleSheet(f"color: {BLUE_BRIGHT}; font-size: 11px; font-weight: bold; letter-spacing: 2px; background: transparent; border: none; padding-right: 10px;")
        nav_layout.addWidget(brand)

        # Vertical separator
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.VLine)
        sep.setFixedWidth(1)
        sep.setStyleSheet(f"background: {BORDER}; border: none;")
        nav_layout.addWidget(sep)

        # Tab definitions: (icon, short_label, card_widget)
        card_defs = [
            ("🖥",  "System",    SysInfoWidget()),
            ("⚙",   "CPU",       CpuWidget()),
            ("🧠",  "Memory",    MemoryWidget()),
            ("💾",  "Disk",      DiskWidget()),
            ("🌐",  "Network",   NetworkWidget()),
            ("🔋",  "Battery",   BatteryWidget()),
            ("📊",  "Processes", ProcessWidget()),
        ]

        for i, (icon, label, card) in enumerate(card_defs):
            tab = NavTab(icon, label)
            tab.clicked.connect(lambda checked, idx=i: self._on_tab_click(idx))
            nav_layout.addWidget(tab)
            self._tabs.append(tab)
            self._panels.append(card)

        nav_layout.addStretch()

        # Clock on the right
        self._clock_lbl = QLabel("")
        self._clock_lbl.setStyleSheet(
            f"color: {TEXT_SECONDARY}; font-size: 10px; background: transparent; border: none; padding: 0 10px;"
        )
        nav_layout.addWidget(self._clock_lbl)

        root.addWidget(self._nav)

        # ── Drop-down panel area ───────────────────────────────────────────────
        self._panel_area = QFrame()
        self._panel_area.setStyleSheet(f"background: {BG_DEEP}; border: none;")
        self._panel_area.setVisible(False)  # Start hidden
        self._panel_layout = QVBoxLayout(self._panel_area)
        self._panel_layout.setContentsMargins(0, 0, 0, 0)
        self._panel_layout.setSpacing(0)

        # Add all cards but keep them hidden initially
        for card in self._panels:
            self._panel_layout.addWidget(card)
            card.setVisible(False)

        root.addWidget(self._panel_area)

        # Store widget references for data updates
        self._sys_widget  = self._panels[0]
        self._cpu_widget  = self._panels[1]
        self._mem_widget  = self._panels[2]
        self._disk_widget = self._panels[3]
        self._net_widget  = self._panels[4]
        self._bat_widget  = self._panels[5]
        self._proc_widget = self._panels[6]

    # ── Tab toggle ────────────────────────────────────────────────────────────
    def _on_tab_click(self, idx: int):
        if self._active_idx == idx:
            # Same tab clicked — collapse
            self._close_panel()
        else:
            # Different tab — switch
            if self._active_idx is not None:
                self._panels[self._active_idx].setVisible(False)
                self._tabs[self._active_idx].setChecked(False)
            self._active_idx = idx
            self._tabs[idx].setChecked(True)
            self._panel_area.setVisible(True)  # Show panel area
            self._panels[idx].setVisible(True)
            self._panels[idx].adjustSize()
            self._resize_window()

    def _close_panel(self):
        if self._active_idx is not None:
            self._panels[self._active_idx].setVisible(False)
            self._tabs[self._active_idx].setChecked(False)
            self._active_idx = None
            # Hide the panel area entirely when nothing is active
            self._panel_area.setVisible(False)
            self._resize_window()

    # ── Dynamic resize ────────────────────────────────────────────────────────
    def _resize_window(self):
        from ui.app import MARGIN, MIN_PANEL_W

        QApplication.processEvents()

        win   = self.window()
        screen = QApplication.primaryScreen().availableGeometry()
        
        if self._active_idx is None:
            # No panel open - collapse to just nav bar
            nav_w = self._nav.sizeHint().width()
            win_w = nav_w
            win_h = NAV_H
            
            # Position at top-right corner
            new_x = screen.x() + screen.width() - win_w
            new_y = screen.y()
            
            # Use setFixedSize to prevent empty space
            win.setFixedSize(win_w, win_h)
            win.move(new_x, new_y)
        else:
            # Panel open - expand to show content
            nav_w = self._nav.sizeHint().width()
            win_w = max(nav_w, MIN_PANEL_W)
            
            card = self._panels[self._active_idx]
            card.setFixedWidth(win_w)
            card.adjustSize()
            QApplication.processEvents()
            
            panel_h = card.height()
            win_h = NAV_H + panel_h
            
            max_h = screen.height() - 2 * MARGIN
            win_h = min(win_h, max_h)
            
            # Keep at top-right corner
            new_x = screen.x() + screen.width() - win_w
            new_y = screen.y()
            
            # Use setFixedSize to enforce exact dimensions
            win.setFixedSize(win_w, win_h)
            win.move(new_x, new_y)

    # ── Timers ────────────────────────────────────────────────────────────────
    def _setup_timers(self):
        self._fast_timer = QTimer(self)
        self._fast_timer.timeout.connect(self._update_fast)
        self._fast_timer.start(1000)

        self._slow_timer = QTimer(self)
        self._slow_timer.timeout.connect(self._update_processes)
        self._slow_timer.start(5000)

        self._clock_timer = QTimer(self)
        self._clock_timer.timeout.connect(self._update_clock)
        self._clock_timer.start(1000)

        self._update_fast()
        self._update_processes()
        self._update_clock()
        self._update_sysinfo()

        # Size to nav bar only on start
        QTimer.singleShot(150, self._resize_window)

    def _update_clock(self):
        self._clock_lbl.setText(
            QDateTime.currentDateTime().toString("hh:mm:ss  ddd dd MMM")
        )

    def _update_fast(self):
        for fn, widget in [
            (get_cpu_info,     self._cpu_widget),
            (get_memory_info,  self._mem_widget),
            (get_disk_info,    self._disk_widget),
            (get_network_info, self._net_widget),
            (get_battery_info, self._bat_widget),
        ]:
            try:
                widget.update_data(fn())
            except Exception:
                pass

    def _update_processes(self):
        try:
            self._proc_widget.update_data(get_top_processes(7))
        except Exception:
            pass

    def _update_sysinfo(self):
        try:
            self._sys_widget.update_data(get_system_info())
        except Exception:
            pass
