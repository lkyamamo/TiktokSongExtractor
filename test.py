from IPython.display import display, Image, Audio

import cv2  # We're using OpenCV to read video, to install !pip install opencv-python
import base64
import time
from openai import OpenAI
import os
import sys

path = "./api_key.txt"

with open(path, "r", encoding="utf-8") as f:
    key = f.readline().rstrip("\r\n")  # <- your one-line string


client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", key))