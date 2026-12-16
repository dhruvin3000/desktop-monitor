from ui.widgets.base_card import SectionCard, StatRow, MiniBar
from ui.styles.theme import usage_color, BLUE, BLUE_BRIGHT, GREEN, RED, YELLOW, TEXT_SECONDARY


class BatteryWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("Battery", "🔋", parent)
        self._build_ui()

    def _build_ui(self):
        self._arc = MiniBar(0, GREEN)
        self.add_widget(self._arc)
        self._status_row = StatRow("Status", "—")
        self.add_widget(self._status_row)
        self._time_row = StatRow("Time Remaining", "—")
        self.add_widget(self._time_row)

    def update_data(self, data: dict):
        if not data.get("available", False):
            self._arc.set_percent(0, TEXT_SECONDARY)
            self._status_row.set_value("Desktop / AC", BLUE_BRIGHT)
            self._time_row.set_value("—", TEXT_SECONDARY)
            return

        pct     = data.get("percent", 0)
        plugged  = data.get("plugged_in", False)
        charging = data.get("charging", False)

        color = RED if (pct <= 20 and not plugged) else YELLOW if pct <= 50 else GREEN

        self._arc.set_percent(pct, color)

        if plugged and charging:
            status, sc = "Charging ⚡", GREEN
        elif plugged:
            status, sc = "Plugged In (Full)", BLUE_BRIGHT
        else:
            status, sc = "On Battery", YELLOW

        self._status_row.set_value(status, sc)
        self._time_row.set_value(data.get("time_remaining", "N/A"), TEXT_SECONDARY)
