import serial
import time

ser = serial.Serial('COM3', 9600)  # Seri port ayarları
yatay_aci = 90  # Yatay servo başlangıç açısı
dikey_aci = 90  # Dikey servo başlangıç açısı
hareket_adimi = 5  # Servo hareket adımı (derece)

while True:
    key = input()
    if key == "w":
        while True:
            ser.write("w\n".encode())
            time.sleep(0.1)
    elif key == "s":
        dikey_aci -= hareket_adimi
        if dikey_aci < 0:
            dikey_aci = 0
    elif key == "a":
        yatay_aci += hareket_adimi
        if yatay_aci > 180:
            yatay_aci = 180
    elif key == "d":
        yatay_aci -= hareket_adimi
        if yatay_aci < 0:
            yatay_aci = 0
    else:
        continue

    # Servo değerlerini seri porta gönderme
    ser.write(f"{yatay_aci},{dikey_aci}\n".encode())
    print(f"Servolara gönderilen değerler: Yatay: {yatay_aci}, Dikey: {dikey_aci}")

    # Gecikme ekleme (servo hareketinin gözlemlenebilmesi için)
    time.sleep(0.1)

