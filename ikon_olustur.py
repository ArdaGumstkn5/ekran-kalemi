import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import (
    QImage, QPainter, QColor, QLinearGradient,
    QPen, QBrush, QPolygonF
)
from PyQt6.QtCore import Qt, QPointF, QRectF

app = QApplication(sys.argv)

# 256x256 yüksek çözünürlüklü ikon tuvali
size = 256
img = QImage(size, size, QImage.Format.Format_ARGB32)
img.fill(Qt.GlobalColor.transparent)

p = QPainter(img)
p.setRenderHint(QPainter.RenderHint.Antialiasing, True)

# 1. Yuvarlatılmış koyu stüdyo kare arka plan
bg_grad = QLinearGradient(0, 0, size, size)
bg_grad.setColorAt(0.0, QColor("#1e1e2a"))
bg_grad.setColorAt(1.0, QColor("#121218"))

p.setPen(QPen(QColor("#5865f2"), 8))
p.setBrush(QBrush(bg_grad))
p.drawRoundedRect(QRectF(12, 12, size - 24, size - 24), 56, 56)

# 2. Arkada zarif parlayan çizim eğrisi
curve_pen = QPen(QColor("#ff4757"), 14, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
p.setPen(curve_pen)
p.drawArc(48, 115, 130, 85, 190 * 16, 150 * 16)

# 3. Diyagonal modern kalem gövdesi
p.save()
p.translate(132, 124)
p.rotate(-45)

pen_grad = QLinearGradient(-20, -75, 20, 75)
pen_grad.setColorAt(0.0, QColor("#7b86ff"))
pen_grad.setColorAt(1.0, QColor("#5865f2"))

p.setPen(Qt.PenStyle.NoPen)
p.setBrush(QBrush(pen_grad))
p.drawRoundedRect(QRectF(-18, -75, 36, 115), 10, 10)

# Kalem ucu (beyaz koni + neon nokta)
p.setBrush(QBrush(QColor("#f5f6fa")))
tip = QPolygonF([
    QPointF(-18, 40),
    QPointF(18, 40),
    QPointF(0, 82)
])
p.drawPolygon(tip)

p.setBrush(QBrush(QColor("#ff4757")))
p.drawPolygon(QPolygonF([
    QPointF(-6, 68),
    QPointF(6, 68),
    QPointF(0, 82)
]))
p.restore()
p.end()

# Windows .ico formatında kaydet
img.save("ikon.ico", "ICO")
print("ikon.ico basariyla olusturuldu!")