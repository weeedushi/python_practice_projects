import qrcode

#Taking UPI ID as input from the user
upi_id = input("Enter your UPI ID = ").strip()

if "@" not in upi_id:
    print("Invalid UPI ID format.")
    exit()

#upi://pay?pa=UPI_ID&apn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

#Defining the payment URL based on the UPI ID and the payment app
# Creating a common url for all upi- supported apps

upi_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name"

#Create QR codes for each payment app
upi_qr = qrcode.make(upi_url)

#Save the QR code to image file (optional)
upi_qr.save('upi_qr.png')

#Display Qr code- need to install PIL/Pillow Library for that
upi_qr.show()


