import tensorflow as tf
import os

DATASET_DIR = "dataset/tomato"
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32

train_dataset = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

validation_dataset = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

class_names = train_dataset.class_names

print("Detected Classes:")
for name in class_names:
    print(name)

print("\nTotal Classes:", len(class_names))

print("\nTraining batches:", len(train_dataset))
print("Validation batches:", len(validation_dataset))