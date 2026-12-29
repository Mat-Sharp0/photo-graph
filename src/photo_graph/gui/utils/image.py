from PIL import Image
from PySide6.QtGui import QImage, QPixmap


def pil_to_pixmap(image: Image.Image) -> QPixmap:
    image = image.convert("RGBA")
    qimage = QImage(
        image.tobytes("raw", "RGBA"),
        image.width,
        image.height,
        QImage.Format.Format_RGBA8888,
    )
    return QPixmap.fromImage(qimage.copy())
