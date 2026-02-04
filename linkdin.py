import qrcode
from PIL import Image

qr=qrcode.QRCode(version=1,
                 error_correction=qrcode.constants.ERROR_CORRECT_H,
                 box_size=10,border=4,)
qr.add_data("https://www.linkedin.com/in/swejal-gupta-1a1b43319?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app")
qr.make(fit=True)
img=qr.make_image(fill_color="pink",back_color="blue")
img.save("Linkdin_QR.png")    
