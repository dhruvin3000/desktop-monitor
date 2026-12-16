from PyQt6.QtWidgets import QLabel, QHBoxLayout, QGridLayout, QFrame, QVBoxLayout, QSizePolicy
from PyQt6.QtCore import Qt
from ui.widgets.base_card import SectionCard, StatRow, MiniBar, SemiArcSmall
from ui.styles.theme import (
    usage_color, BLUE, BLUE_BRIGHT, GREEN, TEXT_SECONDARY,
    TEXT_PRIMARY, BG_CARD2
)

LABEL_H = 18   # fixed height for all section labels (increased from 16)


def _fixed_lbl(text, style):
    lbl = QLabel(text)
    lbl.setFixedHeight(LABEL_H)
    lbl.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
    lbl.setStyleSheet(style)
    return lbl


class CpuWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("CPU", "⚙", parent)
        self._build_ui()

    def _build_ui(self):
        self._name_lbl = _fixed_lbl(
            "Loading...",
            f"color: {BLUE_BRIGHT}; font-size: 11px; background: transparent; border: none;"
        )
        self._name_lbl.setFixedHeight(36)   # two-line room for long CPU names (increased from 32)
        self._name_lbl.setWordWrap(True)
        self.add_widget(self._name_lbl)

        self._total_row = StatRow("Total Usage", "0%")
        self.add_widget(self._total_row)
        self._total_arc = MiniBar(0, BLUE)
        self.add_widget(self._total_arc)

        self._freq_row = StatRow("Frequency", "— MHz")
        self.add_widget(self._freq_row)
        self._cores_row = StatRow("Cores", "—")
        self.add_widget(self._cores_row)

        sep = QFrame()
        sep.setFixedHeight(1)
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("color: #1c2030; background: #1c2030; border: none;")
        self.add_widget(sep)

        self.add_widget(_fixed_lbl(
            "PER CORE",
            f"color: {TEXT_SECONDARY}; font-size: 10px; letter-spacing:1px; background: transparent; border: none;"
        ))

        self._core_grid = QGridLayout()
        self._core_grid.setSpacing(4)
        self._core_grid.setContentsMargins(0, 0, 0, 0)
        self.add_layout(self._core_grid)
        self._core_arcs = []

    def _rebuild_core_grid(self, num_cores: int):
        for i in reversed(range(self._core_grid.count())):
            w = self._core_grid.itemAt(i).widget()
            if w:
                w.setParent(None)
        self._core_arcs.clear()

        # Calculate cell height based on actual arc dimensions
        from PyQt6.QtGui import QFont, QFontMetrics
        arc_half_h = int(SemiArcSmall._MAX_DIAM / 2 + SemiArcSmall._STROKE + 2)
        font = QFont("Segoe UI", SemiArcSmall._LABEL_PT, QFont.Weight.Bold)
        fm = QFontMetrics(font)
        text_h = fm.height()
        arc_total_h = arc_half_h + 4 + text_h + 4
        
        # Increase cell height with more generous padding
        cell_h = LABEL_H + 4 + arc_total_h + 8  # label + spacing + arc + bottom padding

        cols = 4
        for i in range(num_cores):
            row, col = divmod(i, cols)

            frame = QFrame()
            frame.setFixedHeight(cell_h)
            frame.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            frame.setStyleSheet(f"background: {BG_CARD2}; border-radius: 4px; border: none;")

            fl = QVBoxLayout(frame)
            fl.setContentsMargins(4, 6, 4, 6)  # Increased margins: left, top, right, bottom
            fl.setSpacing(4)  # Increased spacing between label and arc
            fl.setSizeConstraint(QVBoxLayout.SizeConstraint.SetMinimumSize)  # Changed to allow more flexibility

            lbl = QLabel(f"C{i}")
            lbl.setFixedHeight(LABEL_H)
            lbl.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
            lbl.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 9px; background: transparent; border: none;")
            lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            fl.addWidget(lbl)

            arc = SemiArcSmall(0, GREEN)
            fl.addWidget(arc)

            self._core_grid.addWidget(frame, row, col)
            self._core_arcs.append(arc)

    def update_data(self, data: dict):
        self._name_lbl.setText(data.get("name", "CPU"))

        total = data.get("total_percent", 0)
        color = usage_color(total)
        self._total_row.set_value(f"{total:.1f}%", color)
        self._total_arc.set_percent(total, color)

        freq = data.get("freq_current")
        freq_max = data.get("freq_max")
        if freq:
            freq_str = f"{int(freq)} MHz"
            if freq_max:
                freq_str += f" / {int(freq_max)} MHz"
            self._freq_row.set_value(freq_str, BLUE_BRIGHT)

        pc = data.get("physical_cores", 0)
        lc = data.get("logical_cores", 0)
        self._cores_row.set_value(f"{pc}P / {lc}L", BLUE_BRIGHT)

        per_core = data.get("per_core", [])
        if len(per_core) != len(self._core_arcs):
            self._rebuild_core_grid(len(per_core))

        for i, pct in enumerate(per_core):
            self._core_arcs[i].set_percent(pct, usage_color(pct))
