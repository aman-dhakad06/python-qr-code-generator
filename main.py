from app.qr_generator import generate_qr

def main():
    print("📌 QR Code Generator")

    data = input("Enter URL or text: ")
    filename = input("Enter filename (without extension): ")

    generate_qr(data, filename)

if __name__ == "__main__":
    main()
