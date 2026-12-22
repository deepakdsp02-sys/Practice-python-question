import qrcode

def generate_qr(data, filename):

    qr = qrcode.make(data)

    qr.save(filename)

    print("QR Code Generated Successfully!")

    qr.show()
# Function calling
generate_qr(
    "https://pynative.com/python-basic-exercise-for-beginners/",
    "python practic.png"
)