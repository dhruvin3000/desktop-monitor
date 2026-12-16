from ui.widgets.base_card import SectionCard, StatRow
from ui.styles.theme import BLUE_BRIGHT, TEXT_SECONDARY, GREEN


class SysInfoWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("System", "🖥", parent)
        self._build_ui()

    def _build_ui(self):
        self._host_row = StatRow("Hostname", "—")
        self.add_widget(self._host_row)
        self._os_row = StatRow("OS", "—")
        self.add_widget(self._os_row)
        self._arch_row = StatRow("Architecture", "—")
        self.add_widget(self._arch_row)
        self._boot_row = StatRow("Boot Time", "—")
        self.add_widget(self._boot_row)
        self._uptime_row = StatRow("Uptime", "—")
        self.add_widget(self._uptime_row)

    def update_data(self, data: dict):
        self._host_row.set_value(data.get("hostname", "—"), BLUE_BRIGHT)
        self._os_row.set_value(data.get("os", "—"), TEXT_SECONDARY)
        self._arch_row.set_value(data.get("architecture", "—"), TEXT_SECONDARY)
        self._boot_row.set_value(data.get("boot_time", "—"), TEXT_SECONDARY)
        self._uptime_row.set_value(data.get("uptime", "—"), GREEN)
