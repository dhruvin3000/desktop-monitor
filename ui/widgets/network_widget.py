from ui.widgets.base_card import SectionCard, StatRow
from ui.styles.theme import BLUE, BLUE_BRIGHT, GREEN, RED, TEXT_SECONDARY


class NetworkWidget(SectionCard):
    def __init__(self, parent=None):
        super().__init__("Network", "🌐", parent)
        self._build_ui()

    def _build_ui(self):
        self._down_row = StatRow("↓ Download", "0.0 KB/s")
        self.add_widget(self._down_row)
        self._up_row = StatRow("↑ Upload", "0.0 KB/s")
        self.add_widget(self._up_row)
        self._recv_row = StatRow("Total Received", "0 GB")
        self.add_widget(self._recv_row)
        self._sent_row = StatRow("Total Sent", "0 GB")
        self.add_widget(self._sent_row)
        self._pkt_recv_row = StatRow("Packets In", "0")
        self.add_widget(self._pkt_recv_row)
        self._pkt_sent_row = StatRow("Packets Out", "0")
        self.add_widget(self._pkt_sent_row)

    def update_data(self, data: dict):
        self._down_row.set_value(data.get("download_str", "0.0 KB/s"), GREEN)
        self._up_row.set_value(data.get("upload_str", "0.0 KB/s"), BLUE_BRIGHT)
        self._recv_row.set_value(f"{data.get('total_recv_gb', 0):.2f} GB", TEXT_SECONDARY)
        self._sent_row.set_value(f"{data.get('total_sent_gb', 0):.2f} GB", TEXT_SECONDARY)
        self._pkt_recv_row.set_value(f"{data.get('packets_recv', 0):,}", TEXT_SECONDARY)
        self._pkt_sent_row.set_value(f"{data.get('packets_sent', 0):,}", TEXT_SECONDARY)
