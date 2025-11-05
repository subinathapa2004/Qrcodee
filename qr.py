import qrcode


data = "https://www.example.com"  

qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)
qr.add_data(data)
qr.make(fit=True)


img = qr.make_image(fill='black', back_color='white')
img.save("my_qr_code.png")

print("QR Code successfully created!")
