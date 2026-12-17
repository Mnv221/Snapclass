import dlib
import numpy as np
import face_recognition_models
from sklearn.svm import SVC
import streamlit as st
from PIL import Image, ImageEnhance

from src.database.db import get_all_students


FACE_MATCH_THRESHOLD = 0.45


@st.cache_resource
def load_dlib_models():
    detector = dlib.get_frontal_face_detector()
    shape_predictor = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )
    face_recognition = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )
    return detector, shape_predictor, face_recognition


def get_face_embeddings(image_np):
    detector, shape_predictor, face_recognition = load_dlib_models()
    image = np.ascontiguousarray(image_np, dtype=np.uint8)
    faces = detector(image, 1)

    # Retry missed faces with a brighter, higher-contrast copy. Keep the
    # original image for landmarks and embeddings so the saved data stays consistent.
    if not faces:
        detection_image = Image.fromarray(image)
        detection_image = ImageEnhance.Brightness(detection_image).enhance(1.35)
        detection_image = ImageEnhance.Contrast(detection_image).enhance(1.35)
        detection_image = np.ascontiguousarray(np.asarray(detection_image))
        faces = detector(detection_image, 2)

    encodings = []
    for face in faces:
        shape = shape_predictor(image, face)
        descriptor = face_recognition.compute_face_descriptor(image, shape, 1)
        encodings.append(np.asarray(descriptor))
    return encodings


@st.cache_resource
def get_trained_model():
    X = []
    y = []
    for student in get_all_students() or []:
        embedding = student.get('face_embedding')
        student_id = student.get('student_id')
        if embedding is not None and student_id is not None:
            X.append(np.asarray(embedding, dtype=float))
            y.append(student_id)

    if not X:
        return None

    labels = set(y)
    classifier = None
    if len(labels) >= 2:
        classifier = SVC(
            kernel='linear', probability=True, class_weight='balanced'
        )
        try:
            classifier.fit(X, y)
        except ValueError:
            return None

    return {'clf': classifier, 'X': X, 'y': y}


def train_classifier():
    st.cache_resource.clear()
    return get_trained_model() is not None


def predict_attendance(class_image_np):
    encodings = get_face_embeddings(class_image_np)
    detected_students = {}
    model_data = get_trained_model()

    if not model_data or not encodings:
        return detected_students, [], len(encodings)

    classifier = model_data['clf']
    X_train = model_data['X']
    y_train = model_data['y']
    all_student_ids = sorted(set(y_train), key=str)

    for encoding in encodings:
        predicted_id = (
            classifier.predict([encoding])[0]
            if classifier is not None
            else all_student_ids[0]
        )
        student_embeddings = [
            stored for stored, label in zip(X_train, y_train)
            if label == predicted_id
        ]
        if student_embeddings:
            best_distance = min(
                np.linalg.norm(stored - encoding)
                for stored in student_embeddings
            )
            if best_distance <= FACE_MATCH_THRESHOLD:
                detected_students[predicted_id] = True

    return detected_students, all_student_ids, len(encodings)
