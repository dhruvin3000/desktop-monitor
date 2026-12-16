# Desktop Monitor - Usage Guide

## Quick Start

### Launch Options

**Option 1: Batch File (Easiest)**
```
Double-click: start.bat
```

**Option 2: PowerShell Script (Recommended)**
```powershell
.\Start-Monitor.ps1
```

**Option 3: Direct Python**
```powershell
python main.py
```

### Stop Widget

**Option 1:**
```
Double-click: stop.bat
```

**Option 2:**
```powershell
.\Stop-Monitor.ps1
```

**Option 3:**
```powershell
Get-Process python | Stop-Process -Force
```

---

## Interface Overview

### Nav Bar (Collapsed State)
```
┌────────────────────────────────────────────────────────────┐
│ ● SYS │ 🖥 System  ⚙ CPU  🧠 Memory  💾 Disk  🌐 Network  🔋 Battery  📊 Processes    12:34:56  Sat 15 Dec │
└────────────────────────────────────────────────────────────┘
```
- **46px tall** × **~466px wide**
- **Pinned** to top-right corner
- **Always on top** of other windows
- **Draggable** anywhere on screen

### Panel (Expanded State)
```
┌────────────────────────────────────────────────────────────┐
│ ● SYS │ 🖥 System  ⚙ CPU  🧠 Memory  💾 Disk  🌐 Network  🔋 Battery  📊 Processes    12:34:56  Sat 15 Dec │ ← active tab highlighted
└────────────────────────────────────────────────────────────┘
┌────────────────────────────────────────────────────────────┐
│                                                            │
│  CPU Name: Intel i7-1165G7                                 │
│                                                            │
│  Total Usage              85.2%                            │
│          ◠◠◠◠◠◠◠◠◠◠◠◠◠◠◠                                     │  ← semi-arc (grey + red)
│       ◠◠           85%          ◠◠                         │
│    ◠                               ◠                       │
│                                                            │
│  Frequency                2803 MHz / 2803 MHz              │
│  Cores                    4P / 8L                          │
│                                                            │
│  PER CORE                                                  │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐                          │
│  │ C0  │ │ C1  │ │ C2  │ │ C3  │                          │
│  │ ◠◠◠ │ │ ◠◠◠ │ │ ◠◠◠ │ │ ◠◠◠ │                          │
│  │ 87% │ │ 71% │ │ 88% │ │ 81% │                          │
│  └─────┘ └─────┘ └─────┘ └─────┘                          │
│  ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐                          │
│  │ C4  │ │ C5  │ │ C6  │ │ C7  │                          │
│  │ ◠◠◠ │ │ ◠◠◠ │ │ ◠◠◠ │ │ ◠◠◠ │                          │
│  │ 71% │ │ 52% │ │ 25% │ │ 23% │                          │
│  └─────┘ └─────┘ └─────┘ └─────┘                          │
│                                                            │
└────────────────────────────────────────────────────────────┘
```
- **320-466px wide** (matches nav bar width)
- **Height auto-fits** content (no scrollbar)
- **Click tab again** to collapse

---

## Color Legend

### Arc Colors
```
  ◠◠◠◠◠◠◠◠◠◠◠◠◠◠◠◠         Grey track = unoccupied space
  ◠◠           ◠◠         Colored fill = current usage
◠                  ◠
```

| Color | Threshold | Meaning |
|-------|-----------|---------|
| 🟢 **Green** | 0-59% | Healthy / Normal |
| 🟡 **Yellow** | 60-84% | Moderate Load |
| 🔴 **Red** | 85-100% | High Load / Warning |

### Temperature Colors (CPU/GPU)
| Color | Threshold | Meaning |
|-------|-----------|---------|
| 🟢 **Green** | < 70°C | Cool |
| 🟡 **Yellow** | 70-84°C | Warm |
| 🔴 **Red** | ≥ 85°C | Hot |

---

## Panel Details

### 🖥 System
```
Hostname:        LAPTOP-OU1B25P2
OS:              Windows 11
Architecture:    AMD64
Boot Time:       2026-11-25 20:36
Uptime:          473h 17m
```
- Static info, updates only on startup
- Shows system identity and uptime

### ⚙ CPU
```
Name:           Intel i7-1165G7

Total Usage:    75.3%  ← arc shows overall CPU load
Frequency:      2803 MHz / 2803 MHz
Cores:          4P / 8L  (physical / logical)

PER CORE:
[Grid of 8 mini-arcs showing each core's usage]
```
- **Total arc** = average across all cores
- **Per-core grid** = individual thread usage
- **Frequency** = current / max (dynamic boost)
- Updates every **1 second**

### 🧠 Memory
```
RAM Used:       17.8 / 19.7 GB  ← arc shows % full
Available:      1.9 GB free

SWAP:
Swap Used:      6.9 / 26.8 GB  ← arc shows % full
```
- **RAM arc** = physical memory usage
- **Swap arc** = page file usage (virtual memory)
- High swap = system is thrashing (slow)
- Updates every **1 second**

### 💾 Disk
```
Read Speed:     0.2 MB/s   ← instantaneous read rate
Write Speed:    1.9 MB/s   ← instantaneous write rate

PARTITIONS:
C:\ (C:\)
  Used:         208.6 / 236.9 GB  ← arc shows % full

D:\ (D:\)
  Used:         134.1 / 931.5 GB  ← arc shows % full
```
- **Speeds** = current I/O throughput (MB/s)
- **Arcs** = storage capacity per partition
- Shows all mounted NTFS partitions
- Updates every **1 second**

### 🌐 Network
```
↓ Download:     210.8 KB/s   ← current download speed
↑ Upload:       20.9 KB/s    ← current upload speed

Total Received: 1.25 GB      ← since boot
Total Sent:     0.21 GB      ← since boot
Packets In:     1,175,177
Packets Out:    619,342
```
- **Speeds** auto-scale (KB/s or MB/s)
- **Totals** reset on reboot
- Tracks all network interfaces combined
- Updates every **1 second**

### 🔋 Battery
```
           ◠◠◠◠◠◠◠◠◠◠◠◠◠
        ◠◠           71%        ◠◠   ← charge level
     ◠                            ◠

Status:         On Battery
Time Remaining: 2h 39m
```
- **Arc color**:
  - Green: > 50%
  - Yellow: 20-50%
  - Red: < 20% (and unplugged)
- **Status**:
  - "Charging ⚡" = plugged + charging
  - "Plugged In (Full)" = AC power, 100%
  - "On Battery" = unplugged
  - "Desktop / AC" = no battery (desktop PC)
- **Time Remaining** = battery estimate (N/A if charging)
- Updates every **1 second**

### 📊 Processes
```
PID   Name                   CPU%   MEM%
─────────────────────────────────────────
BY CPU:
1234  python.exe             12.3   2.1
5678  chrome.exe             8.5    15.2
...

BY MEMORY:
9012  chrome.exe             2.1    22.7
3456  Photoshop.exe          0.5    18.3
...
```
- **Top 7** by CPU usage
- **Top 7** by memory usage
- Same process may appear in both lists
- Updates every **5 seconds** (expensive scan)

---

## Tips & Tricks

### 1. Minimize Clutter
- Only open the panel you need
- Widget shrinks to nav bar when all panels closed
- No scrollbars = faster visual scanning

### 2. Monitor at a Glance
- **Green arc** = everything's fine, ignore
- **Yellow arc** = moderate load, worth checking
- **Red arc** = investigate immediately

### 3. Identify Performance Bottlenecks
- **CPU red + RAM green** = CPU-bound task (video encoding, compilation)
- **CPU green + RAM red** = memory-bound (Chrome with 100 tabs, Photoshop)
- **CPU green + Disk high** = I/O-bound (copying large files, Windows update)
- **Network high + CPU low** = downloading/uploading

### 4. Battery Management
- Watch **Time Remaining** to plan work without AC
- If < 20% and red, save work immediately
- "On Battery" at 100% = battery degraded (poor health)

### 5. Process Hunting
- Unexpected CPU spike? Check **Processes → BY CPU**
- Out of memory? Check **Processes → BY MEMORY**
- Kill culprit via Task Manager (widget is read-only)

### 6. Drag to Secondary Monitor
- Widget respects where you drag it
- Launches on primary monitor by default
- Drag to secondary monitor's top-right if multi-monitor setup

### 7. Keep It Always Visible
- Widget stays on top of all windows
- Useful during:
  - Gaming (monitor temps/CPU)
  - Video rendering (track progress via CPU usage)
  - Downloads (watch network speed)

### 8. Quick Relaunch
- Widget crashed? Run `start.bat` again
- Single-instance lock prevents duplicates

---

## Keyboard Shortcuts

**None currently implemented.**

Widget is fully mouse-driven:
- **Left-click tab** = open/close
- **Left-drag nav bar** = move window

---

## Troubleshooting Quick Reference

| Problem | Solution |
|---------|----------|
| Widget not visible | Check top-right corner; may be off-screen on multi-monitor |
| Content cut off | Increase `MIN_PANEL_W` in `app.py` |
| High CPU usage | Reduce refresh rate in `dashboard.py` |
| GPU not showing | Only NVIDIA supported; AMD/Intel ignored |
| CPU temp = N/A | Install OpenHardwareMonitor, run as Admin |
| Process list empty | Run widget as Administrator |
| Widget crashes | Check `python main.py` output for errors |
| Duplicate widgets | Single-instance lock prevents this; kill old process first |

---

## Performance Expectations

| Scenario | CPU Usage | RAM Usage |
|----------|-----------|-----------|
| Nav bar only (collapsed) | < 0.1% | ~60 MB |
| One panel open | 0.1-0.5% | ~70 MB |
| All panels cycling | 0.5-1.0% | ~88 MB |
| Process scan (5s pulse) | 2-3% spike | ~90 MB |

**Expected behavior:**
- Widget is **lightweight** — should not impact performance
- If > 2% sustained CPU → check for data collection errors
- If > 150 MB RAM → memory leak, restart widget

---

## Best Practices

1. **Don't leave all panels open** — visual clutter defeats the purpose
2. **Check process list when investigating lag** — it shows the real culprits
3. **Use color cues** — train yourself to spot red arcs immediately
4. **Close widget during gaming** — even 0.5% CPU matters in competitive games
5. **Relaunch weekly** — prevents slow memory creep from long uptimes

---

## Advanced: Auto-Start on Login

### Method 1: Task Scheduler (Recommended)
```powershell
# Create task to run at login
$action = New-ScheduledTaskAction -Execute "pythonw.exe" `
    -Argument "C:\Users\dhruv\projects\desktop-monitor\main.py" `
    -WorkingDirectory "C:\Users\dhruv\projects\desktop-monitor"

$trigger = New-ScheduledTaskTrigger -AtLogOn

Register-ScheduledTask -TaskName "Desktop Monitor" `
    -Action $action -Trigger $trigger `
    -Description "System monitor widget"
```

### Method 2: Startup Folder
```powershell
# Create shortcut in Startup folder
$WshShell = New-Object -comObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup\Desktop Monitor.lnk")
$Shortcut.TargetPath = "C:\Users\dhruv\projects\desktop-monitor\start.bat"
$Shortcut.WorkingDirectory = "C:\Users\dhruv\projects\desktop-monitor"
$Shortcut.Save()
```

---

For more details, see **README.md** or inspect the source code directly.
