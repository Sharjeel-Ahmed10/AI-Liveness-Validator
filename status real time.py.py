import cv2
import time

# 1. AI Models Load Karein
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

# 2. Camera On Karein (cap define ho gaya)
cap = cv2.VideoCapture(0)

# 3. Variables Set Karein
blink_count = 0
eye_open = True
last_blink_time = time.time()
status_text = "Status: Real Human"
status_color = (0, 255, 0) # Green Color

print("Project Chal Raha Hai... Band karne ke liye 'q' dabayein.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Tasveer ko Gray (B&W) karna taake computer tez kaam kare
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Chehra dhoondna
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        # Chehre par Blue box
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        # ROI (Region of Interest): Sirf chehre ka UPAR wala aadha hissa (h/2)
        # Is se Naak detect nahi hogi
        roi_gray = gray[y : y + int(h/1.8), x : x + w]
        roi_color = frame[y : y + int(h/1.8), x : x + w]

        # Aankhein dhoondna (Sensitivity 25 rakhi hai taake ghalti na ho)
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 25)

        # --- BLINK LOGIC ---
        if len(eyes) == 0:
            if eye_open:
                blink_count += 1
                eye_open = False
                last_blink_time = time.time() # Timer reset
                status_text = "Status: Real Human"
                status_color = (0, 255, 0)
        else:
            eye_open = True
            for (ex, ey, ew, eh) in eyes:
                # Aankhon par Green box
                cv2.rectangle(roi_color, (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)

        # --- DEEPFAKE TIMER LOGIC ---
        waqt_guzra = time.time() - last_blink_time
        
        # Agar 10 second tak koi blink nahi hua
        if waqt_guzra > 10:
            status_text = "WARNING: POSSIBLE DEEPFAKE!"
            status_color = (0, 0, 255) # Red Color

        # Screen par information likhna
        cv2.putText(frame, f"Blinks: {blink_count}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.putText(frame, status_text, (30, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, status_color, 2)
        cv2.putText(frame, f"No Blink for: {int(waqt_guzra)}s", (30, 140), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)

    # Result dikhana
    cv2.imshow('Mera Deepfake Detector', frame)

    # 'q' dabane par program band
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
