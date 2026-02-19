import cv2
import mediapipe as mp

# Inisialisasi MediaPipe Pose
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_draw = mp.solutions.drawing_utils

# Kamera
cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    # Konversi ke RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = pose.process(img_rgb)

    if results.pose_landmarks:
        mp_draw.draw_landmarks(
            img,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        # Ambil landmark
        lm = results.pose_landmarks.landmark

        # Tangan kanan
        right_shoulder = lm[mp_pose.PoseLandmark.RIGHT_SHOULDER]
        right_wrist = lm[mp_pose.PoseLandmark.RIGHT_WRIST]

        # Tangan kiri
        left_shoulder = lm[mp_pose.PoseLandmark.LEFT_SHOULDER]
        left_wrist = lm[mp_pose.PoseLandmark.LEFT_WRIST]

        status = "TIDAK MENGANGKAT TANGAN"

        # Cek tangan kanan
        if right_wrist.y < right_shoulder.y:
            status = "TANGAN KANAN TERANGKAT"

        # Cek tangan kiri
        if left_wrist.y < left_shoulder.y:
            status = "TANGAN KIRI TERANGKAT"

        # Tampilkan teks
        cv2.putText(
            img,
            status,
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow("Deteksi Angkat Tangan", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()