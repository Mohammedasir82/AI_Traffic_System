# 🚦 Smart Traffic Violation Detection System

An AI-powered full-stack traffic monitoring system that detects helmet violations and extracts vehicle license plates using YOLOv8 and OCR. Violations are stored in a Spring Boot backend with MySQL, and displayed on a real-time dashboard.

---

# 🏗️ System Architecture

Camera / Video  
↓  
YOLOv8 (Helmet + License Plate Detection)  
↓  
EasyOCR (Text Extraction)  
↓  
Spring Boot REST API  
↓  
MySQL Database  
↓  
Live Web Dashboard  

---

# 🖥️ System Requirements

- Python 3.10+
- Java 17+
- Maven
- MySQL 8+
- Git

---

# 📂 Project Structure

```
AI-Traffic-System/
 ├── detect.py
 ├── traffic_model.pt
 ├── plates/
 ├── src/
 │    ├── main/java/com.civiceye/
 │    │    ├── config/
 │    │    ├── controller/
 │    │    ├── model/
 │    │    ├── repository/
 │    │    ├── service/
 │    │    └── CiviceyeApplication.java
 │    ├── resources/
 │    │    ├── static/dashboard.html
 │    │    └── application.properties
 ├── pom.xml
 ├── README.md
 └── .gitignore
```

---

# 🗄️ DATABASE SETUP (MySQL)

## Step 1 — Create Database

```sql
CREATE DATABASE civiceye;
```

---

## Step 2 — Configure Spring Boot

Open:

```
src/main/resources/application.properties
```

Add:

```
spring.datasource.url=jdbc:mysql://localhost:3306/civiceye
spring.datasource.username=root
spring.datasource.password=yourpassword

spring.jpa.hibernate.ddl-auto=update
spring.jpa.show-sql=true
spring.jpa.database-platform=org.hibernate.dialect.MySQL8Dialect
```

---

# ☕ JAVA BACKEND SETUP (Spring Boot)

## Step 1 — Run Backend

In project root:

```bash
mvn spring-boot:run
```

Backend runs at:

```
http://localhost:8080
```

---

## Step 2 — Test API

Open browser:

```
http://localhost:8080/violations
```

You should see JSON output.

---

## Step 3 — Image Serving (WebConfig)

File:

```
src/main/java/com/civiceye/config/WebConfig.java
```

```java
@Configuration
public class WebConfig implements WebMvcConfigurer {

    @Override
    public void addResourceHandlers(ResourceHandlerRegistry registry) {
        registry.addResourceHandler("/plates/**")
                .addResourceLocations("file:plates/");
    }
}
```

Restart backend after adding.

Test:

```
http://localhost:8080/plates/your_image.jpg
```

---

# 🧠 AI DETECTION SETUP (Python)

## Step 1 — Install Dependencies

```bash
pip install ultralytics opencv-python easyocr requests yt-dlp
```

---

## Step 2 — Run Detection

```bash
python detect.py
```

This will:
- Detect helmet violations
- Detect license plates
- Extract plate number
- Save plate image
- Send violation to backend
- Update risk score

---

# 📦 DATASET DOWNLOAD PROCESS

## Option 1 — Kaggle

Install Kaggle:

```bash
pip install kaggle
```

Download dataset:

```bash
kaggle datasets download -d andrewmvd/indian-license-plate-data
```

Unzip dataset.

---

## Option 2 — Roboflow

1. Create project on roboflow.com  
2. Upload images  
3. Label:
   - license_plate
   - without_helmet  
4. Export in YOLOv8 format  

---

# 🏷️ DATASET STRUCTURE

```
dataset/
 ├── train/
 │    ├── images/
 │    ├── labels/
 ├── valid/
 │    ├── images/
 │    ├── labels/
 └── data.yaml
```

---

## data.yaml Example

```
train: dataset/train/images
val: dataset/valid/images

nc: 2
names: ["license_plate", "without_helmet"]
```

---

# 🤖 MODEL TRAINING

If initial training was only 1 epoch, retrain properly.

Recommended:

```bash
yolo detect train data=data.yaml model=yolov8n.pt epochs=100 imgsz=960
```

Minimum 100 epochs for proper detection.

After training:

```
runs/detect/train/weights/best.pt
```

Rename to:

```
traffic_model.pt
```

Replace old model file.

---

# 📊 Risk Scoring System

Each violation increases risk score.

Example logic:

- First violation → +30
- Score < 20 → LOW
- Score < 50 → MEDIUM
- Score ≥ 50 → HIGH

---

# 🌐 Dashboard

Open:

```
http://localhost:8080/dashboard.html
```

Features:

- Driver ID
- License number
- Risk score
- Status indicator
- Plate image preview
- Auto-refresh every 3 seconds

---

# 🔄 Full System Flow

1. YOLO detects violation
2. OCR extracts license number
3. Image saved in plates folder
4. REST API sends data to backend
5. Database updated
6. Risk score calculated
7. Dashboard displays results

---

# 🚀 Future Improvements

- Deploy to AWS / Render
- Add violation analytics charts
- Improve small object detection
- Add PDF violation reports
- Deploy model as API service

---

# 👨‍💻 Author

Developed by: Your Name  
AI + Full Stack Final Year Project
