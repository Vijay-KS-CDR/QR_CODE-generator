import qrcode
url=input("Enter url or text: ")
img=qrcode.make(url)
img.save("phonenumber.png")
print("Done✅")