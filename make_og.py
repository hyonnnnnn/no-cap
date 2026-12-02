"""공유 미리보기 이미지 og.png(1200x630) 생성. 이름·문구를 바꿀 때만 손으로 실행: python3 make_og.py
build.py와 달리 Pillow와 macOS 기본 글꼴이 필요하다."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

KO = "/System/Library/Fonts/AppleSDGothicNeo.ttc"
EN = "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"


def ko(size, want="Bold"):
    for i in range(20):
        try:
            f = ImageFont.truetype(KO, size, index=i)
        except OSError:
            break
        if f.getname()[1] == want:
            return f
    return ImageFont.truetype(KO, size, index=0)


def en(size):
    return ImageFont.truetype(EN, size)


W, H = 1200, 630
BG, DOT, FG, MUTED, WHITE, YELLOW, ORANGE = "#CBE2D6", "#B3CFC2", "#141A24", "#4A596B", "#FFFFFF", "#FFE066", "#FF6B3D"
im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)
for y in range(22, H, 44):
    for x in range(22, W, 44):
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=DOT)


def bubble(xy, text, font, fill, side):
    x, y = xy
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    w, h = r - l + 72, b - t + 56
    x0 = x if side == "l" else x - w
    d.rounded_rectangle((x0, y, x0 + w, y + h), radius=44, fill=fill)
    c = (x0, y, x0 + 44, y + 44) if side == "l" else (x0 + w - 44, y, x0 + w, y + 44)
    d.rounded_rectangle(c, radius=10, fill=fill)  # 말풍선 꼬리 쪽 모서리만 각지게
    d.text((x0 + 36 - l, y + 28 - t), text, font=font, fill=FG)
    return y + h


y = bubble((72, 64), "rizz? delulu? no cap?", en(58), WHITE, "l")
bubble((W - 72, y + 22), "그게 뭔데 ㅋㅋ", ko(50), YELLOW, "r")
d.text((68, 330), "노캡사전", font=ko(150, "ExtraBold"), fill=FG)
d.text((76, 512), "요즘 영어 슬랭, 뜻이랑 예문을 단톡방 대화처럼", font=ko(38, "SemiBold"), fill=MUTED)

f, txt = ko(40, "ExtraBold"), "폼 미쳤다"  # 다이컷 스티커
l, t, r, b = d.textbbox((0, 0), txt, font=f)
sw, sh = r - l + 56, b - t + 40
st = Image.new("RGBA", (sw + 24, sh + 24), (0, 0, 0, 0))
sd = ImageDraw.Draw(st)
sd.rounded_rectangle((0, 0, sw + 23, sh + 23), radius=26, fill=FG)
sd.rounded_rectangle((5, 5, sw + 18, sh + 18), radius=22, fill=WHITE)
sd.rounded_rectangle((12, 12, sw + 11, sh + 11), radius=16, fill=ORANGE)
sd.text((12 + 28 - l, 12 + 20 - t), txt, font=f, fill=FG)
st = st.rotate(7, expand=True, resample=Image.BICUBIC)
im.paste(st, (W - st.width - 64, 60), st)
im.save(pathlib.Path(__file__).with_name("og.png"), optimize=True)
print("og.png saved", im.size)
