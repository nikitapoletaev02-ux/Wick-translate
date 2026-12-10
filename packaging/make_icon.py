"""Write the app icon (wick.gui.main_window.app_icon, drawn in code) as a multi-size .ico for the .exe and
the installer. Usage: python packaging/make_icon.py OUT.ico"""

import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PIL import Image
from PySide6.QtCore import QBuffer, QIODevice
from PySide6.QtWidgets import QApplication


def main(out: str) -> int:
    app = QApplication([])  # noqa: F841 - the icon is drawn with Qt
    from wick.gui.main_window import app_icon

    icon = app_icon()
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    if Path(out).suffix.lower() == ".icns":
        # iconutil expects the standard macOS iconset directory layout.
        names = (
            (16, "icon_16x16.png"), (32, "icon_16x16@2x.png"),
            (32, "icon_32x32.png"), (64, "icon_32x32@2x.png"),
            (128, "icon_128x128.png"), (256, "icon_128x128@2x.png"),
            (256, "icon_256x256.png"), (512, "icon_256x256@2x.png"),
            (512, "icon_512x512.png"), (1024, "icon_512x512@2x.png"),
        )
        with tempfile.TemporaryDirectory() as temp:
            iconset = Path(temp) / "Wick-translate.iconset"
            iconset.mkdir()
            for size, name in names:
                if not icon.pixmap(size, size).save(str(iconset / name), "PNG"):
                    raise RuntimeError(f"Could not render {name}")
            subprocess.run(["iconutil", "-c", "icns", str(iconset), "-o", out], check=True)
    else:
        sizes = (16, 20, 24, 32, 40, 48, 64, 128, 256)
        frames = []
        for size in sizes:
            buf = QBuffer()
            buf.open(QIODevice.WriteOnly)
            icon.pixmap(size, size).save(buf, "PNG")
            frames.append(Image.open(io.BytesIO(bytes(buf.data()))).convert("RGBA"))
        frames[-1].save(out, format="ICO", sizes=[(s, s) for s in sizes], append_images=frames[:-1])
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "Wick.ico"))
