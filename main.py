from QRGEN import create_qr_code

def main():
    print("QR Code Generator")
    choice = input("Would you like to make a QR code to a site? Y/N: ").strip().upper()

    if choice != "Y":
        print("Program ended.")
        return

    website_url = input("Enter the website URL: ").strip()

    if not website_url:
        print("Error: URL cannot be empty.")
        return

    if not website_url.startswith(("http://", "https://")):
        website_url = "https://" + website_url

    create_qr_code(website_url)
    print("Saved scannable PNG image to website_qr.png")

if __name__ == "__main__":
    main()
