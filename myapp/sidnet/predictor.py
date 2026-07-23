import tensorflow as tf
import numpy as np
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "sidnet2.h5")
model = tf.keras.models.load_model(MODEL_PATH)

MAX_LEN = 4096
THRESHOLD = 0.3   # WAF-friendly

def preprocess(query: str):
    if not isinstance(query, str):
        query = ""

    encoded = [ord(c) % 256 for c in query[:MAX_LEN]]
    padded = encoded + [0] * (MAX_LEN - len(encoded))

    arr = np.array(padded, dtype=np.float32)
    arr = arr.reshape(64, 64, 1)
    arr = arr / 255.0
    return np.nan_to_num(arr)

def sidnet_score(query: str) -> float:
    x = preprocess(query)
    return float(model.predict(x[None, ...], verbose=0)[0][0])

def sidnet_detect(query: str) -> bool:
    return sidnet_score(query) >= THRESHOLD


# from sidnet.predictor import sidnet_score, sidnet_detect

# tests = [
#     "a' or 1 = 1; --",
#     "x' and email is NULL; --",
#     "hello world",
#     "price=100"
# ]

# for t in tests:
#     print(t, sidnet_score(t), sidnet_detect(t))