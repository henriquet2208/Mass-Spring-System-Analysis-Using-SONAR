#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Set up the I2C display
LiquidCrystal_I2C lcd(0x27, 20, 4);

// Set up the LM335 temperature sensor
const int sensorPin = A0; 
float sensorValue;
float voltageOut;

float temperatureC;
float temperatureK;

float distance;
float duration_ms;

int i = 1;

const int temperature_var = 272.15;

const int TRIG_PIN = 2;
const int ECHO_PIN = 3;

void setup() {
  // Initialize the I2C display
  lcd.init();
  lcd.backlight();

   Serial.begin(9600);         //Inicia o Monitor Serial
    
  pinMode(3, OUTPUT);         //Define o pino como saída
  digitalWrite(3, LOW);
  
  pinMode( TRIG_PIN, OUTPUT );
  pinMode (ECHO_PIN, INPUT );
  // Set the analog input pin for the LM335
  pinMode(A0, INPUT);
}

float getTemperatureC() {
  // Read the analog input from the LM335
  sensorValue = analogRead(sensorPin);
  voltageOut = (sensorValue * 5000) / 1024;
  
  //calcular a temperatura para LM335
  temperatureK = voltageOut / 10;
  temperatureC = temperatureK - 273.15;
  return temperatureC;
}

int distancias()
{
    // Send a pulse to the trig pin
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  // Measure the duration of the pulse on the echo pin
  unsigned long duration = pulseIn(ECHO_PIN, HIGH);

  // Calculate the distance based on the duration of the pulse
  distance = (duration / 2) / 29.1;
  duration_ms = duration / 1000.0;
 // Move the cursor to the second line of the display

  return distance;
  return duration_ms;
}

int temperatura()
{
  float temperatureC = getTemperatureC();         // Read the temperature in degrees Celsius from the LM335
  return temperatureC;
}

void normal()
{
    lcd.clear();
    lcd.setCursor(3, 0); 
    temperatura();
    lcd.print("Temp_C: ");
    lcd.print(temperatureC);
    lcd.print(" C");
    lcd.setCursor(5, 1);
    lcd.print("Measure ");
    lcd.print(i);
    lcd.print(":");
    delay(5000);
    lcd.setCursor(1, 2);
    distancias();
    lcd.print("Distance: ");
    lcd.print(distance);
    lcd.print(" cm");
    lcd.setCursor(1, 3);
    lcd.print("Echo time: ");
    lcd.print(duration_ms);
    lcd.print(" ms"); 
        //ENVIA DADOS PARA SPYDER - DISTANCIA
        Serial.print(distance);      // Envia a string para a porta serial
        Serial.print("  ");
        //ENVIA DADOS PARA SPYDER - ECHO TIME
        Serial.println(duration_ms);      // Envia a string para a porta serial
        delay(1000);                  // Aguarda alguns segundos antes de enviar a próxima mensagem
    delay(2000);
    i ++;

    //LINHAS 2, 3 E 4 EM BRANCO
    lcd.setCursor(0, 1);                // move o cursor para o início da segunda linha
    for (int i = 0; i < 20; i++)       
     {
      lcd.print(" ");                   // escreve um espaço em branco até o final da linha
     }
    lcd.setCursor(0, 2);                // move o cursor para o início da segunda linha
    for (int i = 0; i < 20; i++)        
     {
      lcd.print(" ");                   // escreve um espaço em branco até o final da linha
     }

    lcd.setCursor(0, 3);                // move o cursor para o início da segunda linha
    for (int i = 0; i < 20; i++)      
     {
      lcd.print(" ");                   // escreve um espaço em branco até o final da linha
     }
    lcd.setCursor(5, 1);  // move o cursor para o início da segunda linha novamente
}

void display()
{
  temperatura();
  distancias();
  static float previousTemperature = temperatureC;

  lcd.clear();

   while(i < 11)
  {
    temperatura();
      // If the temperature difference is greater than the threshold, display the new temperature and the word "RECALIBRATE"
    if ((abs(temperatureC - previousTemperature) > 1 )||(abs(temperatureC - previousTemperature) < -1 )) 
    {  // Clear the display
      
      lcd.clear();
      lcd.setCursor(3, 0);  // Set the cursor to the first column of the first row
      temperatura();
      lcd.print("Temp_C: ");
      lcd.print(temperatureC);
      lcd.print(" C");
      lcd.setCursor(4, 2);  // Set the cursor to the first column of the second row
      lcd.print("RECALIBRATION");
      previousTemperature = temperatureC;  // Update the previous temperature
      delay(5000);

      i = 1;
      display();
    }
    else
    {
      normal();
    }

  }
    lcd.clear();
    lcd.setCursor(5, 1);
    lcd.print("CALIBRATION");
    lcd.setCursor(6, 2);
    lcd.print("CONCLUDED :)");
      delay(30000);
}

void loop() 
{
    int cmd = 69;
  
  cmd = Serial.read();        //Realiza a leitura do serial
  if (cmd == 'l') {           //Se o comando for "l", liga o led
    digitalWrite(3, HIGH); 
  }
  else if (cmd == 'd') {      //Se o comando for "d", desliga o led
    digitalWrite(3, LOW);
  }// Aguarda 1 segundo antes de enviar o próximo valor

  
  display();
    // Delay to avoid overwhelming the LCD display
  delay(1000);
}