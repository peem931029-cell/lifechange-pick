#!/usr/bin/env python3
"""계산기 허브 공유 이미지(assets/og-calc.jpg, 1200x630) 생성.

폰트: NotoSansCJKkr-Regular (Bold 대신 stroke_width로 굵기 보정)
사용: python3 tools/make_og.py  (리포지토리 루트에서 실행)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
INK = (20, 22, 26)
INK2 = (86, 91, 102)
INK3 = (139, 144, 156)
BLUE = (255, 90, 31)
BLUE_INK = (217, 69, 15)
SOFT = (255, 242, 236)
LINE = (255, 220, 205)
WHITE = (255, 255, 255)


def font(size):
    return ImageFont.truetype(FONT, size)


def text(d, xy, s, size, fill, bold=0, anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor,
           stroke_width=bold, stroke_fill=fill)


def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    # 배경: 위 흰색 → 아래 옅은 주황 그라데이션
    for y in range(H):
        t = y / H
        r = int(255 - 9 * t)
        g = int(255 - 12 * t)
        b = int(255 - 26 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b))

    # 상단 브랜드
    d.rounded_rectangle([72, 58, 112, 98], radius=12, fill=BLUE)
    text(d, (92, 78), "인", 24, WHITE, anchor="mm")
    text(d, (126, 78), "인싸정보통 · 계산기", 22, BLUE_INK, anchor="lm")

    # 헤드라인
    text(d, (72, 150), "2026 직장인·사장님", 62, INK, bold=2)
    text(d, (72, 236), "필수 계산기 12선", 86, INK, bold=3)
    d.rounded_rectangle([72, 350, 268, 402], radius=26, fill=SOFT)
    text(d, (170, 376), "로그인 없이 무료", 22, BLUE_INK, anchor="mm")

    # 요약 문구
    text(d, (72, 436), "연말정산 · 퇴직금 · 4대보험 · 실업급여", 27, INK2)
    text(d, (72, 478), "전세대출 · 부가세 · 연차수당 · 대출갈아타기", 27, INK2)

    # 도메인
    text(d, (72, 556), "peem931029-cell.github.io/lifechange-pick/calc", 19, INK3)

    # 오른쪽 12칸 타일
    cols, rows = 3, 4
    size, gap = 84, 14
    x0 = W - 72 - (cols * size + (cols - 1) * gap)
    y0 = 132
    for i in range(12):
        cx = i % cols
        cy = i // cols
        x = x0 + cx * (size + gap)
        y = y0 + cy * (size + gap)
        if i == 0:
            d.rounded_rectangle([x, y, x + size, y + size], radius=18, fill=BLUE)
            text(d, (x + size // 2, y + size // 2), "1", 34, WHITE, bold=1, anchor="mm")
        else:
            d.rounded_rectangle([x, y, x + size, y + size], radius=18,
                                fill=WHITE, outline=LINE, width=2)
            text(d, (x + size // 2, y + size // 2), str(i + 1), 30, INK3, anchor="mm")

    img.save("assets/og-calc.jpg", quality=90, optimize=True)
    print("saved assets/og-calc.jpg", img.size)


if __name__ == "__main__":
    main()
