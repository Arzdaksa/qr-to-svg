# QR photo to SVG

**Photo of a QR code in, a clean SVG ready to 3D print out.**

I needed to print a lot of different QR codes for my 3D printing business, so I built this: it reads the QR from any photo, decodes the link, and redraws it as a crisp vector you can extrude in any CAD tool.

```bash
pip install qrcode qreader opencv-python
python main.py          # pick a photo, get qr_as_svg/<name>.svg
```

**Stack** · Python · QReader · OpenCV · qrcode · Tkinter

---
<sub>More of my work: <a href="https://arzdaksa.github.io">arzdaksa.github.io</a></sub>
