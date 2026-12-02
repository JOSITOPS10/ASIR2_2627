"""
Eye -> Space
Un ojo en ASCII a color que parpadea, mira alrededor y se aleja hasta
convertirse en un globo ocular rosado flotando entre estrellas.

Requisitos:  pip install numpy pillow
Ejecutar:    python eye_space.py        (Esc = salir, R = reiniciar)
"""
import sys
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# ------------------------------------------------------------------ ajustes
COLS, ROWS = 130, 50      # tamano de la rejilla de caracteres
FONT_SIZE = 13            # tamano de letra (sube/baja para agrandar la ventana)
FPS = 24
DURATION = 16.0           # segundos que dura un ciclo
RAMP = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"


# ------------------------------------------------------------------ utilidades
def smooth(a, b, x):
    """smoothstep; funciona tambien con a > b (transicion inversa)."""
    t = np.clip((np.asarray(x, dtype=np.float32) - a) / (b - a), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def noise(x, y, k=1.0):
    """Ruido suave barato (valores entre -1 y 1)."""
    return (np.sin(x * 7.1 * k + np.sin(y * 5.3 * k))
            + np.sin(y * 9.7 * k + np.sin(x * 4.1 * k))
            + np.sin((x + y) * 13.3 * k)) / 3.0


def load_font(size):
    for name in ("consola.ttf", "Consolas.ttf", "DejaVuSansMono.ttf",
                 "Menlo.ttc", "cour.ttf", "Courier New.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def build_atlas(font):
    """Dibuja cada caracter y los ordena de menos a mas 'tinta'."""
    cw = int(round(font.getlength("M")))
    asc, desc = font.getmetrics()
    ch = asc + desc
    atlas = np.zeros((len(RAMP), ch, cw), np.float32)
    for i, c in enumerate(RAMP):
        im = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(im).text((0, 0), c, fill=255, font=font)
        atlas[i] = np.asarray(im, dtype=np.float32) / 255.0
    order = np.argsort(atlas.sum(axis=(1, 2)))
    return atlas[order], cw, ch


# ------------------------------------------------------------------ escena
class EyeSpace:
    def __init__(self):
        font = load_font(FONT_SIZE)
        self.atlas, self.cw, self.ch = build_atlas(font)
        self.n_chars = len(RAMP)
        aspect = (COLS * self.cw) / (ROWS * self.ch)
        xs = ((np.arange(COLS) + 0.5) / COLS * 2 - 1) * aspect
        ys = 1 - (np.arange(ROWS) + 0.5) / ROWS * 2
        self.X, self.Y = [a.astype(np.float32) for a in np.meshgrid(xs, ys)]

        rng = np.random.default_rng(7)
        n = 70
        self.sx = rng.uniform(-aspect, aspect, n)
        self.sy = rng.uniform(-1, 1, n)
        self.sb = rng.uniform(0.3, 1.0, n) ** 2
        self.sp = rng.uniform(0, 6.28, n)
        self.ss = rng.uniform(0.006, 0.014, n)

    # ---- escena A: primer plano del ojo + piel
    def close_up(self, t, Z):
        X, Y = self.X, self.Y
        x, y = X / Z, Y / Z

        # parpadeo
        b = 0.0
        for tc in (2.4, 5.8):
            b = max(b, float(np.clip(1 - abs(t - tc) / 0.18, 0, 1)))

        q = np.clip(1 - x * x, 0, 1) ** 0.75
        up = (0.46 - 0.56 * b) * q
        lo = (-0.26 + 0.16 * b) * q
        inside = (y < up) & (y > lo) & (np.abs(x) < 1)
        dx = np.maximum(np.abs(x) - 1, 0)
        dy = np.maximum(np.maximum(y - up, lo - y), 0)
        dist = np.hypot(dx, dy)

        # --- piel
        n = noise(x * 3, y * 3, 2.5)
        skin = np.array([0.62, 0.40, 0.29], np.float32) * (0.9 + 0.1 * n)[..., None]
        shadow = 0.42 + 0.58 * smooth(0, 0.7, dist)
        crease = np.exp(-((y - (0.46 * q + 0.20)) / 0.05) ** 2) * (np.abs(x) < 1.05)
        lashes = np.clip(1 - dist / 0.06, 0, 1) * (y > 0.05) * (0.5 + 0.5 * np.sin(x * 80)) ** 3
        skin_col = skin * (shadow * (1 - 0.45 * crease) * (1 - 0.9 * lashes))[..., None]
        skin_col *= (1 - 0.25 * (X * X) / 2)[..., None]

        # --- ojo
        gx = 0.16 * np.sin(t * 0.8) * (1 - smooth(5, 9, t))
        gy = 0.04 * np.cos(t * 1.1)
        ex, ey = x - gx, y - gy
        r = np.hypot(ex, ey)
        ang = np.arctan2(ey, ex)

        corner = smooth(0.55, 1.0, np.abs(x))[..., None]
        lid_shadow = (0.5 + 0.5 * smooth(0, 0.28, up - y))[..., None]
        sclera = (np.array([0.92, 0.86, 0.82]) * (1 - corner)
                  + np.array([0.85, 0.45, 0.42]) * corner) * lid_shadow

        pupil = 0.12 + 0.035 * np.sin(t * 1.3)
        ri = 0.34
        tt = np.clip((r - pupil) / (ri - pupil), 0, 1)[..., None]
        iris = np.array([0.88, 0.55, 0.20]) * (1 - tt) + np.array([0.45, 0.22, 0.10]) * tt
        fib = 0.5 + 0.5 * np.sin(ang * 38 + 3 * np.sin(ang * 5 + r * 20))
        iris = iris * (0.55 + 0.6 * fib)[..., None]
        iris = iris * (1 - 0.75 * smooth(0.27, 0.34, r))[..., None]
        iris = iris * smooth(pupil - 0.01, pupil + 0.01, r)[..., None]
        mix = smooth(ri + 0.008, ri - 0.008, r)[..., None]
        eye = sclera * (1 - mix) + iris * mix
        spec = np.exp(-((ex + 0.10) ** 2 + (ey - 0.12) ** 2) / 0.0016)
        eye = eye + (spec * 0.9)[..., None] * (b < 0.5)
        rim = smooth(0, 0.04, np.minimum(up - y, y - lo))
        eye = eye * (0.6 + 0.4 * rim)[..., None]

        col = np.where(inside[..., None], eye, skin_col)
        return col * smooth(0.30, 0.75, Z)

    # ---- estrellas
    def stars(self, t):
        X, Y = self.X, self.Y
        out = np.zeros_like(X)
        tw = 0.6 + 0.4 * np.sin(t * 2 + self.sp)
        for i in range(len(self.sx)):
            dx, dy = X - self.sx[i], Y - self.sy[i]
            s = self.ss[i]
            core = np.exp(-(dx * dx + dy * dy) / (s * s))
            arm_h = np.exp(-dy * dy / (s * s * 0.1)) * np.exp(-np.abs(dx) / (s * 5))
            arm_v = np.exp(-dx * dx / (s * s * 0.1)) * np.exp(-np.abs(dy) / (s * 5))
            out += (core + 0.5 * (arm_h + arm_v)) * self.sb[i] * tw[i]
        return out[..., None] * np.array([0.8, 0.85, 1.0], np.float32)

    # ---- escena B: globo ocular en el espacio
    def eyeball(self, t, Z):
        X, Y = self.X, self.Y
        cy = 0.03 * np.sin(t * 0.9)
        rB = 0.38
        dxs, dys = X, Y - cy
        d = np.hypot(dxs, dys)
        nx, ny = dxs / rB, dys / rB
        rr = nx * nx + ny * ny
        inb = rr < 1
        nz = np.sqrt(np.clip(1 - rr, 0, 1))

        L = np.array([-0.45, 0.5, 0.74])
        L = L / np.linalg.norm(L)
        diff = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
        light = (0.18 + 0.95 * diff ** 1.1)[..., None]

        vein = np.clip(noise(nx * 6, ny * 6, 1.5), 0, 1)[..., None]
        base = np.array([0.93, 0.62, 0.60]) * (1 - 0.35 * vein)

        igx = 0.15 * np.sin(t * 0.8)
        igy = 0.05 * np.cos(t * 1.1)
        ir = np.hypot(nx - igx, ny - igy)
        ang = np.arctan2(ny - igy, nx - igx)
        pupil = 0.17 + 0.03 * np.sin(t * 1.3)
        tt = np.clip((ir - pupil) / (0.42 - pupil), 0, 1)[..., None]
        iris = np.array([0.95, 0.45, 0.55]) * (1 - tt) + np.array([0.55, 0.18, 0.30]) * tt
        iris = iris * (0.55 + 0.6 * (0.5 + 0.5 * np.sin(ang * 36 + 3 * np.sin(ang * 5 + ir * 20))))[..., None]
        iris = iris * smooth(pupil - 0.015, pupil + 0.015, ir)[..., None]
        mix = smooth(0.43, 0.41, ir)[..., None]

        h = L + np.array([0, 0, 1.0])
        h = h / np.linalg.norm(h)
        nh = np.clip(nx * h[0] + ny * h[1] + nz * h[2], 0, 1)
        spec = (nh ** 60 * 0.9)[..., None]

        sphere = (base * (1 - mix) + iris * mix) * light + spec
        halo = np.where(d >= rB, np.exp(-np.clip(d - rB, 0, None) / 0.07) * 0.55, 0)[..., None]
        halo = halo * np.array([1.0, 0.35, 0.5])
        return sphere, inb[..., None], halo

    # ---- composicion de un fotograma
    def frame(self, t):
        T = DURATION
        Z = 1.1 - 0.83 * float(smooth(3.0, 11.0, t))      # zoom: 1.1 -> 0.27
        m = smooth(0.62, 0.38, Z)[()]                      # aparece el globo
        ks = smooth(0.30, 0.75, Z)[()]                     # desaparece la piel

        out = self.close_up(t, Z)
        out = out + self.stars(t) * (1 - ks)
        sphere, inb, halo = self.eyeball(t, Z)
        out = out * (1 - m * inb) + sphere * (m * inb) + halo * m
        out = out * float(smooth(0, 0.6, t) * smooth(T, T - 0.8, t))
        return self.to_ascii(out)

    def to_ascii(self, rgb):
        rgb = np.clip(rgb, 0, 1.5)
        lum = np.clip(rgb @ np.array([0.30, 0.59, 0.11], np.float32), 0, 1)
        idx = (lum ** 0.8 * (self.n_chars - 1)).astype(int)
        mx = rgb.max(axis=-1, keepdims=True)
        col = rgb / np.maximum(mx, 1e-3) * np.clip(0.40 + 0.8 * mx, 0, 1)
        glyph = self.atlas[idx]                             # (R, C, ch, cw)
        img = glyph[..., None] * col[:, :, None, None, :]   # (R, C, ch, cw, 3)
        img = img.transpose(0, 2, 1, 3, 4).reshape(ROWS * self.ch, COLS * self.cw, 3)
        return (np.clip(img, 0, 1) * 255).astype(np.uint8)


# ------------------------------------------------------------------ ventana
def main():
    import tkinter as tk
    from PIL import ImageTk

    scene = EyeSpace()
    root = tk.Tk()
    root.title("Eye -> Space")
    root.configure(bg="black")
    label = tk.Label(root, bg="black", bd=0)
    label.pack()
    state = {"t0": time.time()}

    def tick():
        t = (time.time() - state["t0"]) % DURATION
        photo = ImageTk.PhotoImage(Image.fromarray(scene.frame(t)))
        label.configure(image=photo)
        label.image = photo
        root.after(max(1, int(1000 / FPS)), tick)

    root.bind("<Escape>", lambda e: root.destroy())
    root.bind("r", lambda e: state.update(t0=time.time()))
    tick()
    root.mainloop()


if __name__ == "__main__":
    sys.exit(main())

