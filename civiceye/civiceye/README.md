# 🚦 Smart Traffic Violation Detection System

An AI-powered traffic monitoring system that detects helmet violations and extracts vehicle license plates using deep learning.

## 🔥 Features
- Real-time detection using YOLOv8
- License plate recognition with EasyOCR
- Automatic violation logging
- Risk score calculation system
- Image storage and preview
- Live dashboard with risk status (LOW/MEDIUM/HIGH)
- REST API integration with Spring Boot

## 🛠 Tech Stack
- Python (YOLOv8, OpenCV, EasyOCR)
- Spring Boot (Java)
- MySQL
- HTML, CSS, JavaScript
- REST APIs

## 🚀 How It Works
1. YOLO detects helmet violations and license plates
2. OCR extracts license number
3. Violation sent to backend
4. Risk score updated
5. Dashboard displays results in real time

## 📸 Sample Output
(Add screenshots here)

---

### 🔧 Future Improvements
- Improve small object detection
- Add violation analytics charts
- Add PDF report generation
- Deploy to cloud (AWS/Render)