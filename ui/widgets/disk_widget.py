from PyQt6.QtWidgets import QLabel, QSizePolicy
from ui.widgets.base_card import SectionCard, StatRow, MiniBar
from ui.styles.theme import usage_color, BLUE, BLUE_BRIGHT, GREEN, TEXT_SECONDARY

LABEL_H = 18


class DiskWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("Disk", "💾", parent)

        self._read_row  = StatRow("Read Speed",  "0.0 MB/s")
        self.add_widget(self._read_row)
        self._write_row = StatRow("Write Speed", "0.0 MB/s")
        self.add_widget(self._write_row)

        part_lbl = QLabel("PARTITIONS")
        part_lbl.setFixedHeight(LABEL_H)
        part_lbl.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        part_lbl.setStyleSheet(
            f"color: {TEXT_SECONDARY}; font-size: 10px; letter-spacing:1px; background: transparent; border: none;"
        )
        self.add_widget(part_lbl)

        self._partition_widgets = []

    def _add_partition_section(self):
        s = {}

        lbl = QLabel("")
        lbl.setFixedHeight(LABEL_H)
        lbl.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        lbl.setStyleSheet(f"color: {BLUE_BRIGHT}; font-size: 10px; background: transparent; border: none;")
        self.add_widget(lbl)
        s["label"] = lbl

        row = StatRow("Used", "—")
        self.add_widget(row)
        s["row"] = row

        arc = MiniBar(0, BLUE)
        self.add_widget(arc)
        s["arc"] = arc

        self._partition_widgets.append(s)
        return s

    def update_data(self, data: dict):
        self._read_row.set_value(f"{data.get('read_mb_s', 0):.1f} MB/s",  GREEN)
        self._write_row.set_value(f"{data.get('write_mb_s', 0):.1f} MB/s", BLUE_BRIGHT)

        parts = data.get("partitions", [])
        while len(self._partition_widgets) < len(parts):
            self._add_partition_section()

        for i, p in enumerate(parts):
            s     = self._partition_widgets[i]
            dev   = p.get("device", "").replace("\\\\?\\", "")
            mp    = p.get("mountpoint", "")
            s["label"].setText(f"{dev} ({mp})")
            pct   = p.get("percent", 0)
            color = usage_color(pct)
            used  = p.get("used_gb", 0)
            total = p.get("total_gb", 0)
            s["row"].set_value(f"{used:.1f} / {total:.1f} GB", color)
            s["arc"].set_percent(pct, color)
