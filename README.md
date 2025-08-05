# 🔐 Simple Image Encryption Tool

A user-friendly Python application that allows **encryption and decryption of images** using simple **pixel manipulation techniques** like XOR and pixel shuffling. Ideal for beginners learning about image processing and basic cryptography.

---

## 🎯 Project Goal

> **"Develop a simple image encryption tool using pixel manipulation. You can perform operations like swapping pixel values or applying a basic mathematical operation to each pixel. Allow users to encrypt and decrypt images."**

✅ This tool fulfills the goal by providing:
- **Numeric-key-based XOR encryption**
- **Optional random pixel shuffling**
- **Visual feedback via GUI**
- **Decryption using the same key and method** 

- **Simple-Image-Encryption-Tool/**
│
├── gui.py                     # Main GUI logic
├── pixel_utils.py             # Pixel-based encryption functions
├── assets/                    # Any image assets or icons (optional)
├── requirements.txt           # Requirement libraries for this project
├── README.md                  # Project documentation


---

## 🖥️ GUI Preview

| Home Screen              | Image Selected              |
|--------------------------|-----------------------------|
| ![](assets/Home.png) | ![](assets/image_selection.png) |

| Encryption Done          | Decryption Restored         |
|--------------------------|-----------------------------|
| ![](assets/Encryption.png)   | ![](assets/Decryption.png) |

---

## 🧠 Features

- 🧮 XOR & XOR+Shuffle encryption
- 🔑 Numeric Key input (0–255)
- 🖼️ Image Preview (before & after)
- 🧪 Reversible decryption with same method/key
- 💾 Save encrypted or decrypted image
- 🎨 Clean and minimal GUI built using `Tkinter`


**💡How It Works**
XOR Encryption
Every pixel value is XORed with a numeric key.

XOR + Shuffle

First applies XOR to each pixel.

Then randomly shuffles all pixels based on the same key as seed.

Reversible by unshuffling and applying XOR again.



- **🛠️ Usage Instructions**
Browse Image: Load a PNG or JPG image.

Select Encryption Type: Choose XOR or XOR + Shuffle.

Enter Numeric Key: Must be a number from 0 to 255.

Click Encrypt: View the encrypted image.

Click Decrypt: View the decrypted version (only works with correct key).

Save Image: Export the result as .png.


### ⚙️ Requirements
- Python 3.x
- Libraries:
  pip install pillow numpy pycryptodome tkinterdnd2


---

## 🛠 How to Run

  python gui_image_encryptor.py

 




