// sensors_real.ino
#include <DHT.h>

#define DHTPIN 2
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

int vibrationPin = A0; // analog vibration sensor
int pressurePin = A1;  // analog pressure sensor

void setup()
{
     Serial.begin(9600);
     dht.begin();
}

void loop()
{
     float temp = dht.readTemperature();                     // Celsius
     float vib = analogRead(vibrationPin) * (5.0 / 1023.0);  // scale
     float press = analogRead(pressurePin) * (5.0 / 1023.0); // scale

     Serial.print(temp);
     Serial.print(",");
     Serial.print(vib);
     Serial.print(",");
     Serial.println(press);

     delay(2000);
}
