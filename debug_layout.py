import sys, os, warnings
sys.path.insert(0, os.path.abspath('.'))
warnings.filterwarnings('ignore')

from PyQt6.QtWidgets import QApplication, QLabel
app = QApplication(sys.argv)

from ui.widgets.cpu_widget import CpuWidget
from ui.widgets.memory_widget import MemoryWidget
from ui.widgets.disk_widget import DiskWidget
from ui.widgets.battery_widget import BatteryWidget
from core.cpu import get_cpu_info
from core.memory import get_memory_info
from core.disk import get_disk_info
from core.battery import get_battery_info

pairs = [
    (CpuWidget,     get_cpu_info),
    (MemoryWidget,  get_memory_info),
    (DiskWidget,    get_disk_info),
    (BatteryWidget, get_battery_info),
]

for cls, fn in pairs:
    w = cls()
    w.setFixedWidth(320)
    w.update_data(fn())
    app.processEvents()
    w.adjustSize()
    app.processEvents()
    print(f"\n{cls.__name__}: size={w.width()}x{w.height()}")
    for child in w.findChildren(QLabel):
        txt = child.text().strip()
        if txt:
            geo = child.geometry()
            # map to parent widget coordinates
            pos = child.mapTo(w, child.rect().topLeft())
            bottom = pos.y() + child.height()
            clipped = bottom > w.height() or child.height() < 8
            flag = "  <-- CLIPPED" if clipped else ""
            print(f"  '{txt[:35]:<35}' pos=({pos.x()},{pos.y()}) h={child.height()} bottom={bottom}{flag}")

app.quit()
