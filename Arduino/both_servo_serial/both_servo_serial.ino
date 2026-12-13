#include <Servo.h>

Servo servo_yatay;
Servo servo_dikey;

void setup() {
  Serial.begin(9600);
  servo_yatay.attach(6); // Pin numaralarını kontrol edin.
  servo_dikey.attach(9); // Pin numaralarını kontrol edin.
}

void loop() {
  if (Serial.available()) {
    String gelenVeri = Serial.readStringUntil('\n');
    int yatayAci = gelenVeri.substring(0, gelenVeri.indexOf(",")).toInt();
    int dikeyAci = gelenVeri.substring(gelenVeri.indexOf(",") + 1).toInt();

    Serial.print("yatay :");
    Serial.println(yatayAci);
     Serial.print("dikey :");
    Serial.println(dikeyAci);
    servo_yatay.write(yatayAci);
    servo_dikey.write(dikeyAci);
  }
}
