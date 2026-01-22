import qrcode

def generate_contact_qr(name, phone, file_name="contact_qr.png"):
    # vCard format
    vcard_data = f"""BEGIN:VCARD
VERSION:3.0
FN:{name}
TEL;TYPE=CELL:{phone}
END:VCARD
"""

    # Create QR code
    qr = qrcode.QRCode(
        version=3,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    qr.add_data(vcard_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(file_name)

    print(f"QR Code generated successfully: {file_name}")


# ---- User Input ----
name = input("Enter Name: ")
phone = input("Enter Phone Number: ")

generate_contact_qr(name, phone)
