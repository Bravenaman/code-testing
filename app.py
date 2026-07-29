import streamlit as st
import os
import numpy as np
import pandas as pd
from PIL import Image

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# Title
st.title("Cat vs Dog Image Classification using Random Forest")


# Function to load images
def load_images(folder_path, label):
    images = []
    labels = []

    for filename in os.listdir(folder_path):
        img_path = os.path.join(folder_path, filename)

        try:
            img = Image.open(img_path)

            # Resize images
            img = img.resize((64, 64))

            # Convert image to array
            img_array = np.array(img)

            # Flatten image into one row
            img_array = img_array.flatten()

            images.append(img_array)
            labels.append(label)

        except:
            pass

    return images, labels


# Load cats
cat_images, cat_labels = load_images(
    "dataset/cats",
    0
)

# Load dogs
dog_images, dog_labels = load_images(
    "dataset/dogs",
    1
)


# Combine data
X = np.array(cat_images + dog_images)
y = np.array(cat_labels + dog_labels)


st.write("Total images:", len(X))


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Train Random Forest
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# Prediction
prediction = model.predict(X_test)


# Accuracy
accuracy = accuracy_score(
    y_test,
    prediction
)

st.write("Accuracy:", accuracy)


# Classification report
st.text(
    classification_report(
        y_test,
        prediction,
        target_names=["Cat", "Dog"]
    )
)


# Upload image for prediction
st.subheader("Test your own image")

uploaded_file = st.file_uploader(
    "Upload a cat or dog image",
    type=["jpg", "png", "jpeg"]
)


if uploaded_file:

    img = Image.open(uploaded_file)

    st.image(
        img,
        caption="Uploaded image",
        width=300
    )

    # Prepare image
    img = img.resize((64,64))
    img_array = np.array(img).flatten()

    result = model.predict(
        [img_array]
    )

    if result[0] == 0:
        st.success("Prediction: Cat 🐱")
    else:
        st.success("Prediction: Dog 🐶")
