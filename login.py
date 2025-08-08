

data ="Hello,world"
qr = qrcode.Qrcode(
      version=1,
      error_correction=qrcode.copnstants.ERRROR_CORRECT_L,
      box_size=10,
      border=4,
)
qr.add_date(date)
qr.make(fit=True)

img=qr.make(fill_color="black",back_color="white")
img.saver("qrcode.png")
