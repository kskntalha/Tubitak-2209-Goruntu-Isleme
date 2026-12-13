import serial

ser = serial.Serial('COM3', 9600)

while True:
  aci_degerleri = input("Yatay ve dikey acilari virgülle ayirarak10 giriniz (örneğin: 40,60): ")
  yatay_aci, dikey_aci = aci_degerleri.split(",")
  
  ser.write(f"{yatay_aci},{dikey_aci}\n".encode())
  print(f"Servolara gönderilen değerler: Yatay: {yatay_aci}, Dikey: {dikey_aci}")