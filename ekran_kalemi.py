import sys
import os
import math
import time
import random
from PyQt6.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QPushButton, QFrame,
    QSlider, QLabel, QMenu, QFileDialog, QWidgetAction
)
from PyQt6.QtCore import Qt, QPoint, QPointF, QTimer, QEvent, QSize, QRectF, QMarginsF
from PyQt6.QtGui import (
    QPainter, QPen, QColor, QPixmap, QKeySequence,
    QShortcut, QPolygonF, QBrush, QTabletEvent, QIcon,
    QLinearGradient, QPdfWriter, QPageSize, QPageLayout
)


def kaynak_yolu(dosya_adi: str) -> str:
    """PyInstaller (--onefile / --onedir) ve MSIX paketlerinde dosya yolunu doğru çözer."""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, dosya_adi)
    base_dir = os.path.dirname(os.path.abspath(__file__))
    yol = os.path.join(base_dir, dosya_adi)
    if os.path.exists(yol):
        return yol
    return os.path.join(os.path.abspath("."), dosya_adi)


def create_tool_icon(tool_name: str, color_hex: str = "#f0f0f5") -> QIcon:
    """Emoji yerine keskin, modern vektörel ikonlar çizer."""
    pix = QPixmap(32, 32)
    pix.fill(Qt.GlobalColor.transparent)
    p = QPainter(pix)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    c = QColor(color_hex)

    if tool_name == "fountain":
        p.setPen(QPen(c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        poly = QPolygonF([QPointF(16, 4), QPointF(24, 18), QPointF(20, 27), QPointF(12, 27), QPointF(8, 18)])
        p.drawPolygon(poly)
        p.drawLine(QPointF(16, 4), QPointF(16, 17))
        p.setBrush(QBrush(c))
        p.drawEllipse(QPointF(16, 18), 2.2, 2.2)

    elif tool_name == "ballpoint":
        p.setPen(QPen(c, 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(7, 25), QPointF(23, 9))
        p.setBrush(QBrush(c))
        p.drawPolygon(QPolygonF([QPointF(5, 27), QPointF(7, 21), QPointF(11, 25)]))

    elif tool_name == "brush":
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(c))
        p.drawEllipse(QPointF(18, 12), 6.5, 6.5)
        p.drawPolygon(QPolygonF([QPointF(12, 13), QPointF(23, 17), QPointF(7, 27)]))

    elif tool_name == "highlighter":
        p.setPen(QPen(c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawPolygon(QPolygonF([QPointF(11, 6), QPointF(21, 6), QPointF(21, 20), QPointF(11, 20)]))
        p.setBrush(QBrush(c))
        p.drawPolygon(QPolygonF([QPointF(11, 20), QPointF(21, 20), QPointF(18, 27), QPointF(11, 25)]))

    elif tool_name == "laser":
        p.setPen(QPen(QColor("#ff4757"), 2.2))
        p.drawEllipse(QPointF(16, 16), 9, 9)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(QColor("#ffffff")))
        p.drawEllipse(QPointF(16, 16), 3.8, 3.8)

    elif tool_name == "arrow":
        p.setPen(QPen(c, 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(8, 24), QPointF(23, 9))
        p.setBrush(QBrush(c))
        p.drawEllipse(QPointF(8, 24), 3.5, 3.5)
        p.drawPolygon(QPolygonF([QPointF(25, 7), QPointF(17, 8), QPointF(24, 15)]))

    elif tool_name == "eraser":
        p.setPen(QPen(c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawRoundedRect(6, 10, 20, 13, 3, 3)
        p.drawLine(QPointF(14, 10), QPointF(14, 23))

    elif tool_name == "undo":
        p.setPen(QPen(c, 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawArc(8, 10, 16, 14, 0, 180 * 16)
        p.drawLine(QPointF(8, 17), QPointF(5, 13))
        p.drawLine(QPointF(8, 17), QPointF(12, 13))

    elif tool_name == "notebook":
        p.setPen(QPen(c, 2.1, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawRoundedRect(7, 4, 18, 24, 2.5, 2.5)
        p.drawLine(QPointF(11, 5), QPointF(11, 27))
        p.drawLine(QPointF(14, 11), QPointF(22, 11))
        p.drawLine(QPointF(14, 16), QPointF(22, 16))
        p.drawLine(QPointF(14, 21), QPointF(20, 21))

    elif tool_name == "prev_page":
        p.setPen(QPen(c, 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawLine(QPointF(19, 8), QPointF(12, 16))
        p.drawLine(QPointF(12, 16), QPointF(19, 24))

    elif tool_name == "next_page":
        p.setPen(QPen(c, 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawLine(QPointF(13, 8), QPointF(20, 16))
        p.drawLine(QPointF(20, 16), QPointF(13, 24))

    elif tool_name == "add_page":
        p.setPen(QPen(c, 2.4, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(16, 8), QPointF(16, 24))
        p.drawLine(QPointF(8, 16), QPointF(24, 16))

    elif tool_name == "save":
        p.setPen(QPen(c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawLine(QPointF(16, 6), QPointF(16, 20))
        p.drawLine(QPointF(11, 15), QPointF(16, 20))
        p.drawLine(QPointF(21, 15), QPointF(16, 20))
        p.drawLine(QPointF(7, 25), QPointF(25, 25))

    elif tool_name == "desktop":
        p.setPen(QPen(c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        p.drawRoundedRect(5, 6, 22, 15, 2.5, 2.5)
        p.drawLine(QPointF(12, 25), QPointF(20, 25))
        p.drawLine(QPointF(16, 21), QPointF(16, 25))

    elif tool_name == "clear":
        p.setPen(QPen(c, 2.2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(7, 9), QPointF(25, 9))
        p.drawLine(QPointF(13, 6), QPointF(19, 6))
        p.drawRoundedRect(9, 9, 14, 17, 2, 2)

    elif tool_name == "close":
        p.setPen(QPen(QColor("#ffffff"), 2.5, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        p.drawLine(QPointF(9, 9), QPointF(23, 23))
        p.drawLine(QPointF(23, 9), QPointF(9, 23))

    p.end()
    return QIcon(pix)


def build_notebook_page(size: QSize, dpr: float, paper_style: str = "lined") -> QPixmap:
    """Sıcak fildişi kağıt dokusu, lif tanecikleri, cilt gölgesi ve kenar çizgili gerçekçi defter sayfası üretir."""
    w = size.width()
    h = size.height()
    phys_size = size * dpr
    page = QPixmap(phys_size)
    page.setDevicePixelRatio(dpr)

    p = QPainter(page)
    p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

    bg_grad = QLinearGradient(0, 0, w, h)
    bg_grad.setColorAt(0.0, QColor("#fcf8ef"))
    bg_grad.setColorAt(0.55, QColor("#f8f2e4"))
    bg_grad.setColorAt(1.0, QColor("#f2ead8"))
    p.fillRect(0, 0, w, h, bg_grad)

    rng = random.Random(42)
    fiber_count = int((w * h) / 420)
    for _ in range(fiber_count):
        fx = rng.uniform(0, w)
        fy = rng.uniform(0, h)
        if rng.random() < 0.72:
            p.setPen(QPen(QColor(175, 160, 132, rng.randint(12, 26)), 1.0))
            p.drawPoint(QPointF(fx, fy))
        else:
            p.setPen(QPen(QColor(255, 255, 255, rng.randint(25, 45)), 1.0))
            p.drawPoint(QPointF(fx, fy))

    header_y = 104
    line_gap = 36
    margin_x = max(110, int(w * 0.085))

    if paper_style == "lined":
        p.setPen(QPen(QColor(126, 152, 184, 125), 1.3))
        p.drawLine(QPointF(0, header_y - 4), QPointF(w, header_y - 4))
        p.setPen(QPen(QColor(126, 152, 184, 85), 1.0))
        p.drawLine(QPointF(0, header_y), QPointF(w, header_y))

        line_pen = QPen(QColor(135, 162, 194, 92), 1.05)
        p.setPen(line_pen)
        y = header_y + line_gap
        while y < h - 24:
            p.drawLine(QPointF(0, y), QPointF(w, y))
            y += line_gap

        p.setPen(QPen(QColor(216, 102, 108, 135), 1.25))
        p.drawLine(QPointF(margin_x, 0), QPointF(margin_x, h))
        p.setPen(QPen(QColor(216, 102, 108, 70), 1.0))
        p.drawLine(QPointF(margin_x + 4, 0), QPointF(margin_x + 4, h))

    elif paper_style == "grid":
        grid_step = 32
        p.setPen(QPen(QColor(135, 162, 194, 78), 1.0))
        x = grid_step
        while x < w:
            p.drawLine(QPointF(x, 0), QPointF(x, h))
            x += grid_step
        y = grid_step
        while y < h:
            p.drawLine(QPointF(0, y), QPointF(w, y))
            y += grid_step

        p.setPen(QPen(QColor(216, 102, 108, 120), 1.2))
        p.drawLine(QPointF(margin_x, 0), QPointF(margin_x, h))

    elif paper_style == "dotted":
        dot_step = 32
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(QColor(135, 152, 178, 125)))
        y = dot_step
        while y < h - 16:
            x = dot_step
            while x < w - 16:
                p.drawEllipse(QPointF(x, y), 1.35, 1.35)
                x += dot_step
            y += dot_step

    spine_grad = QLinearGradient(0, 0, 38, 0)
    spine_grad.setColorAt(0.0, QColor(72, 62, 48, 55))
    spine_grad.setColorAt(0.45, QColor(110, 96, 76, 18))
    spine_grad.setColorAt(1.0, QColor(255, 255, 255, 0))
    p.fillRect(0, 0, 38, h, spine_grad)

    hole_x = 34
    for ratio in (0.18, 0.50, 0.82):
        hy = h * ratio
        p.setPen(QPen(QColor(165, 152, 130, 110), 1.4))
        p.setBrush(QBrush(QColor(225, 217, 202, 210)))
        p.drawEllipse(QPointF(hole_x, hy), 9.5, 9.5)

    right_grad = QLinearGradient(w - 22, 0, w, 0)
    right_grad.setColorAt(0.0, QColor(0, 0, 0, 0))
    right_grad.setColorAt(1.0, QColor(90, 78, 60, 26))
    p.fillRect(w - 22, 0, 22, h, right_grad)

    p.end()
    return page


class RainbowPaletteWidget(QWidget):
    """Fareyi sürükleyerek canlı renk seçimi sağlayan gökkuşağı HSV renk paleti."""
    def __init__(self, initial_color: QColor, on_color_selected, parent=None):
        super().__init__(parent)
        self.on_color_selected = on_color_selected
        self.setFixedSize(228, 178)
        self.setMouseTracking(True)

        h, s, v, _ = initial_color.getHsvF()
        self.hue = max(0.0, h) if h >= 0 else 0.0
        self.sat = s
        self.val = v

        self.sv_rect = QRectF(10, 10, 208, 126)
        self.hue_rect = QRectF(10, 146, 208, 20)
        self.dragging_mode = None

    def _emit_current_color(self):
        c = QColor.fromHsvF(self.hue, self.sat, self.val, 1.0)
        self.on_color_selected(c.name())
        self.update()

    def _update_from_pos(self, pos: QPointF):
        if self.dragging_mode == "sv":
            x = max(self.sv_rect.left(), min(pos.x(), self.sv_rect.right()))
            y = max(self.sv_rect.top(), min(pos.y(), self.sv_rect.bottom()))
            self.sat = (x - self.sv_rect.left()) / self.sv_rect.width()
            self.val = 1.0 - ((y - self.sv_rect.top()) / self.sv_rect.height())
            self._emit_current_color()
        elif self.dragging_mode == "hue":
            x = max(self.hue_rect.left(), min(pos.x(), self.hue_rect.right()))
            self.hue = min(0.999, max(0.0, (x - self.hue_rect.left()) / self.hue_rect.width()))
            self._emit_current_color()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            pos = event.position()
            if self.hue_rect.adjusted(-4, -4, 4, 4).contains(pos):
                self.dragging_mode = "hue"
            else:
                self.dragging_mode = "sv"
            self._update_from_pos(pos)
            event.accept()

    def mouseMoveEvent(self, event):
        if self.dragging_mode and (event.buttons() & Qt.MouseButton.LeftButton):
            self._update_from_pos(event.position())
            event.accept()

    def mouseReleaseEvent(self, event):
        self.dragging_mode = None
        event.accept()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        pure_hue = QColor.fromHsvF(self.hue, 1.0, 1.0, 1.0)
        sat_grad = QLinearGradient(self.sv_rect.left(), 0, self.sv_rect.right(), 0)
        sat_grad.setColorAt(0.0, QColor("#ffffff"))
        sat_grad.setColorAt(1.0, pure_hue)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(sat_grad))
        p.drawRoundedRect(self.sv_rect, 8, 8)

        val_grad = QLinearGradient(0, self.sv_rect.top(), 0, self.sv_rect.bottom())
        val_grad.setColorAt(0.0, QColor(0, 0, 0, 0))
        val_grad.setColorAt(1.0, QColor(0, 0, 0, 255))
        p.setBrush(QBrush(val_grad))
        p.drawRoundedRect(self.sv_rect, 8, 8)

        cx = self.sv_rect.left() + self.sat * self.sv_rect.width()
        cy = self.sv_rect.top() + (1.0 - self.val) * self.sv_rect.height()
        p.setPen(QPen(QColor("#000000"), 2.5))
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.drawEllipse(QPointF(cx, cy), 6.5, 6.5)
        p.setPen(QPen(QColor("#ffffff"), 1.8))
        p.drawEllipse(QPointF(cx, cy), 6.0, 6.0)

        hue_grad = QLinearGradient(self.hue_rect.left(), 0, self.hue_rect.right(), 0)
        for stop in (0.0, 1/6, 2/6, 3/6, 4/6, 5/6, 1.0):
            hue_grad.setColorAt(stop, QColor.fromHsvF(min(0.999, stop), 1.0, 1.0, 1.0))
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(hue_grad))
        p.drawRoundedRect(self.hue_rect, 8, 8)

        hx = self.hue_rect.left() + self.hue * self.hue_rect.width()
        hy = self.hue_rect.center().y()
        p.setPen(QPen(QColor("#13131a"), 2.0))
        p.setBrush(QBrush(QColor("#ffffff")))
        p.drawEllipse(QPointF(hx, hy), 7.5, 7.5)


class RainbowTriggerButton(QPushButton):
    """Üzerinde gökkuşağı halkası ve ortasında aktif rengi gösteren palet butonu."""
    def __init__(self, initial_hex: str = "#ff4757", parent=None):
        super().__init__(parent)
        self.active_color = QColor(initial_hex)
        self.setFixedSize(30, 30)
        self.setToolTip("Gökkuşağı Renk Paletini Aç")

    def set_active_color(self, hex_code: str):
        self.active_color = QColor(hex_code)
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        if self.underMouse():
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QBrush(QColor(255, 255, 255, 22)))
            p.drawRoundedRect(self.rect(), 9, 9)

        ring_grad = QLinearGradient(4, 4, 26, 26)
        ring_grad.setColorAt(0.0, QColor("#ff4757"))
        ring_grad.setColorAt(0.25, QColor("#ffdd59"))
        ring_grad.setColorAt(0.5, QColor("#2ed573"))
        ring_grad.setColorAt(0.75, QColor("#1e90ff"))
        ring_grad.setColorAt(1.0, QColor("#a55eea"))

        p.setPen(QPen(QBrush(ring_grad), 2.6))
        p.setBrush(QBrush(self.active_color))
        p.drawEllipse(QPointF(15.0, 15.0), 9.5, 9.5)


class BrushPreviewDot(QWidget):
    """Seçilen kalınlığı, rengi ve kalem türünü canlı gösteren cam kapsül önizleme."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(34, 34)
        self.dot_size = 8.0
        self.dot_color = QColor("#ff4757")
        self.pen_style = "fountain"

    def update_preview(self, size: float, color: QColor, pen_style: str):
        self.dot_size = size
        self.dot_color = QColor(color)
        self.pen_style = pen_style
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(QPen(QColor(255, 255, 255, 28), 1.2))
        painter.setBrush(QBrush(QColor("#1e1e26")))
        painter.drawEllipse(3, 3, 28, 28)

        painter.setPen(Qt.PenStyle.NoPen)
        c = QColor(self.dot_color)
        if self.pen_style == "highlighter":
            c.setAlpha(130)
        painter.setBrush(QBrush(c))

        r = min(12.0, max(1.5, self.dot_size / 2.0))
        painter.drawEllipse(QPointF(17.0, 17.0), r, r)

        if self.pen_style == "laser":
            painter.setBrush(QBrush(QColor("#ffffff")))
            painter.drawEllipse(QPointF(17.0, 17.0), max(1.0, r * 0.42), max(1.0, r * 0.42))


class DragHandle(QWidget):
    """Araç çubuğunun solundaki 6 noktalı zarif sürükleme tutamacı."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(14, 32)
        self.setCursor(Qt.CursorShape.OpenHandCursor)

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(QColor("#525266")))
        for row in range(3):
            for col in range(2):
                p.drawEllipse(QPointF(4 + col * 6, 9 + row * 7), 1.4, 1.4)


def make_divider() -> QFrame:
    line = QFrame()
    line.setFrameShape(QFrame.Shape.VLine)
    line.setFixedSize(1, 24)
    line.setStyleSheet("background-color: rgba(255, 255, 255, 0.12);")
    return line


class FloatingToolbar(QFrame):
    """Sabit geometrili, titreme yapmayan cam efektli stüdyo araç çubuğu."""
    def __init__(self, parent_canvas):
        super().__init__(parent_canvas)
        self.canvas = parent_canvas
        self.drag_pos = None
        self.user_moved = False
        self.init_ui()

    def init_ui(self):
        self.setCursor(Qt.CursorShape.ArrowCursor)
        self.setStyleSheet("""
            FloatingToolbar {
                background-color: rgba(19, 19, 26, 246);
                border: 1.5px solid rgba(255, 255, 255, 0.18);
                border-radius: 18px;
            }
            QPushButton {
                background-color: transparent;
                color: #e4e4ec;
                border: 1px solid transparent;
                border-radius: 10px;
                padding: 5px 7px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 12px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.08);
                border: 1px solid rgba(255, 255, 255, 0.08);
            }
            QPushButton:checked {
                background-color: rgba(88, 101, 242, 0.28);
                border: 1px solid #6c78ff;
                color: #ffffff;
            }
            QPushButton:disabled {
                color: rgba(255, 255, 255, 0.25);
            }
            QLabel {
                color: #a8a8ba;
                font-family: 'Segoe UI', sans-serif;
                font-size: 11.5px;
                font-weight: 600;
            }
            QSlider::groove:horizontal {
                height: 5px;
                background: rgba(255, 255, 255, 0.12);
                border-radius: 2.5px;
            }
            QSlider::sub-page:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5865f2, stop:1 #8a94ff);
                border-radius: 2.5px;
            }
            QSlider::handle:horizontal {
                background: #ffffff;
                border: 2px solid #5865f2;
                width: 13px;
                height: 13px;
                margin: -5px 0;
                border-radius: 7px;
            }
            QSlider::handle:horizontal:hover {
                background: #eef0ff;
            }
        """)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 7, 10, 7)
        layout.setSpacing(3)

        layout.addWidget(DragHandle(self))

        tools_config = [
            ("fountain", "Dolma", "Dolma Kalem (Baskı ve hıza duyarlı)"),
            ("ballpoint", "Tükenmez", "Tükenmez Kalem (Sabit net kalınlık)"),
            ("brush", "Fırça", "Fırça Kalem (Geniş baskı aralığı)"),
            ("highlighter", "Fosforlu", "Fosforlu Kalem"),
            ("laser", "Lazer", "Lazer İşaretçi"),
            ("arrow", "Ok", "Başı Daireli Ok"),
            ("eraser", "Silgi", "Silgi"),
        ]

        self.tool_buttons = {}
        for tool_id, label, tip in tools_config:
            btn = QPushButton(f" {label}")
            btn.setIcon(create_tool_icon(tool_id))
            btn.setIconSize(QSize(17, 17))
            btn.setFixedHeight(32)
            btn.setCheckable(True)
            btn.setToolTip(tip)
            btn.clicked.connect(lambda checked, t=tool_id: self.select_tool(t))
            layout.addWidget(btn)
            self.tool_buttons[tool_id] = btn

        self.tool_buttons["fountain"].setChecked(True)
        layout.addWidget(make_divider())

        self.btn_rainbow = RainbowTriggerButton("#ff4757", self)
        self.btn_rainbow.clicked.connect(self.open_rainbow_palette)
        layout.addWidget(self.btn_rainbow)

        quick_colors = ["#ff4757", "#ffdd59", "#1e90ff", "#1e272e"]
        self.color_buttons = []
        for hex_code in quick_colors:
            btn_c = QPushButton()
            btn_c.setFixedSize(21, 21)
            btn_c.setProperty("hex_color", hex_code)
            btn_c.clicked.connect(lambda checked, c=hex_code: self.select_color(c))
            layout.addWidget(btn_c)
            self.color_buttons.append(btn_c)
        self.update_color_borders("#ff4757")

        layout.addWidget(make_divider())

        self.preview_dot = BrushPreviewDot(self)
        layout.addWidget(self.preview_dot)

        self.width_slider = QSlider(Qt.Orientation.Horizontal)
        self.width_slider.setRange(2, 40)
        self.width_slider.setValue(8)
        self.width_slider.setFixedWidth(72)
        self.width_slider.valueChanged.connect(self.on_slider_changed)
        layout.addWidget(self.width_slider)

        self.lbl_width = QLabel("8px")
        self.lbl_width.setFixedWidth(28)
        layout.addWidget(self.lbl_width)

        self.lbl_pressure = QLabel("Baskı: —")
        self.lbl_pressure.setFixedWidth(64)
        self.lbl_pressure.setStyleSheet("color: #7bed9f; font-size: 11px;")
        self.lbl_pressure.setToolTip("Grafik tablet kalem baskısı")
        layout.addWidget(self.lbl_pressure)

        layout.addWidget(make_divider())

        btn_undo = QPushButton()
        btn_undo.setIcon(create_tool_icon("undo"))
        btn_undo.setIconSize(QSize(17, 17))
        btn_undo.setFixedSize(32, 32)
        btn_undo.setToolTip("Geri Al (Ctrl+Z)")
        btn_undo.clicked.connect(self.canvas.undo)
        layout.addWidget(btn_undo)

        self.btn_notebook = QPushButton(" Defter")
        self.btn_notebook.setIcon(create_tool_icon("notebook"))
        self.btn_notebook.setIconSize(QSize(17, 17))
        self.btn_notebook.setFixedSize(96, 32)
        self.btn_notebook.setCheckable(True)
        self.btn_notebook.setToolTip("Not Defteri Aç / Kağıt Türü Seç (Çizgili, Kareli, Noktalı)")
        self.btn_notebook.clicked.connect(self.on_notebook_button_clicked)
        layout.addWidget(self.btn_notebook)

        self.page_controls = QWidget(self)
        page_layout = QHBoxLayout(self.page_controls)
        page_layout.setContentsMargins(2, 0, 2, 0)
        page_layout.setSpacing(2)

        self.btn_prev_page = QPushButton()
        self.btn_prev_page.setIcon(create_tool_icon("prev_page"))
        self.btn_prev_page.setIconSize(QSize(15, 15))
        self.btn_prev_page.setFixedSize(26, 30)
        self.btn_prev_page.setToolTip("Önceki Defter Sayfası")
        self.btn_prev_page.clicked.connect(self.canvas.prev_notebook_page)
        page_layout.addWidget(self.btn_prev_page)

        self.lbl_page_num = QLabel("1/1")
        self.lbl_page_num.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_page_num.setFixedWidth(36)
        self.lbl_page_num.setStyleSheet("color: #ffffff; font-size: 11.5px; font-weight: 700;")
        page_layout.addWidget(self.lbl_page_num)

        self.btn_next_page = QPushButton()
        self.btn_next_page.setIcon(create_tool_icon("next_page"))
        self.btn_next_page.setIconSize(QSize(15, 15))
        self.btn_next_page.setFixedSize(26, 30)
        self.btn_next_page.setToolTip("Sonraki Defter Sayfası")
        self.btn_next_page.clicked.connect(self.canvas.next_notebook_page)
        page_layout.addWidget(self.btn_next_page)

        self.btn_add_page = QPushButton()
        self.btn_add_page.setIcon(create_tool_icon("add_page", "#7bed9f"))
        self.btn_add_page.setIconSize(QSize(15, 15))
        self.btn_add_page.setFixedSize(28, 30)
        self.btn_add_page.setToolTip("Yeni Defter Sayfası Ekle")
        self.btn_add_page.clicked.connect(self.canvas.add_notebook_page)
        page_layout.addWidget(self.btn_add_page)

        self.page_controls.hide()
        layout.addWidget(self.page_controls)

        self.btn_save = QPushButton(" Kaydet")
        self.btn_save.setIcon(create_tool_icon("save"))
        self.btn_save.setIconSize(QSize(17, 17))
        self.btn_save.setFixedSize(82, 32)
        self.btn_save.setToolTip("Sayfayı veya tüm defteri PDF / PNG olarak kaydet")
        self.btn_save.clicked.connect(self.show_save_menu)
        layout.addWidget(self.btn_save)

        btn_desktop = QPushButton(" Masaüstü")
        btn_desktop.setIcon(create_tool_icon("desktop"))
        btn_desktop.setIconSize(QSize(17, 17))
        btn_desktop.setFixedSize(96, 32)
        btn_desktop.setToolTip("Çizimi durdur ve arkadaki pencerelere tıkla")
        btn_desktop.clicked.connect(self.canvas.enable_desktop_mode)
        layout.addWidget(btn_desktop)

        btn_clear = QPushButton()
        btn_clear.setIcon(create_tool_icon("clear"))
        btn_clear.setIconSize(QSize(17, 17))
        btn_clear.setFixedSize(32, 32)
        btn_clear.setToolTip("Aktif Sayfayı Temizle")
        btn_clear.clicked.connect(self.canvas.clear_canvas)
        layout.addWidget(btn_clear)

        btn_close = QPushButton()
        btn_close.setIcon(create_tool_icon("close"))
        btn_close.setIconSize(QSize(15, 15))
        btn_close.setFixedSize(34, 32)
        btn_close.setToolTip("Çıkış (ESC)")
        btn_close.setStyleSheet("""
            QPushButton {
                background-color: rgba(231, 76, 60, 0.85);
                border: 1px solid rgba(255, 255, 255, 0.15);
                border-radius: 10px;
                padding: 0px;
            }
            QPushButton:hover {
                background-color: #e74c3c;
                border: 1px solid rgba(255, 255, 255, 0.45);
            }
        """)
        btn_close.clicked.connect(QApplication.quit)
        layout.addWidget(btn_close)

        self.setFixedSize(self.sizeHint())
        self.recenter_toolbar()

    def recenter_toolbar(self):
        if not self.user_moved:
            screen_w = self.canvas.width()
            self.move(max(10, (screen_w - self.width()) // 2), 22)

    def _create_styled_menu(self) -> QMenu:
        menu = QMenu(self)
        menu.setStyleSheet("""
            QMenu {
                background-color: rgba(24, 24, 34, 248);
                color: #f0f0f5;
                border: 1px solid rgba(255, 255, 255, 0.18);
                border-radius: 12px;
                padding: 6px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 12.5px;
            }
            QMenu::item {
                padding: 8px 14px;
                border-radius: 8px;
            }
            QMenu::item:selected {
                background-color: rgba(88, 101, 242, 0.45);
            }
            QMenu::separator {
                height: 1px;
                background: rgba(255, 255, 255, 0.12);
                margin: 4px 8px;
            }
        """)
        return menu

    def open_rainbow_palette(self):
        menu = self._create_styled_menu()
        menu.setStyleSheet("""
            QMenu {
                background-color: rgba(24, 24, 34, 250);
                border: 1px solid rgba(255, 255, 255, 0.18);
                border-radius: 14px;
                padding: 2px;
            }
        """)
        wa = QWidgetAction(menu)
        palette = RainbowPaletteWidget(self.canvas.color, self.select_color, menu)
        wa.setDefaultWidget(palette)
        menu.addAction(wa)
        menu.exec(self.btn_rainbow.mapToGlobal(QPoint(0, self.btn_rainbow.height() + 6)))

    def on_notebook_button_clicked(self):
        if not self.canvas.notebook_mode:
            self.canvas.set_notebook_mode(True, "lined")
            return

        self.btn_notebook.setChecked(True)
        menu = self._create_styled_menu()
        cur_style = self.canvas.notebook_pages[self.canvas.current_page_idx]["style"]

        act_lined = menu.addAction(f"{'✓ ' if cur_style == 'lined' else '   '}Çizgili Sayfa")
        act_grid = menu.addAction(f"{'✓ ' if cur_style == 'grid' else '   '}Kareli Sayfa")
        act_dotted = menu.addAction(f"{'✓ ' if cur_style == 'dotted' else '   '}Noktalı Sayfa")
        menu.addSeparator()
        act_close_nb = menu.addAction("Defteri Kapat (Şeffaf Ekrana Dön)")

        action = menu.exec(self.btn_notebook.mapToGlobal(QPoint(0, self.btn_notebook.height() + 6)))
        if action == act_lined:
            self.canvas.set_notebook_mode(True, "lined")
        elif action == act_grid:
            self.canvas.set_notebook_mode(True, "grid")
        elif action == act_dotted:
            self.canvas.set_notebook_mode(True, "dotted")
        elif action == act_close_nb:
            self.canvas.set_notebook_mode(False)

    def show_save_menu(self):
        menu = self._create_styled_menu()

        act_png = menu.addAction("Bu Sayfayı Resim Olarak Kaydet (PNG)")
        act_pdf = menu.addAction("Bu Sayfayı PDF Olarak Kaydet")
        act_all_pdf = None
        if self.canvas.notebook_mode and len(self.canvas.notebook_pages) > 1:
            act_all_pdf = menu.addAction(f"Tüm Defteri Tek PDF Yap ({len(self.canvas.notebook_pages)} Sayfa)")

        action = menu.exec(self.btn_save.mapToGlobal(QPoint(0, self.btn_save.height() + 6)))
        if action == act_png:
            self.canvas.export_current_page_png()
        elif action == act_pdf:
            self.canvas.export_current_page_pdf()
        elif act_all_pdf and action == act_all_pdf:
            self.canvas.export_all_notebook_pdf()

    def update_notebook_ui(self, active: bool, paper_style: str, page_idx: int, total_pages: int):
        self.btn_notebook.setChecked(active)
        if not active:
            self.btn_notebook.setText(" Defter")
            self.page_controls.hide()
        else:
            style_names = {
                "lined": "Çizgili ▾",
                "grid": "Kareli ▾",
                "dotted": "Noktalı ▾",
            }
            self.btn_notebook.setText(f" {style_names.get(paper_style, 'Defter ▾')}")
            self.lbl_page_num.setText(f"{page_idx + 1}/{total_pages}")
            self.btn_prev_page.setEnabled(page_idx > 0)
            self.btn_next_page.setEnabled(page_idx < total_pages - 1)
            self.page_controls.show()
        self.setFixedSize(self.sizeHint())
        self.recenter_toolbar()

    def update_pressure_label(self, pressure: float):
        pct = int(round(pressure * 100))
        self.lbl_pressure.setText(f"Baskı: %{pct}")

    def on_slider_changed(self, value: int):
        self.lbl_width.setText(f"{value}px")
        self.canvas.set_width(float(value))
        self.preview_dot.update_preview(float(value), self.canvas.color, self.canvas.tool)

    def select_tool(self, tool_name: str):
        for t_id, btn in self.tool_buttons.items():
            btn.setChecked(t_id == tool_name)
        self.canvas.set_tool(tool_name)
        self.preview_dot.update_preview(self.canvas.base_width, self.canvas.color, tool_name)

    def select_color(self, hex_code: str):
        self.canvas.set_color(hex_code)
        self.btn_rainbow.set_active_color(hex_code)
        self.update_color_borders(hex_code)
        self.preview_dot.update_preview(self.canvas.base_width, self.canvas.color, self.canvas.tool)

    def update_color_borders(self, active_hex: str):
        for btn in self.color_buttons:
            c = btn.property("hex_color")
            if c.lower() == active_hex.lower():
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: {c};
                        border-radius: 10.5px;
                        border: 2.5px solid #ffffff;
                    }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: {c};
                        border-radius: 10.5px;
                        border: 1.5px solid rgba(255, 255, 255, 0.35);
                    }}
                    QPushButton:hover {{
                        border: 2px solid #ffffff;
                    }}
                """)

    def enterEvent(self, event):
        self.canvas.cursor_over_toolbar = True
        self.canvas.update()

    def leaveEvent(self, event):
        self.canvas.cursor_over_toolbar = False
        self.canvas.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_pos = event.position().toPoint()
            event.accept()

    def mouseMoveEvent(self, event):
        if self.drag_pos and event.buttons() == Qt.MouseButton.LeftButton:
            self.user_moved = True
            new_pos = self.mapToParent(event.position().toPoint() - self.drag_pos)
            self.move(new_pos)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.drag_pos = None
        event.accept()


class ReturnToDrawButton(QWidget):
    def __init__(self, canvas_window):
        super().__init__()
        self.canvas = canvas_window
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        btn = QPushButton(" Çizime Dön")
        btn.setIcon(create_tool_icon("fountain", "#ffffff"))
        btn.setIconSize(QSize(18, 18))
        btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(88, 101, 242, 240);
                color: white;
                border: 1.5px solid rgba(255, 255, 255, 0.45);
                border-radius: 14px;
                padding: 9px 16px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #6c78ff;
            }
        """)
        btn.clicked.connect(self.canvas.disable_desktop_mode)
        layout.addWidget(btn)
        self.adjustSize()

        screen = QApplication.primaryScreen().availableGeometry()
        self.move(screen.width() - self.width() - 25, 25)


class ScreenCanvas(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_TabletTracking, True)
        self.setMouseTracking(True)
        self.setCursor(Qt.CursorShape.BlankCursor)

        screen = QApplication.primaryScreen()
        screen_geo = screen.geometry()
        self.setGeometry(screen_geo)

        self.dpr = screen.devicePixelRatio()
        self.screen_size = screen_geo.size()
        self.phys_size = self.screen_size * self.dpr

        self.desktop_pixmap = self._create_blank_layer()
        self.desktop_history = [self.desktop_pixmap.copy()]

        self.paper_cache = {}
        self.notebook_pages = [self._create_notebook_page_entry("lined")]
        self.current_page_idx = 0
        self.notebook_mode = False

        self.tool = "fountain"
        self.color = QColor("#ff4757")
        self.base_width = 8.0
        self.drawing = False
        self.using_tablet = False
        self.cursor_over_toolbar = False

        self.mouse_pos = QPointF(-100, -100)
        self.start_point = QPointF()
        self.p0 = QPointF()
        self.p1 = QPointF()
        self.current_point = QPointF()
        self.last_width = self.base_width
        self.last_time = time.perf_counter()

        self.laser_segments = []
        self.laser_timer = QTimer(self)
        self.laser_timer.timeout.connect(self.update_laser_trail)
        self.laser_timer.start(16)

        self.toolbar = FloatingToolbar(self)
        self.toolbar.raise_()
        self.return_btn = ReturnToDrawButton(self)

        QShortcut(QKeySequence("Ctrl+Z"), self, self.undo)
        QShortcut(QKeySequence("Escape"), self, QApplication.quit)

    def _create_blank_layer(self) -> QPixmap:
        pix = QPixmap(self.phys_size)
        pix.setDevicePixelRatio(self.dpr)
        pix.fill(Qt.GlobalColor.transparent)
        return pix

    def _create_notebook_page_entry(self, style: str = "lined") -> dict:
        pix = self._create_blank_layer()
        return {
            "pixmap": pix,
            "history": [pix.copy()],
            "style": style,
        }

    @property
    def active_pixmap(self) -> QPixmap:
        if self.notebook_mode:
            return self.notebook_pages[self.current_page_idx]["pixmap"]
        return self.desktop_pixmap

    @active_pixmap.setter
    def active_pixmap(self, value: QPixmap):
        if self.notebook_mode:
            self.notebook_pages[self.current_page_idx]["pixmap"] = value
        else:
            self.desktop_pixmap = value

    @property
    def active_history(self) -> list:
        if self.notebook_mode:
            return self.notebook_pages[self.current_page_idx]["history"]
        return self.desktop_history

    def get_paper_pixmap(self, style: str) -> QPixmap:
        if style not in self.paper_cache:
            self.paper_cache[style] = build_notebook_page(self.screen_size, self.dpr, style)
        return self.paper_cache[style]

    def _sync_notebook_toolbar(self):
        cur_style = self.notebook_pages[self.current_page_idx]["style"]
        self.toolbar.update_notebook_ui(
            self.notebook_mode,
            cur_style,
            self.current_page_idx,
            len(self.notebook_pages),
        )

    def set_notebook_mode(self, enabled: bool, style: str = None):
        if enabled:
            was_closed = not self.notebook_mode
            self.notebook_mode = True
            if style is not None:
                self.notebook_pages[self.current_page_idx]["style"] = style
            if was_closed and self.color.name().lower() == "#ffffff":
                self.toolbar.select_color("#1e272e")
        else:
            self.notebook_mode = False
            if self.color.name().lower() == "#1e272e":
                self.toolbar.select_color("#ff4757")

        self._sync_notebook_toolbar()
        self.update()

    def add_notebook_page(self):
        cur_style = self.notebook_pages[self.current_page_idx]["style"]
        self.notebook_pages.append(self._create_notebook_page_entry(cur_style))
        self.current_page_idx = len(self.notebook_pages) - 1
        self._sync_notebook_toolbar()
        self.update()

    def prev_notebook_page(self):
        if self.current_page_idx > 0:
            self.current_page_idx -= 1
            self._sync_notebook_toolbar()
            self.update()

    def next_notebook_page(self):
        if self.current_page_idx < len(self.notebook_pages) - 1:
            self.current_page_idx += 1
            self._sync_notebook_toolbar()
            self.update()

    def compose_page_image(self, page_idx: int = None) -> QPixmap:
        """Sayfanın kağıt dokusu ile üzerindeki el yazılarını tek bir temiz görüntüde birleştirir."""
        result = QPixmap(self.phys_size)
        result.setDevicePixelRatio(self.dpr)
        result.fill(Qt.GlobalColor.transparent)

        p = QPainter(result)
        p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

        if self.notebook_mode:
            idx = self.current_page_idx if page_idx is None else page_idx
            page = self.notebook_pages[idx]
            p.drawPixmap(0, 0, self.get_paper_pixmap(page["style"]))
            p.drawPixmap(0, 0, page["pixmap"])
        else:
            p.drawPixmap(0, 0, self.desktop_pixmap)

        p.end()
        return result

    def export_current_page_png(self):
        default_name = (
            f"EkranKalemi_Sayfa_{self.current_page_idx + 1}.png"
            if self.notebook_mode else "EkranKalemi_Cizim.png"
        )
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Sayfayı Resim Olarak Kaydet", default_name, "PNG Resmi (*.png)"
        )
        if file_path:
            img = self.compose_page_image()
            img.save(file_path, "PNG")

    def export_current_page_pdf(self):
        default_name = (
            f"EkranKalemi_Sayfa_{self.current_page_idx + 1}.pdf"
            if self.notebook_mode else "EkranKalemi_Cizim.pdf"
        )
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Sayfayı PDF Olarak Kaydet", default_name, "PDF Belgesi (*.pdf)"
        )
        if not file_path:
            return

        indices = [self.current_page_idx] if self.notebook_mode else [None]
        self._write_pages_to_pdf(file_path, indices)

    def export_all_notebook_pdf(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Tüm Defteri PDF Olarak Kaydet", "EkranKalemi_Defter.pdf", "PDF Belgesi (*.pdf)"
        )
        if not file_path:
            return

        indices = list(range(len(self.notebook_pages)))
        self._write_pages_to_pdf(file_path, indices)

    def _write_pages_to_pdf(self, file_path: str, page_indices: list):
        writer = QPdfWriter(file_path)
        writer.setResolution(150)

        w_mm = self.screen_size.width() * 25.4 / 96.0
        h_mm = self.screen_size.height() * 25.4 / 96.0
        page_size = QPageSize(QSize(int(w_mm), int(h_mm)), QPageSize.Unit.Millimeter)
        layout = QPageLayout(page_size, QPageLayout.Orientation.Portrait, QMarginsF(0, 0, 0, 0))
        writer.setPageLayout(layout)

        painter = QPainter(writer)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

        for i, idx in enumerate(page_indices):
            if i > 0:
                writer.newPage()
            composed = self.compose_page_image(idx)
            target_rect = QRectF(0, 0, writer.width(), writer.height())
            painter.drawPixmap(target_rect.toRect(), composed)

        painter.end()

    def update_laser_trail(self):
        if not self.laser_segments:
            return
        now = time.perf_counter()
        self.laser_segments = [s for s in self.laser_segments if (now - s[4]) < 1.2]
        self.update()

    def set_tool(self, tool):
        self.tool = tool
        self.update()

    def set_color(self, hex_code):
        self.color = QColor(hex_code)
        self.update()

    def set_width(self, width):
        self.base_width = float(width)
        self.last_width = float(width)
        self.update()

    def enable_desktop_mode(self):
        if self.notebook_mode:
            self.notebook_mode = False
            self._sync_notebook_toolbar()
        self.toolbar.hide()
        self.setWindowFlag(Qt.WindowType.WindowTransparentForInput, True)
        self.show()
        self.return_btn.show()
        self.return_btn.raise_()

    def disable_desktop_mode(self):
        self.return_btn.hide()
        self.setWindowFlag(Qt.WindowType.WindowTransparentForInput, False)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setCursor(Qt.CursorShape.BlankCursor)
        self.show()
        self.activateWindow()
        self.toolbar.show()
        self.toolbar.raise_()

    def save_state(self):
        hist = self.active_history
        if len(hist) > 25:
            hist.pop(0)
        hist.append(self.active_pixmap.copy())

    def undo(self):
        hist = self.active_history
        if len(hist) > 1:
            hist.pop()
            self.active_pixmap = hist[-1].copy()
            self.update()

    def clear_canvas(self):
        self.save_state()
        self.active_pixmap.fill(Qt.GlobalColor.transparent)
        self.laser_segments.clear()
        self.update()

    def draw_tapered_segment(self, painter: QPainter, a: QPointF, b: QPointF, w1: float, w2: float):
        r1 = max(0.5, w1 / 2.0)
        r2 = max(0.5, w2 / 2.0)

        dx = b.x() - a.x()
        dy = b.y() - a.y()
        dist = math.hypot(dx, dy)

        painter.drawEllipse(a, r1, r1)
        painter.drawEllipse(b, r2, r2)

        if dist > 0.15:
            nx = -dy / dist
            ny = dx / dist
            poly = QPolygonF([
                QPointF(a.x() + nx * r1, a.y() + ny * r1),
                QPointF(b.x() + nx * r2, b.y() + ny * r2),
                QPointF(b.x() - nx * r2, b.y() - ny * r2),
                QPointF(a.x() - nx * r1, a.y() - ny * r1),
            ])
            painter.drawPolygon(poly)

    def draw_smooth_curve(self, p0: QPointF, p1: QPointF, p2: QPointF, w_start: float, w_end: float):
        if self.tool == "laser":
            self.laser_segments.append((p1, p2, QColor(self.color), self.base_width, time.perf_counter()))
            return

        mid1 = QPointF((p0.x() + p1.x()) * 0.5, (p0.y() + p1.y()) * 0.5)
        mid2 = QPointF((p1.x() + p2.x()) * 0.5, (p1.y() + p2.y()) * 0.5)

        painter = QPainter(self.active_pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
        painter.setPen(Qt.PenStyle.NoPen)

        if self.tool == "eraser":
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
            brush_color = QColor(0, 0, 0, 255)
            w_start *= 2.8
            w_end *= 2.8
        elif self.tool == "highlighter":
            brush_color = QColor(self.color)
            brush_color.setAlpha(45)
            w_start = self.base_width * 2.6
            w_end = self.base_width * 2.6
        elif self.tool == "brush":
            brush_color = QColor(self.color)
            brush_color.setAlpha(235)
        else:
            brush_color = QColor(self.color)

        painter.setBrush(QBrush(brush_color))

        steps = 12
        prev_pt = mid1
        prev_w = w_start

        for i in range(1, steps + 1):
            t = i / steps
            inv_t = 1.0 - t
            bx = (inv_t * inv_t) * mid1.x() + 2.0 * inv_t * t * p1.x() + (t * t) * mid2.x()
            by = (inv_t * inv_t) * mid1.y() + 2.0 * inv_t * t * p1.y() + (t * t) * mid2.y()
            cur_pt = QPointF(bx, by)
            cur_w = w_start + (w_end - w_start) * t

            self.draw_tapered_segment(painter, prev_pt, cur_pt, prev_w, cur_w)
            prev_pt = cur_pt
            prev_w = cur_w

        painter.end()

    def calculate_dynamic_width(self, p1: QPointF, p2: QPointF, dt: float, pressure: float = None) -> float:
        if self.tool == "ballpoint":
            return self.base_width

        if self.tool == "brush":
            if pressure is not None:
                factor = 0.12 + (pressure ** 1.35) * 2.18
                target_w = self.base_width * factor
                return self.last_width * 0.4 + target_w * 0.6
            else:
                dist = math.hypot(p2.x() - p1.x(), p2.y() - p1.y())
                speed = dist / max(dt, 0.004)
                normalized = min(speed / 1200.0, 1.0)
                factor = 1.85 - (normalized ** 0.7) * 1.55
                target_w = self.base_width * factor
                return self.last_width * 0.6 + target_w * 0.4

        if pressure is not None:
            factor = 0.18 + (pressure ** 1.15) * 1.65
            target_w = self.base_width * factor
            return self.last_width * 0.45 + target_w * 0.55
        else:
            dist = math.hypot(p2.x() - p1.x(), p2.y() - p1.y())
            speed = dist / max(dt, 0.004)
            normalized = min(speed / 1450.0, 1.0)
            factor = 1.3 - (normalized ** 0.75) * 0.92
            target_w = self.base_width * factor
            return self.last_width * 0.65 + target_w * 0.35

    def begin_stroke(self, pos: QPointF, initial_w: float):
        self.drawing = True
        self.start_point = pos
        self.p0 = pos
        self.p1 = pos
        self.current_point = pos
        self.last_width = initial_w

        if self.tool in ("arrow", "laser"):
            if self.tool == "laser":
                self.laser_segments.append((pos, pos, QColor(self.color), self.base_width, time.perf_counter()))
            return

        painter = QPainter(self.active_pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(Qt.PenStyle.NoPen)
        if self.tool == "eraser":
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
            painter.setBrush(QBrush(QColor(0, 0, 0, 255)))
            w = initial_w * 2.8
        elif self.tool == "highlighter":
            c = QColor(self.color)
            c.setAlpha(45)
            painter.setBrush(QBrush(c))
            w = self.base_width * 2.6
        else:
            painter.setBrush(QBrush(self.color))
            w = initial_w
        self.draw_tapered_segment(painter, pos, pos, w, w)
        painter.end()

    def handle_tablet_event(self, event: QTabletEvent):
        """Uygulama genelinden yakalanan grafik tablet olaylarını işler."""
        pos = self.mapFromGlobal(event.globalPosition().toPoint())
        pos_f = QPointF(pos)
        pressure = event.pressure()

        if self.toolbar.isVisible() and self.toolbar.geometry().contains(pos):
            return False

        self.mouse_pos = pos_f
        self.toolbar.update_pressure_label(pressure)

        if event.type() == QEvent.Type.TabletPress:
            self.using_tablet = True
            w = self.calculate_dynamic_width(pos_f, pos_f, 0.01, pressure)
            self.begin_stroke(pos_f, w)
            self.update()
            return True

        elif event.type() == QEvent.Type.TabletMove:
            if self.drawing:
                self.current_point = pos_f
                if self.tool != "arrow":
                    w = self.calculate_dynamic_width(self.p1, pos_f, 0.01, pressure)
                    self.draw_smooth_curve(self.p0, self.p1, pos_f, self.last_width, w)
                    self.p0 = self.p1
                    self.p1 = pos_f
                    self.last_width = w
            self.update()
            return True

        elif event.type() == QEvent.Type.TabletRelease:
            if self.drawing:
                if self.tool == "arrow":
                    if math.hypot(pos_f.x() - self.start_point.x(), pos_f.y() - self.start_point.y()) >= 3:
                        painter = QPainter(self.active_pixmap)
                        self.draw_custom_arrow(painter, self.start_point, pos_f)
                        painter.end()
                        self.save_state()
                elif self.tool != "laser":
                    self.save_state()
                self.drawing = False
            self.using_tablet = False
            self.update()
            return True

        return False

    def mousePressEvent(self, event):
        if self.using_tablet:
            return
        if event.button() == Qt.MouseButton.LeftButton:
            pos = event.position()
            self.mouse_pos = pos
            self.last_time = time.perf_counter()
            init_w = self.base_width if self.tool == "ballpoint" else self.base_width * 0.85
            self.begin_stroke(pos, init_w)
            self.update()

    def mouseMoveEvent(self, event):
        pos = event.position()
        self.mouse_pos = pos

        if self.using_tablet:
            self.update()
            return

        if self.drawing:
            now = time.perf_counter()
            dt = now - self.last_time
            self.current_point = pos

            if self.tool != "arrow":
                w = self.calculate_dynamic_width(self.p1, pos, dt, pressure=None)
                self.draw_smooth_curve(self.p0, self.p1, pos, self.last_width, w)
                self.p0 = self.p1
                self.p1 = pos
                self.last_width = w
                self.last_time = now

        self.update()

    def mouseReleaseEvent(self, event):
        if self.using_tablet:
            return
        if event.button() == Qt.MouseButton.LeftButton and self.drawing:
            if self.tool == "arrow":
                if math.hypot(self.current_point.x() - self.start_point.x(), self.current_point.y() - self.start_point.y()) >= 3:
                    painter = QPainter(self.active_pixmap)
                    self.draw_custom_arrow(painter, self.start_point, self.current_point)
                    painter.end()
                    self.save_state()
            elif self.tool != "laser":
                if self.tool in ("fountain", "brush"):
                    end_w = max(1.0, self.last_width * 0.45)
                else:
                    end_w = self.last_width
                self.draw_smooth_curve(self.p0, self.p1, self.current_point, self.last_width, end_w)
                self.save_state()

            self.drawing = False
            self.update()

    def draw_custom_arrow(self, painter, start: QPointF, end: QPointF):
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        pen = QPen(self.color, max(2.0, self.base_width * 0.75))
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)

        dx = end.x() - start.x()
        dy = end.y() - start.y()
        length = math.hypot(dx, dy)
        if length < 3:
            return

        angle = math.atan2(dy, dx)
        arrow_size = max(14.0, self.base_width * 3.0)
        arrow_angle = math.radians(26)

        line_end_x = end.x() - (arrow_size * 0.65) * math.cos(angle)
        line_end_y = end.y() - (arrow_size * 0.65) * math.sin(angle)
        painter.drawLine(start, QPointF(line_end_x, line_end_y))

        painter.setBrush(QBrush(self.color))

        dot_radius = max(4.5, self.base_width * 1.1)
        painter.drawEllipse(start, dot_radius, dot_radius)

        p1 = end
        p2 = QPointF(
            end.x() - arrow_size * math.cos(angle - arrow_angle),
            end.y() - arrow_size * math.sin(angle - arrow_angle)
        )
        p3 = QPointF(
            end.x() - arrow_size * math.cos(angle + arrow_angle),
            end.y() - arrow_size * math.sin(angle + arrow_angle)
        )
        painter.drawPolygon(QPolygonF([p1, p2, p3]))

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)

        if self.notebook_mode:
            cur_style = self.notebook_pages[self.current_page_idx]["style"]
            painter.drawPixmap(0, 0, self.get_paper_pixmap(cur_style))
        else:
            painter.fillRect(self.rect(), QColor(0, 0, 0, 2))

        painter.drawPixmap(0, 0, self.active_pixmap)

        if self.laser_segments:
            now = time.perf_counter()
            for p1, p2, col, base_w, created in self.laser_segments:
                life = 1.0 - ((now - created) / 1.2)
                if life <= 0:
                    continue

                glow_col = QColor(col)
                glow_col.setAlpha(int(140 * life))
                pen_glow = QPen(glow_col, max(3.0, base_w * 1.4 * life))
                pen_glow.setCapStyle(Qt.PenCapStyle.RoundCap)
                painter.setPen(pen_glow)
                painter.drawLine(p1, p2)

                core_col = QColor(255, 255, 255, int(240 * life))
                pen_core = QPen(core_col, max(1.5, base_w * 0.55 * life))
                pen_core.setCapStyle(Qt.PenCapStyle.RoundCap)
                painter.setPen(pen_core)
                painter.drawLine(p1, p2)

        if self.drawing and self.tool == "arrow":
            self.draw_custom_arrow(painter, self.start_point, self.current_point)

        if not self.cursor_over_toolbar and self.mouse_pos.x() >= 0:
            if self.tool == "eraser":
                r = (self.base_width * 2.8) / 2.0
                outline = QColor("#2f3542") if self.notebook_mode else QColor("#ffffff")
                fill = QColor(0, 0, 0, 25) if self.notebook_mode else QColor(255, 255, 255, 40)
                painter.setPen(QPen(outline, 1.5))
                painter.setBrush(QBrush(fill))
                painter.drawEllipse(self.mouse_pos, r, r)
            elif self.tool == "highlighter":
                r = (self.base_width * 2.6) / 2.0
                c = QColor(self.color)
                c.setAlpha(90)
                painter.setPen(QPen(self.color, 1.2))
                painter.setBrush(QBrush(c))
                painter.drawEllipse(self.mouse_pos, r, r)
            elif self.tool == "laser":
                r = max(4.0, self.base_width * 0.7)
                c = QColor(self.color)
                c.setAlpha(180)
                painter.setPen(QPen(QColor("#ffffff"), 1.5))
                painter.setBrush(QBrush(c))
                painter.drawEllipse(self.mouse_pos, r, r)
            elif self.tool == "arrow":
                painter.setPen(QPen(self.color, 2.0))
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawEllipse(self.mouse_pos, 5.0, 5.0)
            else:
                r = max(2.0, self.base_width / 2.0)
                outline = QColor("#2f3542") if self.notebook_mode else QColor("#ffffff")
                painter.setPen(QPen(outline, 1.5))
                painter.setBrush(QBrush(self.color))
                painter.drawEllipse(self.mouse_pos, r, r)


class GlobalTabletFilter(QWidget):
    """Tüm uygulama seviyesinde tablet kalemi baskı olaylarını yakalar."""
    def __init__(self, canvas: ScreenCanvas):
        super().__init__()
        self.canvas = canvas

    def eventFilter(self, obj, event):
        if event.type() in (
            QEvent.Type.TabletPress,
            QEvent.Type.TabletMove,
            QEvent.Type.TabletRelease
        ):
            if self.canvas.handle_tablet_event(event):
                return True
        return super().eventFilter(obj, event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ikon_dosyasi = kaynak_yolu("ikon.ico" if sys.platform == "win32" else "ikon.png")
    if os.path.exists(ikon_dosyasi):
        app.setWindowIcon(QIcon(ikon_dosyasi))

    canvas = ScreenCanvas()
    tablet_filter = GlobalTabletFilter(canvas)
    app.installEventFilter(tablet_filter)
    canvas.show()
    canvas.activateWindow()
    sys.exit(app.exec())