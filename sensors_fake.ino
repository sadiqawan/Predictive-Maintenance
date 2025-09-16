// sensors_fake.ino
// Fake Arduino code (sends random values over Serial)
void setup() {
  Serial.begin(9600);
}

void loop() {
  float temp = random(400, 900) / 10.0;    // 40-90
  float vib = random(1, 50) / 10.0;        // 0.1-5.0
  float press = random(20, 100) / 10.0;    // 2.0-10.0

  Serial.print(temp);
  Serial.print(",");
  Serial.print(vib);
  Serial.print(",");
  Serial.println(press);

  delay(2000);
}
