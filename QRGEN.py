import qrcode

def create_qr_code(website_url):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    qr.add_data(website_url)
    qr.make(fit=True)

    image = qr.make_image(fill_color="black", back_color="white")
    image.save("website_qr.png")
