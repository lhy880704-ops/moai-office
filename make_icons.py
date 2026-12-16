#!/usr/bin/env python3
"""모아이 스튜디오 PWA 아이콘 생성 (icon-512.png / icon-192.png).

스카이블루 그라데이션 배경 + 둥근 모서리 기하학 'M' 엠블럼.
maskable 안전 영역(중앙 80%) 안에 엠블럼을 배치해 어떤 마스크에도 잘리지 않게 한다.
"""
from PIL import Image, ImageDraw, ImageFilter

S = 2048          # 작업 해상도 (4x 슈퍼샘플링)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def gradient(size, c1, c2, diagonal=True):
    """대각선(좌상->우하) 선형 그라데이션."""
    w = h = size
    img = Image.new("RGB", (w, h))
    px = img.load()
    step = 4
    for y in range(h):
        for x in range(0, w, step):
            t = ((x / w) * 0.5 + (y / h) * 0.5) if diagonal else (y / h)
            col = lerp(c1, c2, min(1.0, max(0.0, t)))
            for k in range(step):
                if x + k < w:
                    px[x + k, y] = col
    return img


def alpha_gradient(size, top_a, bottom_a):
    """위->아래로 부드럽게 변하는 알파 마스크."""
    img = Image.new("L", (size, size))
    d = ImageDraw.Draw(img)
    for y in range(size):
        a = int(round(top_a + (bottom_a - top_a) * (y / (size - 1))))
        d.line([(0, y), (size, y)], fill=a)
    return img


def rounded_m(size, pts, width):
    """둥근 조인/캡의 기하학 M 스트로크(흰색 불투명 마스크 반환)."""
    layer = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(layer)
    p = [(x * size, y * size) for x, y in pts]
    d.line(p, fill=255, width=width, joint="curve")
    r = width / 2.0
    for x, y in p:
        d.ellipse([x - r, y - r, x + r, y + r], fill=255)
    return layer


def build():
    # 1) 배경: 연한 스카이블루 대각 그라데이션
    bg = gradient(S, (250, 253, 255), (198, 226, 255)).convert("RGBA")

    # 2) 좌상단 부드러운 하이라이트
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-int(S * 0.35), -int(S * 0.45), int(S * 0.75), int(S * 0.62)],
               fill=(255, 255, 255, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(S * 0.12))
    bg = Image.alpha_composite(bg, glow)

    # 3) 엠블럼 뒤 방사형 흰 글로우 (동심원으로 부드럽게 감쇠 — 경계선 없음)
    disc = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    dd = ImageDraw.Draw(disc)
    steps = 160
    r_out = S * 0.60
    for i in range(steps, 0, -1):
        t = i / steps                      # 1 = 바깥, 0 = 중심
        r = r_out * (0.55 + 0.45 * t)
        a = int(round(96 * (1 - t) ** 1.4))
        if a <= 0:
            continue
        cx = cy = S / 2
        dd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, a))
    bg = Image.alpha_composite(bg, disc)

    # 4) M 스트로크 비율 (중앙 80% 안전 영역 내부)
    pts = [(0.300, 0.700), (0.300, 0.300), (0.500, 0.556), (0.700, 0.300), (0.700, 0.700)]
    w = int(S * 0.090)

    # 부드러운 그림자
    mask = rounded_m(S, pts, w)
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shadow.paste(Image.new("RGBA", (S, S), (56, 118, 188, 78)), (0, 0), mask)
    shadow = shadow.filter(ImageFilter.GaussianBlur(S * 0.022))
    shifted = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    shifted.paste(shadow, (0, int(S * 0.012)), shadow)
    bg = Image.alpha_composite(bg, shifted)

    # M 본체: 세로 그라데이션(#4697ea -> #1b569e)
    mfill = gradient(S, (74, 157, 240), (24, 82, 154), diagonal=False).convert("RGBA")
    mbody = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    mbody.paste(mfill, (0, 0), mask)

    # 유리 같은 상단 하이라이트 (부드러운 알파 그라데이션, 경계선 없음)
    hl = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    hl.putalpha(Image.composite(alpha_gradient(S, 55, 0), Image.new("L", (S, S), 0), mask))
    mbody = Image.alpha_composite(mbody, hl)
    bg = Image.alpha_composite(bg, mbody)

    # 5) 아래쪽 얇은 액센트 바 (브랜드 포인트)
    bar = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bar)
    bw = int(S * 0.150)
    bh = int(S * 0.022)
    cx = S // 2
    by = int(S * 0.752)
    bd.rounded_rectangle([cx - bw // 2, by, cx + bw // 2, by + bh],
                         radius=bh // 2, fill=(52, 126, 202, 215))
    bg = Image.alpha_composite(bg, bar)

    out = bg.convert("RGB")
    for px_size, name in ((512, "icon-512.png"), (192, "icon-192.png")):
        out.resize((px_size, px_size), Image.LANCZOS).save(name, "PNG", optimize=True)
        print("saved", name)


if __name__ == "__main__":
    build()
