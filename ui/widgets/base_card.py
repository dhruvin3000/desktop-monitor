from PyQt6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QSizePolicy
from PyQt6.QtCore import Qt, pyqtSignal
from ui.styles.theme import (
    BG_CARD, BORDER, BLUE, TEXT_PRIMARY, TEXT_SECONDARY, BG_CARD2
)


class SectionCard(QFrame):
    """
    Content-only card — no built-in header.
    The nav bar in dashboard.py acts as the header/toggle.
    """
    toggled = pyqtSignal()

    def __init__(self, title: str, icon: str = "", parent=None):
        super().__init__(parent)
        self.setObjectName("SectionCard")
        self._title = title
        self._icon  = icon
        self._setup_frame()
        self._build_body()

    def _setup_frame(self):
        self.setStyleSheet(f"""
            QFrame#SectionCard {{
                background-color: {BG_CARD};
                border: 1px solid {BORDER};
                border-top: none;
                border-bottom-left-radius: 10px;
                border-bottom-right-radius: 10px;
            }}
        """)
        self._outer = QVBoxLayout(self)
        self._outer.setContentsMargins(10, 8, 10, 10)
        self._outer.setSpacing(0)
        self._outer.setSizeConstraint(QVBoxLayout.SizeConstraint.SetMinAndMaxSize)

    def _build_body(self):
        self.content = QVBoxLayout()
        self.content.setSpacing(6)  # Increased from 4 to 6 for better separation
        self.content.setContentsMargins(0, 0, 0, 0)
        self.content.setSizeConstraint(QVBoxLayout.SizeConstraint.SetMinAndMaxSize)
        self._outer.addLayout(self.content)

    def add_widget(self, widget):
        self.content.addWidget(widget)

    def add_layout(self, layout):
        self.content.addLayout(layout)


# ─────────────────────────────────────────────────────────────────────────────

class StatRow(QFrame):
    """A single key-value stat row — fixed 28 px height for better text visibility."""

    def __init__(self, label: str, value: str = "—", value_color: str = None, parent=None):
        super().__init__(parent)
        self.setFixedHeight(28)  # Increased from 24 to 28
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setStyleSheet("background: transparent; border: none;")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 2, 0, 2)  # Added vertical margins
        layout.setSpacing(4)

        self._label = QLabel(label)
        self._label.setFixedHeight(24)  # Increased from 20 to 24
        self._label.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self._label.setStyleSheet(
            f"color: {TEXT_SECONDARY}; font-size: 11px; background: transparent; border: none;"
        )
        self._label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._label, stretch=1)

        self._value = QLabel(value)
        self._value.setFixedHeight(24)  # Increased from 20 to 24
        self._value.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        color = value_color or TEXT_PRIMARY
        self._value.setStyleSheet(
            f"color: {color}; font-size: 11px; font-weight: bold; background: transparent; border: none;"
        )
        self._value.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        layout.addWidget(self._value)

    def set_value(self, value: str, color: str = None):
        self._value.setText(value)
        if color:
            self._value.setStyleSheet(
                f"color: {color}; font-size: 11px; font-weight: bold; background: transparent; border: none;"
            )


# ─────────────────────────────────────────────────────────────────────────────

class MiniBar(QFrame):
    """
    Semi-circular (180°) arc progress indicator.
    - Grey track shows the full unoccupied arc
    - Coloured arc overlaid shows the occupied portion
    - Percentage label sits inside the bowl
    Height is derived from _MAX_DIAM and _STROKE so the arc is never clipped.
    """

    _STROKE   = 10
    _LABEL_PT = 14
    _MAX_DIAM = 140   # max diameter in px; height = radius + 2*stroke

    def __init__(self, percent: float = 0, color: str = None, parent=None):
        super().__init__(parent)
        from ui.styles.theme import BLUE
        from PyQt6.QtGui import QFont, QFontMetrics
        self._color   = color or BLUE
        self._percent = max(0.0, min(100.0, percent))
        
        # Calculate required height:
        # - Arc semicircle: radius + stroke padding at top
        # - Text below arc: font height + padding
        arc_half_h = int(self._MAX_DIAM / 2 + self._STROKE + 2)  # top to arc endpoints
        
        font = QFont("Segoe UI", self._LABEL_PT, QFont.Weight.Bold)
        fm = QFontMetrics(font)
        text_h = fm.height()
        
        total_h = arc_half_h + 8 + text_h + 8  # arc + gap + text + bottom padding
        self.setFixedHeight(total_h)
        self.setStyleSheet("background: transparent; border: none;")
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

    def set_percent(self, percent: float, color: str = None):
        self._percent = max(0.0, min(100.0, percent))
        if color:
            self._color = color
        self.update()

    def paintEvent(self, event):
        from PyQt6.QtGui import QPainter, QColor, QPen, QFont, QFontMetrics
        from PyQt6.QtCore import QRectF

        TRACK_COLOR = "#2a2d3a"

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)

        w      = self.width()
        h      = self.height()
        stroke = self._STROKE

        # Cap diameter to _MAX_DIAM, also fit within widget width
        diameter = min(w - stroke * 2, self._MAX_DIAM)
        radius   = diameter / 2
        cx       = w / 2

        # Position arc at top with enough padding for stroke
        cy = radius + stroke + 2

        rect = QRectF(cx - radius, cy - radius, diameter, diameter)

        # ── Full 180° grey track ─────────────────────────────────────────────
        pen_track = QPen(QColor(TRACK_COLOR))
        pen_track.setWidth(stroke)
        pen_track.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen_track)
        painter.drawArc(rect, 0 * 16, 180 * 16)

        # ── Coloured filled arc ──────────────────────────────────────────────
        if self._percent > 0:
            span = int(self._percent / 100 * 180)
            pen_fill = QPen(QColor(self._color))
            pen_fill.setWidth(stroke)
            pen_fill.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen_fill)
            painter.drawArc(rect, 0 * 16, span * 16)

        # ── % label inside the bowl ──────────────────────────────────────────
        font = QFont("Segoe UI", self._LABEL_PT, QFont.Weight.Bold)
        painter.setFont(font)
        painter.setPen(QColor(self._color))
        
        # Position label text in the center of the arc's "bowl"
        # The bowl is the area from cy (arc endpoints) down to the bottom
        text = f"{int(self._percent)}%"
        fm = QFontMetrics(font)
        text_height = fm.height()
        
        # Position text starting at cy (arc bottom) with some padding
        text_y = cy + 8  # 8px below the arc endpoints
        label_rect = QRectF(0, text_y, w, text_height + 4)
        painter.drawText(label_rect, Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignTop,
                         text)

        painter.end()


class SemiArcSmall(MiniBar):
    """Compact semi-arc for the per-core CPU grid."""
    _STROKE   = 6
    _LABEL_PT = 9
    _MAX_DIAM = 64
    
    def __init__(self, percent: float = 0, color: str = None, parent=None):
        # Call QFrame's __init__ directly to override parent's height calculation
        from PyQt6.QtWidgets import QFrame
        from PyQt6.QtGui import QFont, QFontMetrics
        QFrame.__init__(self, parent)
        from ui.styles.theme import BLUE
        self._color   = color or BLUE
        self._percent = max(0.0, min(100.0, percent))
        
        # Calculate height for small arc with more generous spacing
        arc_half_h = int(self._MAX_DIAM / 2 + self._STROKE + 4)  # Increased top padding
        font = QFont("Segoe UI", self._LABEL_PT, QFont.Weight.Bold)
        fm = QFontMetrics(font)
        text_h = fm.height()
        
        total_h = arc_half_h + 6 + text_h + 6  # Increased gaps: 6px above and below text
        self.setFixedHeight(total_h)
        self.setStyleSheet("background: transparent; border: none;")
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
