import os
import cv2
import numpy as np

print("OpenCV Version:", cv2.__version__)
print("OpenCV Path:", cv2.__file__)
print("Has face:", hasattr(cv2, "face"))


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_PATH = os.path.join(BASE_DIR, "media", "dataset")
TRAINER_PATH = os.path.join(BASE_DIR, "media", "trainer")

os.makedirs(TRAINER_PATH, exist_ok=True)


def train_faces():

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    faces = []
    ids = []

    label_map = {}
    current_label = 0

    for student_id in os.listdir(DATASET_PATH):

        student_folder = os.path.join(DATASET_PATH, student_id)

        if not os.path.isdir(student_folder):
            continue

        label_map[current_label] = student_id

        for image_name in os.listdir(student_folder):

            image_path = os.path.join(student_folder, image_name)

            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

            if image is None:
                continue

            faces.append(image)
            ids.append(current_label)

        current_label += 1

    recognizer.train(faces, np.array(ids))

    recognizer.save(
        os.path.join(TRAINER_PATH, "trainer.yml")
    )

    print("Training completed!")
    print("Students trained:", len(label_map))

    return label_map