import base64
import os

import matplotlib.pyplot as plt
from PIL import Image
import pyDes

def encryptDES(rought, k):
    return base64.b64encode(k.encrypt(rought))

def decryptDES(cipher, k):
    return k.decrypt(base64.b64decode(cipher))

if __name__ == '__main__':

    keyDES = os.urandom(8)
    k = pyDes.des(keyDES, pyDes.CBC, b"\0\0\0\0\0\0\0\0", pad=None, padmode=pyDes.PAD_PKCS5)

    original_img = Image.open("img2.jpeg")
    size = original_img.size

    img_bytes = original_img.tobytes()

    cipher_img_bytes = encryptDES(img_bytes, k)

    cipher_img = Image.frombytes("RGB", (size[0],size[1]), cipher_img_bytes)
    plt.imshow(cipher_img)
    plt.show()

    new_img_bytes = decryptDES(cipher_img_bytes, k)
    img = Image.frombytes("RGB", (size[0],size[1]), new_img_bytes)
    plt.imshow(img)
    plt.show()














