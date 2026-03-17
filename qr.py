import qrcode


qr=qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=10,border=4)
data="wifi:WPA;S:Dhanush;T:WPA;P:12345678"
qr.add_data(data)
qr.make(fit=True)
image=qr.make_image(fill_color="red",back_color="yellow")
image.save("wifi.png")
print("QR Code generated successfully as wifi.png!")