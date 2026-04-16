# Bird-Bane: AI-Powered Deterrent System

A distributed AI system designed to deter nuisance birds using a Raspberry Pi "Eye" and a MacBook Air "Brain."

## Features
- **Cat Presence Interlock:** Uses local Find My cache to verify if Boots, Baby, or Omar are outside before triggering.
- **AI Identification:** YOLOv8/OpenVINO processing on MacBook Air to distinguish birds from motion noise.
- **Distributed Audio:** MQTT-triggered hawk calls played via Raspberry Pi Zero 2 W.

## Tech Stack
- **Hardware:** Raspberry Pi Zero 2 W, Arducam IMX219, MacBook Air (Big Sur 11.7.10).
- **Language:** Python 3.11.
- **Communication:** MQTT (Paho).