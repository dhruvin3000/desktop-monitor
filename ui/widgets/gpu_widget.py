from PyQt6.QtWidgets import QLabel, QFrame
from ui.widgets.base_card import SectionCard, StatRow, MiniBar
from ui.styles.theme import usage_color, temp_color, BLUE, BLUE_BRIGHT, TEXT_SECONDARY, GREEN


class GpuWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("GPU", "🎮", parent)
        self._gpu_sections = []
        self._no_gpu_lbl = QLabel("No NVIDIA GPU detected")
        self._no_gpu_lbl.setStyleSheet(f"color: {TEXT_SECONDARY}; font-size: 10px; background: transparent; border: none;")
        self.add_widget(self._no_gpu_lbl)

    def _add_gpu_section(self):
        section = {}

        name_lbl = QLabel("GPU")
        name_lbl.setStyleSheet(f"color: {BLUE_BRIGHT}; font-size: 10px; background: transparent; border: none;")
        name_lbl.setWordWrap(True)
        self.add_widget(name_lbl)
        section["name"] = name_lbl

        load_row = StatRow("GPU Load", "0%")
        self.add_widget(load_row)
        section["load_row"] = load_row

        load_bar = MiniBar(0, BLUE)
        self.add_widget(load_bar)
        section["load_bar"] = load_bar

        vram_row = StatRow("VRAM", "0 / 0 GB")
        self.add_widget(vram_row)
        section["vram_row"] = vram_row

        vram_bar = MiniBar(0, BLUE)
        self.add_widget(vram_bar)
        section["vram_bar"] = vram_bar

        temp_row = StatRow("Temperature", "— °C")
        self.add_widget(temp_row)
        section["temp_row"] = temp_row

        self._gpu_sections.append(section)
        return section

    def update_data(self, gpus: list):
        if not gpus:
            self._no_gpu_lbl.setVisible(True)
            return

        self._no_gpu_lbl.setVisible(False)

        while len(self._gpu_sections) < len(gpus):
            self._add_gpu_section()

        for i, gpu in enumerate(gpus):
            s = self._gpu_sections[i]
            s["name"].setText(gpu.get("name", f"GPU {i}"))

            load = gpu.get("load_percent", 0)
            lc = usage_color(load)
            s["load_row"].set_value(f"{load:.1f}%", lc)
            s["load_bar"].set_percent(load, lc)

            mem_used = gpu.get("mem_used_gb", 0)
            mem_total = gpu.get("mem_total_gb", 0)
            mem_pct = gpu.get("mem_percent", 0)
            mc = usage_color(mem_pct)
            s["vram_row"].set_value(f"{mem_used:.1f} / {mem_total:.1f} GB", mc)
            s["vram_bar"].set_percent(mem_pct, mc)

            temp = gpu.get("temperature")
            if temp is not None:
                s["temp_row"].set_value(f"{temp} °C", temp_color(temp))
            else:
                s["temp_row"].set_value("N/A", TEXT_SECONDARY)
