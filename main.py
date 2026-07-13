import qrcode

url = input("Enter URL: ").strip()
filepath = "C:\\Users\\ragul\\OneDrive\\Desktop\\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(filepath)

print("QR Code Generated")