# 🏠 Smart Home Energy Monitoring System

## 📌 Overview

The **Smart Home Energy Monitoring System** is an IoT-based project designed to monitor and analyze household electricity consumption in real time. The system collects voltage and current readings, calculates power consumption and energy usage, estimates electricity costs, generates alerts for abnormal usage, and visualizes data through a cloud dashboard.

This project demonstrates key concepts of **IoT, Embedded Systems, Cloud Integration, Data Analytics, and Energy Management** and can be implemented using real hardware (ESP32 + Sensors) or through a Python-based simulation.

---

# 🎯 Problem Statement

Many households receive high electricity bills without understanding:

* Which appliances consume the most power
* How much energy is used daily
* When peak consumption occurs
* How to reduce electricity waste

Traditional energy meters only display total consumption and do not provide real-time analytics or alerts.

This project addresses these challenges by providing:

* Real-time energy monitoring
* Power consumption analytics
* Electricity cost estimation
* Cloud-based visualization
* Alert notifications
* Historical energy reports

---

# 🧩 Components Used

## Hardware Components

| Component             | Purpose              |
| --------------------- | -------------------- |
| ESP32                 | Main microcontroller |
| ACS712 Current Sensor | Current measurement  |
| Voltage Sensor Module | Voltage measurement  |
| Relay Module          | Appliance control    |
| OLED/LCD Display      | Local monitoring     |
| LEDs                  | Status indication    |
| Buzzer                | Alert generation     |
| Power Supply          | System power         |

---

## Software Components

| Software    | Purpose                     |
| ----------- | --------------------------- |
| Arduino IDE | ESP32 programming           |
| Python      | Simulation and analytics    |
| ThingSpeak  | Cloud dashboard             |
| Blynk       | Mobile dashboard (optional) |
| Pandas      | Data logging                |
| ReportLab   | PDF report generation       |
| GitHub      | Version control             |

---

# 🏗️ System Architecture

```text
Voltage Sensor
       +
ACS712 Current Sensor
       +
Appliance Status
             │
             ▼
          ESP32
             │
             ▼
      Data Processing
             │
             ▼
      Power Calculation
             │
             ▼
     Energy Calculation
             │
             ▼
      Cost Estimation
             │
             ▼
      Alert Generation
             │
             ▼
     ThingSpeak Dashboard
             │
             ▼
     CSV & PDF Reports
```

---

# ✨ Features

### Energy Monitoring

* Real-time voltage monitoring
* Real-time current monitoring
* Power consumption tracking
* Energy usage calculation

### Cost Estimation

* Electricity bill prediction
* Dynamic tariff support

### Alert System

* High power usage detection
* Consumption threshold alerts
* Visual and cloud notifications

### Dashboard

* Live voltage display
* Live current display
* Power analytics
* Energy trend charts
* Cost estimation panel

### Reporting

* CSV logging
* PDF report generation
* Historical data storage

### Deployment Options

* ESP32 hardware implementation
* Python simulation implementation

---

# ⚙️ Setup

## Clone Repository

```bash
git clone https://github.com/ShrutiBachal/Smart-Home-Energy-Monitoring-System.git
```

```bash
cd Smart-Home-Energy-Monitoring-System
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure ThingSpeak

Open:

```python
python_simulation/config.py
```

Add:

```python
THINGSPEAK_API_KEY = "YOUR_API_KEY"
```

---

# ▶️ Execution

Run the simulation:

```bash
python main.py
```

Expected output:

```text
SMART ENERGY MONITOR

Voltage : 230.45V
Current : 2.65A
Power   : 610.69W
Energy  : 0.004521kWh
Cost    : ₹0.04
Status  : Normal
```

---

# ☁️ Dashboard

## ThingSpeak Fields

| Field   | Parameter    |
| ------- | ------------ |
| Field 1 | Voltage      |
| Field 2 | Current      |
| Field 3 | Power        |
| Field 4 | Energy       |
| Field 5 | Cost         |
| Field 6 | Alert Status |

---

## Dashboard Widgets

### Gauges

* Voltage
* Current
* Power

### Charts

* Energy Trend
* Daily Consumption
* Monthly Consumption

### Panels

* Estimated Cost
* Alert Status

---

# 📊 Sample Output

## CSV Log

```csv
Timestamp,Voltage,Current,Power,EnergyUsed,EstimatedCost,AlertStatus
2026-06-14 10:00:01,230.5,2.1,484.05,0.00067,0.01,Normal
2026-06-14 10:00:06,231.2,4.5,1040.4,0.00211,0.02,Normal
2026-06-14 10:00:11,229.8,7.2,1654.56,0.00440,0.04,Alert
```

---

## PDF Report

Generated automatically:

```text
Energy Consumption Report

Timestamp
Voltage
Current
Power
Energy Used
Estimated Cost
Alert Status
```

---

# 📸 Screenshots

## Project Folder Structure

```
images/project_folder.png
```

---

## Circuit Diagram

```
circuit_diagram/circuit.png
```

---

## Wokwi Simulation

```
circuit_diagram/wokwi_screenshot.png
```

---

## Serial Monitor Output

```
images/serial_output.png
```

---

## ThingSpeak Dashboard

```
images/dashboard_preview.png
```

---

## Energy Consumption Charts

```
images/energy_chart.png
```

---

## CSV Log File

```
images/csv_log.png
```

---

## PDF Report

```
images/pdf_report.png
```

---

# 📁 Project Structure

```text
Smart-Home-Energy-Monitoring-System/
│
├── arduino_code/
├── python_simulation/
├── dashboard/
├── data/
├── outputs/
├── images/
├── circuit_diagram/
├── reports/
├── docs/
├── README.md
├── requirements.txt
└── main.py
```

---

# 🚀 Future Improvements

### Smart Plug Integration

Monitor appliance-wise energy consumption.

### Mobile App

Create Android/iOS application.

### MQTT Support

Implement MQTT-based communication.

### Node-RED Integration

Build advanced dashboards and workflows.

### AI-Based Energy Prediction

Predict future electricity consumption using machine learning.

### Appliance Classification

Identify appliance types from power signatures.

### Solar Energy Integration

Track solar generation and consumption.

### Automated Load Control

Switch off appliances automatically during high consumption periods.

### Smart Home Integration

Connect with Google Assistant and Alexa.

---

# 🎓 Learning Outcomes

This project demonstrates:

* IoT System Design
* ESP32 Programming
* Sensor Interfacing
* Cloud Dashboard Development
* Energy Analytics
* Cost Estimation
* Report Generation
* Data Logging
* GitHub Project Management

---

⭐ If you found this project useful, consider giving it a star on GitHub.
