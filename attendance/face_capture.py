import cv2
import os


def capture_student_faces(student_id):

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    dataset_path = os.path.join(
        BASE_DIR,
        "media",
        "dataset",
        student_id
    )

    os.makedirs(dataset_path, exist_ok=True)
    print("Dataset path:", os.path.abspath(dataset_path))
    

    cascade_path = os.path.join(
        "attendance",
        "haarcascade",
        "haarcascade_frontalface_default.xml"
    )

    face_detector = cv2.CascadeClassifier(cascade_path)

    camera = cv2.VideoCapture(0)

    count = 0

    while True:

        ret, frame = camera.read()

        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )
        print("Faces detected:", len(faces))

        for (x, y, w, h) in faces:
            print("Face detected!")

            count += 1

            face = gray[y:y+h, x:x+w]

            filename = os.path.join(
                dataset_path,
                f"{count}.jpg"
            )

            success = cv2.imwrite(filename, face)
            print("Saving:", filename, "Success:", success)

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Images: {count}/100",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )
            

        cv2.imshow("Capture Face", frame)

        if cv2.waitKey(1) == 13 or count >= 100:
            break

    camera.release()
    cv2.destroyAllWindows()