import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from keras import Input


TF_ENABLE_ONEDNN_OPTS = 0


# Пример с использованием MNIST
(x_train, y_train), (x_test, y_test) = keras.datasets.mnist.load_data()
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0

model = keras.Sequential([
    Input(shape=(28, 28)),  # Преобразуем 2D изображение в 1D вектор
    layers.Flatten(),
    layers.Dense(128, activation='relu'),   # Скрытый слой с 128 нейронами и ReLU активацией
    layers.Dense(10, activation='softmax')      # Выходной слой с 10 нейронами (для классов 0-9)
])


model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

model.fit(x_train, y_train, epochs=5)

test_loss, test_acc = model.evaluate(x_test, y_test)
print(f'\nTest accuracy: {test_acc}')

predictions = model.predict(x_test)
predicted_classes = np.argmax(predictions, axis=1)
model.save('my_model.keras')
# loaded_model = keras.models.load_model('my_model.keras')
