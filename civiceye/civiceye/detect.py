import cv2
import time
import requests
import easyocr
from ultralytics import YOLO
from yt_dlp import YoutubeDL
import re
import os

# 🔥 Setup project directory properly
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PLATES_DIR = os.path.join(BASE_DIR, "plates")
os.makedirs(PLATES_DIR, exist_ok=True)

# 🔥 YouTube URL
url = "https://www.youtube.com/watch?v=6_EZPZ2dbG0"

ydl_opts = {"format": "best", "quiet": True}

with YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)
    video_url = info["url"]

cap = cv2.VideoCapture(video_url)

# 🔥 Load YOLO model
model = YOLO("traffic_model.pt")
print("Model classes:", model.names)

reader = easyocr.Reader(['en'])

print("🚦 AI Traffic Detection Started... Press ESC to exit.")

last_sent_time = 0
cooldown = 10

# 🔥 Memory variables
last_violation_time = 0
last_plate_crop = None

# 🔎 Backend test
print("🔎 Testing backend connection...")
try:
    response = requests.post(
        "http://127.0.0.1:8080/violations",
        json={"licenseNumber": "TNDEBUG9999", "type": "NO_HELMET"}
    )
    print("Backend Status:", response.status_code)
except Exception as e:
    print("Backend Error:", e)


while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 🔥 Enhance frame for better detection
    frame = cv2.detailEnhance(frame, sigma_s=10, sigma_r=0.15)

    # 🔥 FULL FRAME DETECTION (Important Fix)
    results = model(frame, conf=0.40, imgsz=1600, verbose=False)

    violation_boxes = []
    plate_boxes = []

    for result in results:
        for box in result.boxes:
            cls = int(box.cls[0])
            name = model.names[cls].lower()

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            if name == "without_helmet":
                violation_boxes.append((x1, y1, x2, y2))
                color = (0, 0, 255)  # RED

            elif name == "license_plate":
                plate_boxes.append((x1, y1, x2, y2))
                color = (255, 0, 0)  # BLUE
                print("🔥 PLATE DETECTED")

            else:
                color = (0, 255, 0)

            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, name, (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    print("Violations:", len(violation_boxes),
          "Plates:", len(plate_boxes))

    current_time = time.time()

    # 🔥 Remember violation
    if len(violation_boxes) > 0:
        last_violation_time = current_time

    # 🔥 Remember plate
    if len(plate_boxes) > 0:
        px1, py1, px2, py2 = plate_boxes[0]
        last_plate_crop = frame[py1:py2, px1:px2]

    # 🔥 Time-window matching (3 seconds)
    if (current_time - last_violation_time < 3) and last_plate_crop is not None:

        gray = cv2.cvtColor(last_plate_crop, cv2.COLOR_BGR2GRAY)
        ocr_result = reader.readtext(gray)

        if ocr_result:
            raw_plate = ocr_result[0][1].strip()
            plate_number = re.sub(r'[^A-Z0-9]', '', raw_plate.upper())

            print("🚨 MATCHED Plate:", plate_number)

            if len(plate_number) >= 8:

                timestamp = int(current_time)
                image_filename = f"{plate_number}_{timestamp}.jpg"
                image_path = os.path.join(PLATES_DIR, image_filename)

                cv2.imwrite(image_path, last_plate_crop)
                print("📸 SAVED:", image_path)

                if current_time - last_sent_time > cooldown:
                    try:
                        response = requests.post(
                            "http://127.0.0.1:8080/violations",
                            json={
                                "licenseNumber": plate_number,
                                "type": "NO_HELMET",
                                "imagePath": image_filename
                            }
                        )
                        print("✅ Sent:", response.status_code)
                    except Exception as e:
                        print("❌ Backend Error:", e)

                    last_sent_time = current_time

                # Reset memory
                last_plate_crop = None
                last_violation_time = 0

    cv2.imshow("Smart Traffic AI", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()