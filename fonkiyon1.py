def deneme(yazi):
    print(yazi)
#isim=input("isminizi giriniz")
#deneme(isim)
def usbul(taban,us):
    global sonuc
    sonuc=taban**us
    print(sonuc)
taban=int(input("tabanı giriniz"))
us=int(input("üssü giriniz"))
usbul(taban,us)
print(f"{taban} nin {us} kuvveti {sonuc} dir")

print(pow(4,4))
