from PyQt6.QtWidgets import QLabel, QFrame, QHBoxLayout, QVBoxLayout
from PyQt6.QtCore import Qt
from ui.widgets.base_card import SectionCard
from ui.styles.theme import (
    BLUE, BLUE_BRIGHT, GREEN, RED, TEXT_SECONDARY, TEXT_PRIMARY,
    BG_CARD2, usage_color
)


def _make_proc_row(pid, name, cpu_pct, mem_pct):
    frame = QFrame()
    frame.setStyleSheet(f"background: {BG_CARD2}; border-radius: 4px; border: none; margin: 1px 0;")
    layout = QHBoxLayout(frame)
    layout.setContentsMargins(6, 3, 6, 3)
    layout.setSpacing(4)

    pid_lbl = QLabel(str(pid))
    pid_lbl.setFixedWidth(38)
    pid_lbl.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 9px; background: transparent; border: none;")
    layout.addWidget(pid_lbl)

    name_lbl = QLabel(name[:20])
    name_lbl.setStyleSheet(f"color: {TEXT_PRIMARY}; font-size: 9px; background: transparent; border: none;")
    layout.addWidget(name_lbl, stretch=1)

    cpu_lbl = QLabel(f"{cpu_pct:.1f}%")
    cpu_lbl.setFixedWidth(38)
    cpu_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
    cpu_lbl.setStyleSheet(f"color: {usage_color(cpu_pct)}; font-size: 9px; font-weight: bold; background: transparent; border: none;")
    layout.addWidget(cpu_lbl)

    mem_lbl = QLabel(f"{mem_pct:.1f}%")
    mem_lbl.setFixedWidth(38)
    mem_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
    mem_lbl.setStyleSheet(f"color: {usage_color(mem_pct)}; font-size: 9px; font-weight: bold; background: transparent; border: none;")
    layout.addWidget(mem_lbl)

    return frame


class ProcessWidget(SectionCard):
    def __init__(self, parent=None):
        # super().__init__ fully builds the card (header + body) before we add content
        super().__init__("Top Processes", "📊", parent)

        self._cpu_container = QVBoxLayout()
        self._cpu_container.setSpacing(1)
        self._mem_container = QVBoxLayout()
        self._mem_container.setSpacing(1)

        # Column header row (renamed from _build_header to avoid clashing with SectionCard)
        self._build_col_header()
        self._build_sections()

    def _build_col_header(self):
        hdr = QFrame()
        hdr.setStyleSheet("background: transparent; border: none;")
        hl = QHBoxLayout(hdr)
        hl.setContentsMargins(6, 0, 6, 0)
        hl.setSpacing(4)

        for text, width in [("PID", 38), ("Name", 0), ("CPU%", 38), ("MEM%", 38)]:
            lbl = QLabel(text)
            lbl.setStyleSheet(f"color: {BLUE}; font-size: 9px; letter-spacing:1px; background: transparent; border: none;")
            if width:
                lbl.setFixedWidth(width)
            if text == "Name":
                hl.addWidget(lbl, stretch=1)
            elif text in ("CPU%", "MEM%"):
                lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
                hl.addWidget(lbl)
            else:
                hl.addWidget(lbl)

        self.add_widget(hdr)

    def _build_sections(self):
        cpu_title = QLabel("BY CPU")
        cpu_title.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 9px; letter-spacing:1px; margin-top:2px; background: transparent; border: none;")
        self.add_widget(cpu_title)
        self.add_layout(self._cpu_container)

        mem_title = QLabel("BY MEMORY")
        mem_title.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 9px; letter-spacing:1px; margin-top:4px; background: transparent; border: none;")
        self.add_widget(mem_title)
        self.add_layout(self._mem_container)

    def _clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

    def update_data(self, data: dict):
        self._clear_layout(self._cpu_container)
        self._clear_layout(self._mem_container)

        for proc in data.get("by_cpu", []):
            row = _make_proc_row(proc["pid"], proc["name"], proc["cpu_percent"], proc["mem_percent"])
            self._cpu_container.addWidget(row)

        for proc in data.get("by_mem", []):
            row = _make_proc_row(proc["pid"], proc["name"], proc["cpu_percent"], proc["mem_percent"])
            self._mem_container.addWidget(row)
