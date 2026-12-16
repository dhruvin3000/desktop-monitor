# Desktop System Monitor

A sleek, horizontal navigation bar system monitor for Windows that displays real-time system stats in drop-down panels.

![Widget Preview](https://via.placeholder.com/800x100/0f1117/2979ff?text=SYS+MONITOR+%E2%80%A2+System+%E2%80%A2+CPU+%E2%80%A2+Memory+%E2%80%A2+Disk+%E2%80%A2+Network+%E2%80%A2+Battery+%E2%80%A2+Processes)

## Features

### 🎯 Core Functionality
- **Horizontal Nav Bar** - Compact bar at top-right of screen (~466px wide × 46px tall)
- **Tab-Based Panels** - Click any tab to open its monitoring panel, click again to close
- **Dynamic Sizing** - Window automatically sizes to fit content, no scrollbars
- **Always On Top** - Stays visible above other windows
- **Single Instance** - Prevents duplicate widgets from launching

### 📊 Monitoring Sections

| Tab | Monitors |
|-----|----------|
| **🖥 System** | Hostname, OS version, architecture, boot time, uptime |
| **⚙ CPU** | Total usage, per-core usage grid, frequency, core count |
| **🧠 Memory** | RAM usage (arc + stats), available memory, swap usage |
| **💾 Disk** | Read/write speeds (MB/s), per-partition usage with arcs |
| **🌐 Network** | Upload/download speeds, total sent/received, packet counts |
| **🔋 Battery** | Charge level, charging status, time remaining |
| **📊 Processes** | Top 7 by CPU usage, top 7 by memory usage |

### 🎨 Visual Design
- **Semi-Circular Progress Arcs**
  - Grey track shows full capacity
  - Colored fill shows usage (green < 60%, yellow 60-85%, red > 85%)
  - Percentage label inside the arc
- **Dark Theme** - `#08090d` background, `#2979ff` blue accents
- **Color-Coded Stats**
  - 🟢 Green: healthy/normal
  - 🟡 Yellow: moderate load
  - 🔴 Red: high load/warning
- **Clean Typography** - Segoe UI, 8-11pt, with letter-spacing

### ⚡ Performance
- **1-second refresh** for CPU, RAM, disk, network, battery
- **5-second refresh** for process list (expensive scan)
- **Lightweight** - ~88 MB RAM usage, minimal CPU overhead

---

## Installation

### Prerequisites
- **Python 3.12+**
- **Windows 10/11**

### Setup

```powershell
# Clone or download the project
cd C:\Users\dhruv\projects\desktop-monitor

# Install dependencies
pip install -r requirements.txt

# Launch the widget
python main.py
```

### Dependencies
```
PyQt6>=6.6.0      # UI framework
psutil>=6.0.0     # CPU, RAM, disk, network, battery, processes
GPUtil>=1.4.0     # NVIDIA GPU monitoring (optional)
pynvml>=11.5.0    # NVIDIA GPU temps (optional)
pyqtgraph>=0.13.0 # Graphing (unused in current version)
wmi>=1.5.1        # Windows Management Instrumentation
```

---

## Usage

### Starting the Widget
```powershell
python main.py
```

The widget appears as a slim horizontal bar at the **top-right** corner of your screen.

### Interacting
1. **Click any tab** (System, CPU, Memory, etc.) to open its panel
2. **Click the same tab again** to close the panel
3. **Click a different tab** to switch panels instantly
4. **Drag the bar** anywhere on screen (hold left-click on the nav bar)

### Stopping the Widget
- Close via Task Manager, or
- Kill all Python processes:
  ```powershell
  Get-Process python | Stop-Process -Force
  ```

---

## Project Structure

```
desktop-monitor/
├── main.py                     # Entry point, single-instance lock
├── requirements.txt            # Python dependencies
│
├── core/                       # Data collection modules
│   ├── cpu.py                  # CPU usage, freq, temps (via WMI)
│   ├── memory.py               # RAM + swap
│   ├── gpu.py                  # NVIDIA GPU (via pynvml)
│   ├── disk.py                 # Disk I/O, partition usage
│   ├── network.py              # Upload/download speeds
│   ├── battery.py              # Charge, time remaining
│   ├── processes.py            # Top processes by CPU/RAM
│   └── system_info.py          # Hostname, OS, uptime
│
└── ui/
    ├── app.py                  # Main window, positioning
    ├── dashboard.py            # Nav bar, tab logic, timers
    │
    ├── styles/
    │   └── theme.py            # Colors, usage thresholds
    │
    └── widgets/
        ├── base_card.py        # SectionCard, StatRow, MiniBar (arc), SemiArcSmall
        ├── cpu_widget.py       # CPU panel with per-core grid
        ├── memory_widget.py    # RAM + swap arcs
        ├── disk_widget.py      # Disk speeds + partition arcs
        ├── network_widget.py   # Network stats
        ├── battery_widget.py   # Battery arc + status
        ├── process_widget.py   # Process table (by CPU/RAM)
        └── sysinfo_widget.py   # System info panel
```

---

## Configuration

### Change Panel Width
Edit `ui/app.py`:
```python
MIN_PANEL_W = 320   # increase if content is clipped
```

### Adjust Refresh Rates
Edit `ui/dashboard.py` → `_setup_timers()`:
```python
self._fast_timer.start(1000)   # CPU/RAM/disk/net (ms)
self._slow_timer.start(5000)   # process list (ms)
```

### Color Thresholds
Edit `ui/styles/theme.py`:
```python
def usage_color(percent: float) -> str:
    if percent >= 85:    # red threshold
        return RED
    elif percent >= 60:  # yellow threshold
        return YELLOW
    return GREEN
```

### Arc Appearance
Edit `ui/widgets/base_card.py` → `MiniBar`:
```python
_STROKE   = 8      # arc line thickness
_LABEL_PT = 12     # percentage label font size
_MAX_DIAM = 120    # maximum arc diameter
```

---

## Troubleshooting

### Widget Not Visible
- **Off-screen?** The widget positions itself at `screen.width() - widget_width` from the top-right.
- **Check position:** Run `debug_layout.py` to inspect geometry.
- **Multiple monitors?** Widget uses `primaryScreen()` — may appear on wrong monitor.

### Content Clipped / Overlapping
- Increase `MIN_PANEL_W` in `app.py`
- All `StatRow` heights are fixed at 22px; section labels at 16px
- Run `python debug_layout.py` to find clipped labels

### High CPU Usage
- Reduce refresh rate in `_setup_timers()`
- Disable process monitoring (comment out `_slow_timer` in `dashboard.py`)

### GPU Not Detected
- Only NVIDIA GPUs are supported (via `pynvml`)
- Widget gracefully hides GPU section if no NVIDIA card found
- AMD/Intel GPUs: not currently supported

### CPU Temperature Shows "N/A"
- Windows blocks direct temp reads
- **Solution:** Download [OpenHardwareMonitor](https://openhardwaremonitor.org/), run as Administrator
- Keep it running in background — widget will auto-detect temps via WMI

### Process List Not Updating
- Some system processes require admin privileges
- Run `python main.py` as Administrator if needed

---

## Development

### Running Tests
```powershell
# Test all data modules
python -c "from core.cpu import get_cpu_info; print(get_cpu_info())"

# Check layout clipping
python debug_layout.py
```

### Adding a New Panel
1. Create widget in `ui/widgets/my_widget.py`:
   ```python
   from ui.widgets.base_card import SectionCard, StatRow, MiniBar
   
   class MyWidget(SectionCard):
       def __init__(self, parent=None):
           super().__init__("My Section", "🎯", parent)
           # build UI here
       
       def update_data(self, data: dict):
           # update from data dict
   ```

2. Add data module in `core/my_data.py`:
   ```python
   def get_my_data():
       return {"metric": 42}
   ```

3. Register in `ui/dashboard.py`:
   ```python
   from ui.widgets.my_widget import MyWidget
   from core.my_data import get_my_data
   
   # In card_defs:
   ("🎯", "MySection", MyWidget()),
   
   # In _update_fast():
   (get_my_data, self._my_widget),
   ```

---

## Known Limitations

- **Windows only** — uses `psutil`, `wmi`, `msvcrt` (Windows-specific)
- **NVIDIA GPU only** — AMD/Intel integrated graphics not supported
- **No historical graphs** — displays current values only
- **No configuration UI** — all settings in source files
- **Single monitor assumption** — positioning logic assumes one screen

---

## Roadmap / Future Enhancements

- [ ] Add GPU support for AMD/Intel (via Windows Performance Counters)
- [ ] Historical graphs (sparklines) for CPU/RAM/network
- [ ] Customizable color themes
- [ ] Settings panel (refresh rates, thresholds, panel visibility)
- [ ] Export stats to CSV/JSON
- [ ] System tray icon for quick show/hide
- [ ] Multi-monitor positioning awareness
- [ ] Linux/macOS support (via platform-specific backends)

---

## Credits

**Built by:** Dhruv  
**Framework:** PyQt6, psutil  
**Design:** Dark theme inspired by modern system monitors (htop, btop, Windows Terminal)

---

## License

MIT License - feel free to use, modify, and distribute.

---

## Changelog

### v1.0.0 (Current)
- ✅ Horizontal nav bar with 7 tabs
- ✅ Semi-circular progress arcs (grey track + colored fill)
- ✅ Dynamic window sizing (no scrollbars)
- ✅ CPU per-core usage grid with mini arcs
- ✅ Disk per-partition monitoring
- ✅ Process list (top 7 CPU + top 7 RAM)
- ✅ Single-instance lock
- ✅ Fixed-height layout (no clipping)
- ✅ Color-coded thresholds (green/yellow/red)

---

For issues or feature requests, check the project files or modify the source directly.
