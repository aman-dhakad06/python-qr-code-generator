import qrcode
from app.utils import get_output_path

def generate_qr(data, filename):
    qr = qrcode.make(data)
    file_path = get_output_path(filename)

    qr.save(file_path)
    print(f"✅ QR Code saved at: {file_path}")
