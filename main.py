import os, zlib, struct, math
def clamp(v, a, b):
    return a if v < a else (b if v > b else v)
class Rasterizer:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.pixels = bytearray(w * h * 3)
    def set_px(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.pixels[i] = c[0]
            self.pixels[i+1] = c[1]
            self.pixels[i+2] = c[2]
    def rect(self, x0, y0, x1, y1, c):
        xmin, xmax = max(0, min(x0, x1)), min(self.w, max(x0, x1))
        ymin, ymax = max(0, min(y0, y1)), min(self.h, max(y0, y1))
        for y in range(ymin, ymax):
            row = (y * self.w + xmin) * 3
            for x in range(xmin, xmax):
                self.pixels[row] = c[0]
                self.pixels[row+1] = c[1]
                self.pixels[row+2] = c[2]
                row += 3
    def line(self, x0, y0, x1, y1, c, width=1):
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        cx, cy = x0, y0
        r2 = (width / 2.0) ** 2
        r_int = math.ceil(width / 2.0) + 1
        while True:
            for ny in range(cy - r_int, cy + r_int + 1):
                for nx in range(cx - r_int, cx + r_int + 1):
                    if (nx - cx)**2 + (ny - cy)**2 <= r2:
                        self.set_px(nx, ny, c)
            if cx == x1 and cy == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                cx += sx
            if e2 < dx:
                err += dx
                cy += sy
    def ellipse(self, cx, cy, rx, ry, c, outline=None, width=6):
        if rx <= 0 or ry <= 0:
            return
        xmin = max(0, cx - rx - width - 2)
        xmax = min(self.w, cx + rx + width + 3)
        ymin = max(0, cy - ry - width - 2)
        ymax = min(self.h, cy + ry + width + 3)
        rx2 = rx * rx
        ry2 = ry * ry
        for y in range(ymin, ymax):
            dy = y - cy
            dy2 = dy * dy
            for x in range(xmin, xmax):
                dx = x - cx
                dx2 = dx * dx
                val = dx2 * ry2 + dy2 * rx2
                bound = rx2 * ry2
                if outline is not None:
                    inner_rx = max(0, rx - width)
                    inner_ry = max(0, ry - width)
                    in_inner = (dx * dx * (inner_ry**2) + dy * dy * (inner_rx**2)) <= (inner_rx**2 * inner_ry**2)
                    in_outer = val <= bound
                    if in_outer and not in_inner:
                        self.set_px(x, y, outline)
                    elif in_inner:
                        self.set_px(x, y, c)
                else:
                    if val <= bound:
                        self.set_px(x, y, c)
    def polygon(self, points, c, outline=None, width=6):
        if not points:
            return
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        xmin = max(0, min(xs))
        xmax = min(self.w, max(xs) + 1)
        ymin = max(0, min(ys))
        ymax = min(self.h, max(ys) + 1)
        n = len(points)
        for y in range(ymin, ymax):
            for x in range(xmin, xmax):
                inside = False
                p1x, p1y = points[0]
                for i in range(n + 1):
                    p2x, p2y = points[i % n]
                    if y > min(p1y, p2y):
                        if y <= max(p1y, p2y):
                            if x <= max(p1x, p2x):
                                if p1y != p2y:
                                    xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                                    if p1x == p2x or x <= xinters:
                                        inside = not inside
                    p1x, p1y = p2x, p2y
                if inside:
                    self.set_px(x, y, c)
        if outline is not None:
            for i in range(n):
                p1 = points[i]
                p2 = points[(i + 1) % n]
                self.line(p1[0], p1[1], p2[0], p2[1], outline, width)

def save_png(pixels, w, h, path):
    if len(pixels) != w * h * 3:
        raise ValueError("Invalid pixel buffer size")
    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        start = y * stride
        raw.extend(pixels[start:start + stride])
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 9)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png)
    print(f"Saved {path}, {len(png)} bytes")

def main():
    w, h = 1024, 1024
    r = Rasterizer(w, h)
    cream = (255, 243, 224)
    brown = (50, 30, 20)
    r.rect(0, 0, w, h, cream)
    r.rect(100, 90, 320, 380, (255, 252, 240))
    r.ellipse(210, 235, 110, 145, cream, outline=brown, width=6)
    r.line(210, 90, 210, 380, brown, 6)
    r.line(100, 235, 320, 235, brown, 6)
    r.rect(0, 720, w, h, (210, 140, 80))
    r.rect(0, 720, w, 750, (235, 165, 95))
    r.line(0, 720, w, 720, brown, 5)
    r.ellipse(390, 815, 150, 26, (190, 120, 70))
    r.ellipse(760, 880, 215, 58, (70, 45, 30), outline=brown, width=6)
    tail_pts = [(150, 620), (205, 640), (200, 800), (235, 825), (170, 825), (135, 700)]
    r.polygon(tail_pts, (245, 150, 60), outline=brown, width=6)
    r.line(165, 680, 195, 700, brown, 5)
    r.line(175, 730, 205, 750, brown, 5)
    ear_left = [(215, 330), (255, 185), (340, 300)]
    r.polygon(ear_left, (245, 150, 60), outline=brown, width=6)
    r.polygon([(240, 300), (260, 220), (315, 290)], (255, 180, 180))
    ear_right = [(445, 300), (560, 190), (565, 345)]
    r.polygon(ear_right, (245, 150, 60), outline=brown, width=6)
    r.polygon([(465, 300), (535, 220), (545, 315)], (255, 180, 180))
    r.polygon([(390, 225), (420, 275), (360, 275)], (90, 180, 90), outline=brown, width=5)
    r.line(390, 225, 390, 275, brown, 4)
    r.ellipse(390, 680, 145, 140, (245, 150, 60), outline=brown, width=6)
    r.ellipse(390, 700, 92, 105, (255, 220, 180))
    r.ellipse(390, 450, 175, 175, (245, 150, 60), outline=brown, width=6)
    r.line(360, 300, 375, 325, (200, 110, 30), width=7)
    r.line(390, 295, 390, 325, (200, 110, 30), width=7)
    r.line(420, 300, 405, 325, (200, 110, 30), width=7)
    r.line(270, 375, 345, 385, brown, 6)
    r.line(435, 385, 510, 375, brown, 6)
    r.ellipse(320, 420, 42, 26, (255, 255, 255), outline=brown, width=6)
    r.ellipse(320, 420, 24, 17, (40, 25, 20))
    r.ellipse(310, 410, 6, 6, (255, 255, 255))
    r.line(278, 412, 362, 412, brown, 7)
    r.ellipse(460, 420, 42, 26, (255, 255, 255), outline=brown, width=6)
    r.ellipse(460, 420, 24, 17, (40, 25, 20))
    r.ellipse(450, 410, 6, 6, (255, 255, 255))
    r.line(418, 412, 502, 412, brown, 7)
    r.ellipse(390, 465, 22, 15, (255, 140, 160), outline=brown, width=5)
    r.line(390, 480, 390, 500, brown, 5)
    r.line(390, 500, 365, 512, brown, 5)
    r.line(390, 500, 415, 512, brown, 5)
    for wy in [450, 475, 500]:
        r.line(300, 470, 195, wy, brown, 4)
        r.line(480, 470, 585, wy, brown, 4)
    r.ellipse(325, 805, 42, 34, (245, 150, 60), outline=brown, width=6)
    r.ellipse(310, 815, 7, 7, brown)
    r.ellipse(325, 820, 7, 7, brown)
    r.ellipse(340, 815, 7, 7, brown)
    r.ellipse(455, 805, 42, 34, (245, 150, 60), outline=brown, width=6)
    r.ellipse(440, 815, 7, 7, brown)
    r.ellipse(455, 820, 7, 7, brown)
    r.ellipse(470, 815, 7, 7, brown)
    r.polygon([(470, 600), (540, 640), (505, 700), (445, 655)], (245, 150, 60), outline=brown, width=6)
    r.ellipse(525, 635, 20, 16, (70, 45, 30))
    pot_poly = [(690, 645), (945, 645), (915, 825), (690, 825)]
    r.polygon(pot_poly, (210, 95, 50), outline=brown, width=6)
    r.ellipse(675, 735, 48, 98, (230, 115, 65), outline=brown, width=6)
    r.ellipse(675, 735, 30, 76, (140, 60, 30))
    r.ellipse(668, 735, 20, 58, (70, 45, 30))
    stems = [(545, 575), (575, 660), (590, 745), (560, 825)]
    for sx, sy in stems:
        r.line(660, 730, sx, sy, (60, 140, 60), 7)
    leaves_data = [
        [(545, 540), (580, 600), (520, 605)],
        [(575, 625), (615, 680), (555, 690)],
        [(590, 715), (630, 765), (565, 770)],
        [(560, 795), (600, 850), (530, 855)]
    ]
    for lpts in leaves_data:
        r.polygon(lpts, (60, 140, 60), outline=brown, width=5)
    clumps = [(600, 790, 12), (560, 820, 15), (640, 855, 14), (820, 865, 16), (900, 885, 10)]
    for cx, cy, cr in clumps:
        r.ellipse(cx, cy, cr, cr, (70, 45, 30), outline=brown, width=4)
    r.ellipse(545, 800, 13, 9, (70, 45, 30))
    r.ellipse(515, 825, 13, 9, (70, 45, 30))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = f"{out_dir}/entry.png"
    try:
        save_png(r.pixels, w, h, path)
    except Exception as e:
        print(f"Primary save failed: {e}")
save_fallback = lambda p: None
try:
    main()
except Exception as e:
    print(f"Error in main: {e}")
    try:
        os.makedirs("/output", exist_ok=True)
        save_png(Rasterizer(1024, 1024).pixels, 1024, 1024, "/output/entry.png")
    except Exception as e2:
        print(f"Fallback failed: {e2}")
if __name__ == "__main__":
    pass
