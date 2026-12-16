# ── Color palette ────────────────────────────────────────────────────────────
BG_DEEP       = "#08090d"
BG_CARD       = "#0f1117"
BG_CARD2      = "#13161f"
BORDER        = "#1c2030"

BLUE          = "#2979ff"
BLUE_DIM      = "#1a3a6b"
BLUE_BRIGHT   = "#64b5f6"

GREEN         = "#00e676"
GREEN_DIM     = "#1a4a2e"
GREEN_BRIGHT  = "#69f0ae"

RED           = "#ff1744"
RED_DIM       = "#4a1020"
RED_BRIGHT    = "#ff5252"

YELLOW        = "#ffd740"

TEXT_PRIMARY   = "#e8eaf0"
TEXT_SECONDARY = "#7a8098"
TEXT_DIM       = "#3d4260"

# ── Thresholds ────────────────────────────────────────────────────────────────
def usage_color(percent: float) -> str:
    if percent >= 85:
        return RED
    elif percent >= 60:
        return YELLOW
    return GREEN

def temp_color(temp: float) -> str:
    if temp >= 85:
        return RED
    elif temp >= 70:
        return YELLOW
    return GREEN

# ── Global stylesheet ─────────────────────────────────────────────────────────
GLOBAL_STYLE = f"""
QWidget {{
    background-color: {BG_DEEP};
    color: {TEXT_PRIMARY};
    font-family: 'Segoe UI', 'Consolas', monospace;
    font-size: 11px;
}}
QScrollArea {{
    border: none;
    background-color: transparent;
}}
QScrollBar:vertical {{
    background: {BG_CARD};
    width: 4px;
    border-radius: 2px;
}}
QScrollBar::handle:vertical {{
    background: {BLUE_DIM};
    border-radius: 2px;
    min-height: 20px;
}}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}
QToolTip {{
    background-color: {BG_CARD2};
    color: {TEXT_PRIMARY};
    border: 1px solid {BORDER};
    padding: 4px;
}}
"""

CARD_STYLE = f"""
QFrame {{
    background-color: {BG_CARD};
    border: 1px solid {BORDER};
    border-radius: 8px;
}}
"""
