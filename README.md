# 🔧 VIBON Project – Mass-Spring System Analysis Using SONAR  
### **Calibration, Hooke’s Law, Oscillations & Damping Coefficient Extraction**

## 📘 Overview
This project implements a full experimental and computational study of a **Mass–Spring System (MSS)** using an **ultrasonic SONAR sensor (HC-SR04)**.  
The work includes calibration of the sonar, speed of sound estimation, verification of Hooke’s Law, oscillation analysis, and damping coefficient extraction.

## 👥 Authors
- **Henrique Teixeira - 1200883**
   - ***Master’s Degree in Critical Computing Systems Engineering***
   - ***Bachelor's Degree in Electrical and Computer Engineering*** 

📧 Email: [henriqueteixeira227@gmail.com]  
🔗 LinkedIn: [https://www.linkedin.com/in/henrique-teixeira-032562261](https://www.linkedin.com/in/henrique-teixeira-032562261)

- Mariana Morgado – 1201271  
- Anita Catarino – 1201097  

**Instituto Superior de Engenharia do Porto (ISEP), Portugal**  

## 🌼 Project Description
This system measures the position of a vertically oscillating plate using a SONAR sensor.  
From this, the project calibrates the sensor, verifies Hooke’s Law, extracts physical parameters, and analyses oscillatory behavior with damping.

## 🧠 Technical Details
### Hardware
- Arduino UNO  
- HC-SR04 ultrasonic sensor  
- LCD 20×4 I2C  
- Breadboard + wiring  
- Spring & masses  

### Software
- Arduino IDE  
- Python (NumPy, Matplotlib, PySerial)  
- Excel  
- LaTeX (`Report.pdf`) 

## 🚀 How to Run

### Requirements
```bash
pip install numpy matplotlib pyserial
```

### 1. Upload Arduino Firmware
Upload `ARDUINO.ino` using Arduino IDE.

### 2. Collect Data
```bash
python python_receber_dados.py
```

### 3. Process Oscillations
Zero-crossings:
```bash
python process_zeros.py
```
Damping coefficient:
```bash
python amortecimento.py
```

### 4. Calibration & Hooke’s Law
```bash
python cal...ks.py
```

## 📊 Results & Observations
- Speed of sound ≈ 350 m/s  
- Spring constant k ≈ 4.3 N/m  
- Oscillation periods & damping coefficient calculated accurately  

## 🧩 Learning Outcomes
- Embedded programming  
- Python scientific computing  
- Signal processing  
- Regression analysis  
- Experimental physics  

## 🏁 Conclusion
The project successfully integrates electronics and software for studying a damped mass–spring system using SONAR.
