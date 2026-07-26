import os
import cv2
from django.conf import settings
from .models import Student

import time



BASE_DIR = settings.BASE_DIR

def recognize_face():
    print("=" * 50)
    print("recognize_face() started")
    print("Time:", time.time())
    
def recognize_face():

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    trainer_path = os.path.join(
        BASE_DIR,
        "media",
        "trainer",
        "trainer.yml"
    )

    recognizer.read(trainer_path)

    detector = cv2.CascadeClassifier(
        os.path.join(
            BASE_DIR,
            "attendance",
            "haarcascade",
            "haarcascade_frontalface_default.xml"
        )
    )

    dataset_path = os.path.join(BASE_DIR, "media", "dataset")
    student_ids = sorted(os.listdir(dataset_path))

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Cannot open camera")
        return None

    CONFIDENCE_THRESHOLD = 65

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            label, confidence = recognizer.predict(gray[y:y+h, x:x+w])

            recognized = False
            name = "Unknown Person"

            if label < len(student_ids):

                student_id = student_ids[label]

                try:
                    student = Student.objects.get(student_id=student_id)

                    if confidence < CONFIDENCE_THRESHOLD:
                        recognized = True
                        name = student.name

                except Student.DoesNotExist:
                    pass

            if recognized:

                confidence_percent = round(100 - confidence)

                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

                cv2.putText(
                    frame,
                    name,
                    (x, y-35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,255,0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Confidence: {confidence_percent}%",
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255,255,0),
                    2
                )

                cv2.imshow("AI Attendance", frame)
                cv2.waitKey(1500)

                cap.release()
                cv2.destroyAllWindows()
                cv2.waitKey(1)

                print("Camera closed")

                return student.student_id

            else:

                cv2.rectangle(frame, (x, y), (x+w, y+h), (0,0,255), 2)

                cv2.putText(
                    frame,
                    "Unknown Person",
                    (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0,0,255),
                    2
                )
        cv2.imshow("AI Attendance", frame)

        # If the user clicks the X button
        if cv2.getWindowProperty("AI Attendance", cv2.WND_PROP_VISIBLE) < 1:
            break

        # If the user presses Esc
        key = cv2.waitKey(1) & 0xFF
        if key == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

    return None