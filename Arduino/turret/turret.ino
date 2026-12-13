#include "Servo.h"

#define sw_pin  2
#define relay 3
#define fire 5
#define joy_x  0
#define joy_y  1
#define timeset 1
Servo servo_x;
Servo servo_y;

int previous_state = 0;
int state = 0;
int flag = 0;

int x_max = 120;
int x_min = 60;
int loc=x_max;

int yatayAci=90;
int dikeyAci=90;
int serialFlag=0;

int mapx = 90;
int mapy = 90;
//SETUP FUNCTİON

void setup() {
  pinMode(sw_pin, INPUT);
  pinMode(fire, INPUT);
  pinMode(relay, OUTPUT);
  digitalWrite(sw_pin,HIGH);
  digitalWrite(relay,HIGH);
  digitalWrite(fire,LOW);
  attachInterrupt(digitalPinToInterrupt(sw_pin), swr, RISING);

  servo_x.attach(9); 
  servo_y.attach(6);

  yatayAci=90;
  dikeyAci=90;
  Serial.begin(9600);
}


//LOOP FUNCTİON *******************
void loop() {
  
  if(state==0)
  {
    otonom();
  }
  else
  {
    manual();
  }
  

}

void manual()
{
  sys_control();
  int buttonstate = digitalRead(fire);
  if(buttonstate)
    {
      ates();
    }
}

void otonom()
{
  if (Serial.available()) {
    serialFlag=1;
    String gelenVeri = Serial.readStringUntil('\n');
    int gelenYatayAci = gelenVeri.substring(0, gelenVeri.indexOf(",")).toInt();
    int gelenDikeyAci = gelenVeri.substring(gelenVeri.indexOf(",") + 1).toInt();

     mapx = map(gelenYatayAci,0,956,180,0);
     mapy = map(gelenDikeyAci,0,539,0,180);

    if(mapx>yatayAci)
    {
      yatayAci = yatayAci + timeset;
      servo_x.write(yatayAci);
    }
    else if(mapx<yatayAci)
    {
      yatayAci = yatayAci - timeset;
      servo_x.write(yatayAci);
    }
    else if(mapx==yatayAci)
    {
      servo_x.write(yatayAci);
    }

    if(mapy>dikeyAci)
    {
      dikeyAci = dikeyAci + timeset;
      servo_y.write(dikeyAci);
    }
    else if(mapy<dikeyAci)
    {
      dikeyAci = dikeyAci - timeset;
      servo_y.write(dikeyAci);
    }
     else if(mapx==yatayAci)
    {
      servo_y.write(dikeyAci);
    }
    delay(15);
  }

  if (!Serial.available() && serialFlag==0) {

    servo_x.write(loc);
    servo_y.write(90);
    loc = loc-2;
    if(loc==x_min)
    {
      loc=x_max;
    }
    delay(100);
  }
  
}

void sys_control()
{
  int x_read = analogRead(joy_x);
  int y_read = analogRead(joy_y);

  int x_loc = map(x_read,0,1023,0,180);
  int y_loc = map(y_read,0,1023,0,180);

  if(x_loc<60)
    {
      x_loc=60;
    }
  if(x_loc>120)
    {
      x_loc=120;
    }

   if(y_loc<60)
    {
      y_loc=60;
    }
  if(y_loc>120)
    {
      y_loc=120;
    }
  
  servo_x.write(x_loc);
  servo_y.write(y_loc);
}
void swr()
{
  delay(500);
  state = ~state;
  serialFlag=0;
}
void ates()
{
  digitalWrite(relay,LOW);
  delay(100);
  digitalWrite(relay,HIGH);
  delay(100);
}
