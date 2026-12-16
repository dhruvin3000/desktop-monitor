"""
Quick diagnostic to identify clipped text under progress arcs.
Run this while the widget is open to see which labels are problematic.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication, QLabel, QFrame
from PyQt6.QtCore import QTimer
from ui.app import MonitorWindow

def check_all_labels(widget, parent_name="root"):
    """Recursively find all QLabel and check if they're clipped."""
    issues = []
    
    if isinstance(widget, QLabel):
        # Get label geometry in its parent's coordinate space
        geom = widget.geometry()
        parent = widget.parent()
        
        if parent:
            parent_height = parent.height()
            label_bottom = geom.y() + geom.height()
            
            # Check if label extends beyond parent's visible area
            if label_bottom > parent_height:
                overflow = label_bottom - parent_height
                text = widget.text()[:30] + "..." if len(widget.text()) > 30 else widget.text()
                issues.append({
                    'parent': parent_name,
                    'text': text,
                    'height': geom.height(),
                    'y_pos': geom.y(),
                    'overflow': overflow,
                    'parent_h': parent_height
                })
    
    # Recursively check children
    if hasattr(widget, 'children'):
        for child in widget.children():
            if isinstance(child, (QLabel, QFrame)):
                widget_name = child.objectName() or type(child).__name__
                issues.extend(check_all_labels(child, f"{parent_name}.{widget_name}"))
    
    return issues

def analyze_window():
    """Find the monitor window and check for clipped labels."""
    app = QApplication.instance()
    if not app:
        print("Widget not running!")
        return
    
    windows = app.topLevelWidgets()
    monitor_win = None
    
    for win in windows:
        if isinstance(win, MonitorWindow):
            monitor_win = win
            break
    
    if not monitor_win:
        print("MonitorWindow not found!")
        return
    
    print("=== CHECKING FOR CLIPPED LABELS ===\n")
    issues = check_all_labels(monitor_win, "MonitorWindow")
    
    if not issues:
        print("✓ No clipped labels detected!")
    else:
        print(f"⚠ Found {len(issues)} potentially clipped labels:\n")
        for i, issue in enumerate(issues, 1):
            print(f"{i}. {issue['parent']}")
            print(f"   Text: '{issue['text']}'")
            print(f"   Label height: {issue['height']}px, Y position: {issue['y_pos']}px")
            print(f"   Parent height: {issue['parent_h']}px")
            print(f"   Overflow: {issue['overflow']}px beyond parent\n")
    
    # Exit after check
    QTimer.singleShot(100, app.quit)

if __name__ == "__main__":
    # This will connect to the existing QApplication instance
    analyze_window()
