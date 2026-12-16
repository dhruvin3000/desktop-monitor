from PyQt6.QtWidgets import QLabel, QSizePolicy
from ui.widgets.base_card import SectionCard, StatRow, MiniBar
from ui.styles.theme import usage_color, BLUE, BLUE_BRIGHT, TEXT_SECONDARY

LABEL_H = 18


class MemoryWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("Memory", "🧠", parent)
        self._build_ui()

    def _build_ui(self):
        self._ram_row = StatRow("RAM Used", "0 / 0 GB")
        self.add_widget(self._ram_row)
        self._ram_arc = MiniBar(0, BLUE)
        self.add_widget(self._ram_arc)
        self._ram_avail_row = StatRow("Available", "— GB")
        self.add_widget(self._ram_avail_row)

        swap_lbl = QLabel("SWAP")
        swap_lbl.setFixedHeight(LABEL_H)
        swap_lbl.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        swap_lbl.setStyleSheet(
            f"color: {TEXT_SECONDARY}; font-size: 10px; letter-spacing:1px; background: transparent; border: none;"
        )
        self.add_widget(swap_lbl)

        self._swap_row = StatRow("Swap Used", "0 / 0 GB")
        self.add_widget(self._swap_row)
        self._swap_arc = MiniBar(0, BLUE)
        self.add_widget(self._swap_arc)

    def update_data(self, data: dict):
        used  = data.get("ram_used_gb", 0)
        total = data.get("ram_total_gb", 0)
        pct   = data.get("ram_percent", 0)
        avail = data.get("ram_available_gb", 0)
        color = usage_color(pct)

        self._ram_row.set_value(f"{used:.1f} / {total:.1f} GB", color)
        self._ram_arc.set_percent(pct, color)
        self._ram_avail_row.set_value(f"{avail:.1f} GB free", BLUE_BRIGHT)

        s_used  = data.get("swap_used_gb", 0)
        s_total = data.get("swap_total_gb", 0)
        s_pct   = data.get("swap_percent", 0)
        s_color = usage_color(s_pct)
        self._swap_row.set_value(f"{s_used:.1f} / {s_total:.1f} GB", s_color)
        self._swap_arc.set_percent(s_pct, s_color)
