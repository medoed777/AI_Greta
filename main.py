import keras
from tensorflow.keras.utils import plot_model
import matplotlib.pyplot as plt


model = keras.models.load_model('training/my_model.keras')

plot_model(model, to_file='model.png', show_shapes=True)