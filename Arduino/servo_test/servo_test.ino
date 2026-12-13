#include <Servo.h>

Servo servo_yatay;
Servo servo_dikey;

void setup() {
  Serial.begin(9600);
  servo_yatay.attach(6); // Pin numaralarını kontrol edin.
  servo_dikey.attach(9); // Pin numaralarını kontrol edin.
  servo_yatay.write(90);
  servo_dikey.write(90);
  
}

void loop() {

}
