const int pinNTC = 34;
const int pinBulb = 26;
const int pinFan = 27;
const float R_1 = 1747.6;
const float R_0 = 8110.0;
const float T_0 = 303.95;
const float B = 6290.35;
void setup() {
  Serial.begin(115200);
  pinMode(pinBulb, OUTPUT);
  pinMode(pinFan, OUTPUT);
}
void loop() {
  long sumaADC = 0;
  int numLecturas = 500;
  for (int i = 0; i < numLecturas; i++) {
    sumaADC += analogRead(pinNTC);
    delay(2);
  }
  float adcPromedio = (float)sumaADC / numLecturas;
  if (adcPromedio == 0) {
      delay(1000);
      return;
    }
  float R_T = R_1 * (4095.0 / adcPromedio - 1.0);
  float tempK = 1.0 / ((1.0 / B) * log(R_T / R_0) + (1.0 / T_0));
  float tempC = tempK - 273.15;
  int bulbState = 0;
  int fanState = 0;
  bulbState = tempC < 30.0;
  digitalWrite(pinBulb, bulbState);
  fanState = tempC > 60.0;
  digitalWrite(pinFan, fanState);
  Serial.print(tempC);
  Serial.print(", ");
  Serial.print(bulbState);
  Serial.print(", ");
  Serial.prinln(fanState);
}