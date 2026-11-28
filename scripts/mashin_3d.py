#!/usr/bin/env python3
# توليد مدل سه‌بعدي ماشين‌هاي تيزپا — Wavefront OBJ با سه گروه مصالح:
#   badaneh (رنگ بدنه) / shisheh (شيشه) / torbat (تريم تيره)
# محورها: +x جلو، +y بالا، +z پهنا. مبدأ وسط ماشين، زمين y=0.
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "game", "assets", "models")

# پارامتر هر سبك: طول/پهنا/بلندي/شعاع چرخ مطابق SABK_MASHINHA
SABKHA = {
    "koupe":   {"tool": 96, "pahna": 44, "bala": 27, "sagh": 8,
                "k0": 0.14, "k1": 0.46, "noc": 0.86, "saghf": 0.99},
    "sadegan": {"tool": 94, "pahna": 43, "bala": 29, "sagh": 9,
                "k0": 0.18, "k1": 0.54, "noc": 0.84, "saghf": 0.98},
    "hachbek": {"tool": 83, "pahna": 42, "bala": 31, "sagh": 9,
                "k0": 0.08, "k1": 0.62, "noc": 0.86, "saghf": 0.99},
    "mosuli":  {"tool": 100, "pahna": 46, "bala": 28, "sagh": 8,
                "k0": 0.12, "k1": 0.44, "noc": 0.88, "saghf": 0.97},
    "formula": {"tool": 100, "pahna": 40, "bala": 22, "sagh": 5,
                "k0": 0.04, "k1": 0.22, "noc": 0.62, "saghf": 0.0},
    "van":     {"tool": 100, "pahna": 44, "bala": 36, "sagh": 10,
                "k0": 0.26, "k1": 0.74, "noc": 0.94, "saghf": 1.0},
}

verts = []
faces = []
mat_of_face = []


def v(x, y, z):
    verts.append((x, y, z))
    return len(verts)


def goosh(a, b, c, mat):
    faces.append((a, b, c))
    mat_of_face.append(mat)


def panjareh(a, b, c, d, mat):
    goosh(a, b, c, mat)
    goosh(a, c, d, mat)


def loft(halgheha, mat):
    n = len(halgheha)
    for i in range(n - 1):
        h1 = halgheha[i]
        h2 = halgheha[i + 1]
        m = len(h1)
        for k in range(m):
            k2 = (k + 1) % m
            panjareh(h1[k], h1[k2], h2[k2], h2[k], mat)


def badaneh_halghe(x, pahna_nesf, y_paeen, y_shane):
    A = (pahna_nesf * 0.86, y_paeen)
    B = (pahna_nesf, y_paeen + (y_shane - y_paeen) * 0.28)
    C = (pahna_nesf * 0.965, y_shane - (y_shane - y_paeen) * 0.16)
    D = (pahna_nesf * 0.60, y_shane)
    rast = [v(x, y, z) for (z, y) in [A, B, C, D]]
    chap = [v(x, y, -z) for (z, y) in reversed([A, B, C, D])]
    return rast + chap + [rast[0]]


def kabin_halghe(x, pahna_nesf, y_paeen, y_bala):
    rast = [v(x, y_paeen, pahna_nesf), v(x, y_bala, pahna_nesf * 0.60)]
    chap = [v(x, y_bala, -pahna_nesf * 0.60), v(x, y_paeen, -pahna_nesf)]
    return rast + chap + [rast[0]]


def sakht(name, P):
    del verts[:]
    del faces[:]
    del mat_of_face[:]
    L = P["tool"]
    W = P["pahna"]
    H = P["bala"]
    R = P["sagh"]
    x_t = -L * 0.5
    x_j = L * 0.5
    y_paeen = R * 0.62
    x_k0 = -L * 0.5 + L * P["k0"]
    x_k1 = -L * 0.5 + L * P["k1"]
    y_shane = R + (H - R) * 0.42
    y_saghf = H * P["saghf"] + (R * (1.0 - P["saghf"]) if P["saghf"] > 0 else 0)

    def shane_x(x):
        t = (x - x_t) / L
        if t < 0.08:
            return y_shane * 0.94
        if t < 0.20:
            return y_shane * (0.94 + (t - 0.08) / 0.12 * 0.06)
        if t > 0.90:
            return y_shane * (1.0 - (t - 0.90) / 0.10 * 0.30)
        if t > 0.76:
            return y_shane * (1.0 - (t - 0.76) / 0.14 * 0.16)
        return y_shane

    def pahna_x(x):
        t = (x - x_t) / L
        noc = P["noc"]
        if t < 0.06 or t > 0.94:
            return W * 0.5 * noc
        if t < 0.14:
            return W * 0.5 * (noc + (t - 0.06) / 0.08 * (1 - noc))
        if t > 0.86:
            return W * 0.5 * (1 - (t - 0.86) / 0.08 * (1 - noc))
        return W * 0.5

    # --- بدنه اصلی ---
    istga = [x_t + L * 0.02, x_t + L * 0.10, x_t + L * 0.22, x_t + L * 0.42,
             x_t + L * 0.62, x_t + L * 0.78, x_t + L * 0.90, x_j - L * 0.015]
    halgheha = [badaneh_halghe(x, pahna_x(x), y_paeen, shane_x(x)) for x in istga]
    loft(halgheha, "badaneh")
    for h in (halgheha[0], halgheha[-1]):
        sar = h[3:7]
        panjareh(sar[0], sar[3], sar[2], sar[1], "badaneh")

    # --- کابین (فرمولا کابین ندارد) ---
    if name != "formula":
        pahna_k = W * 0.5 * 0.90
        x_saghf0 = x_k0 + (x_k1 - x_k0) * 0.38
        x_saghf1 = x_k0 + (x_k1 - x_k0) * 0.64
        kh = [
            kabin_halghe(x_k0, pahna_k * 0.78, shane_x(x_k0) - 2.0, shane_x(x_k0) + (y_saghf - shane_x(x_k0)) * 0.72),
            kabin_halghe(x_saghf0, pahna_k, shane_x(x_saghf0) - 1.0, y_saghf),
            kabin_halghe(x_saghf1, pahna_k, shane_x(x_saghf1) - 1.0, y_saghf),
            kabin_halghe(x_k1, pahna_k * 0.82, shane_x(x_k1) - 2.0, shane_x(x_k1) + 1.0),
        ]
        loft(kh, "shisheh")
        s0, s1 = kh[1], kh[2]
        panjareh(s0[1], s0[2], s1[2], s1[1], "badaneh")

    # --- تريم: سپرها ---
    for (x0, x1, jelo) in ((x_t, x_t + L * 0.055, False), (x_j - L * 0.055, x_j, True)):
        y0 = y_paeen
        y1 = y_paeen + (shane_x(x0) - y_paeen) * 0.42
        nish = [v(x0, y0, pahna_x(x0)), v(x0, y1, pahna_x(x0) * 0.95),
                v(x0, y1, -pahna_x(x0) * 0.95), v(x0, y0, -pahna_x(x0))]
        sar = [v(x1, y0, pahna_x(x1)), v(x1, y1, pahna_x(x1) * 0.95),
               v(x1, y1, -pahna_x(x1) * 0.95), v(x1, y0, -pahna_x(x1))]
        loft([nish, sar], "torbat")
        p1 = sar if jelo else nish
        panjareh(p1[0], p1[1], p1[2], p1[3], "torbat")

    # --- ريزپهلو ---
    for sgn in (1.0, -1.0):
        x0, x1 = x_t + L * 0.14, x_j - L * 0.14
        z = pahna_x(0.0) * 0.99 * sgn
        a = v(x0, y_paeen, z)
        b = v(x1, y_paeen, z * 0.985)
        c = v(x1, y_paeen + 3.2, z * 0.985)
        d = v(x0, y_paeen + 3.2, z)
        panjareh(a, b, c, d, "torbat")

    # --- فرمولا: هاله موتور پشت سر راننده ---
    if name == "formula":
        x0, x1 = x_t + L * 0.34, x_t + L * 0.52
        a = v(x0, y_shane, W * 0.20)
        b = v(x1, y_shane, W * 0.18)
        c = v(x1, y_shane + 3.0, W * 0.18)
        d = v(x0, y_shane + 3.0, W * 0.20)
        panjareh(a, b, c, d, "torbat")

    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, "mashin_%s.obj" % name)
    with open(p, "w") as f:
        f.write("# TizPa mashin %s\nmtllib mashin.mtl\no mashin\n" % name)
        for (x, y, z) in verts:
            f.write("v %.3f %.3f %.3f\n" % (x, y, z))
        for mat in ("badaneh", "shisheh", "torbat"):
            tawan = [i for i, m in enumerate(mat_of_face) if m == mat]
            if not tawan:
                continue
            f.write("g %s\nusemtl %s\n" % (mat, mat))
            for i in tawan:
                a, b, c = faces[i]
                f.write("f %d %d %d\n" % (a, b, c))
    print("sakht:", p, len(verts), "vert", len(faces), "face")


def noskhe_mtl():
    p = os.path.join(OUT, "mashin.mtl")
    with open(p, "w") as f:
        f.write("newmtl badaneh\nKd 0.800 0.200 0.200\nKs 0.4 0.4 0.4\nNs 60\nillum 2\n")
        f.write("newmtl shisheh\nKd 0.050 0.070 0.100\nKs 0.8 0.8 0.8\nNs 200\nillum 2\n")
        f.write("newmtl torbat\nKd 0.060 0.060 0.070\nKs 0.1 0.1 0.1\nNs 10\nillum 2\n")
    print("sakht:", p)


if __name__ == "__main__":
    for nam, P in SABKHA.items():
        sakht(nam, P)
    noskhe_mtl()
