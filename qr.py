"""
QR Code Generator - URL dan QR kod yaratish
Kerakli kutubxona: pip install qrcode[pil]
"""

import qrcode


def make_qr(url: str, filename: str = "qrcode.png", box_size: int = 10, border: int = 4):
    """
    URL dan QR kod yaratadi va PNG fayl sifatida saqlaydi.

    :param url: QR kodga aylantiriladigan URL yoki matn
    :param filename: Saqlash uchun fayl nomi
    :param box_size: Har bir "katak" pikseldagi o'lchami
    :param border: Atrofdagi bo'sh joy (kataklarda)
    """
    qr = qrcode.QRCode(
        version=1,                                  # 1-40 oralig'ida (None = avtomatik)
        error_correction=qrcode.constants.ERROR_CORRECT_M,  # L, M, Q, H
        box_size=box_size,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)
    print(f"✅ QR kod yaratildi: {filename}")


if __name__ == "__main__":
    # Foydalanuvchidan URL so'rash
    url = input("URL kiriting: ").strip()

    if not url:
        print("❌ URL bo'sh bo'lmasligi kerak!")
    else:
        filename = input("Fayl nomi (Enter = qrcode.png): ").strip() or "qrcode.png"
        if not filename.endswith(".png"):
            filename += ".png"
        make_qr(url, filename)