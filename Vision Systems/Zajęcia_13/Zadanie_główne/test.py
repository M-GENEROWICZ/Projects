import matplotlib
from sklearn.metrics import classification_report
from skimage import transform
from skimage import exposure
from skimage import io
from imutils import paths
import imutils
import matplotlib.pyplot as plt
import numpy as np
import argparse
import random
import os
import glob
import pickle
import time
import cv2
from tensorflow.keras.models import Sequential
from tensorflow.keras.models import load_model
from tensorflow.keras.layers import BatchNormalization
from tensorflow.keras.layers import Conv2D
from tensorflow.keras.layers import MaxPooling2D
from tensorflow.keras.layers import Activation
from tensorflow.keras.layers import Flatten
from tensorflow.keras.layers import Dropout
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.optimizers import Adam

print('Działa')