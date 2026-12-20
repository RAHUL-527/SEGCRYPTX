
<p align="center">
  <img src="https://cyberhoot.com/wp-content/uploads/2020/03/Steganography-A-New-Cyberattack-Tool-1280x720-1.jpg?w=1600" alt="Project Logo" width="100%">
</p>

<h1 align="center">
SEGCRYPTX
</h1>

<p align="center">
  A Secure Image Steganography and Cryptography System
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white) ![Pillow](https://img.shields.io/badge/Pillow-Image_Processing-blue) ![Cryptography](https://img.shields.io/badge/Cryptography-Fernet-orange) ![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green) ![Steganography](https://img.shields.io/badge/Steganography-LSB-purple) ![PyWhatKit](https://img.shields.io/badge/PyWhatKit-WhatsApp-brightgreen) ![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-Automation-red) ![Status](https://img.shields.io/badge/Status-Active-success)

</p>

---

## 📚 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Supported Operations](#supported-operations)
- [Screenshots](#screenshots)
- [Performance Highlights](#performance-highlights)
- [Security Highlights](#security-highlights)
- [Roadmap](#roadmap)
- [Future Scope](#future-scope)
- [Project Structure](#project-structure)

---

<div id="overview">

## 📖 Overview

The **SegcryptX** is a Python-based Image Steganography and Cryptography system designed to securely hide confidential text messages inside digital images.

Leveraging **Python 3.10**, **Pillow**, **Cryptography (Fernet)**, **Tkinter**, and **PyWhatKit**, this system encrypts secret messages and embeds the encrypted information into PNG images using **Least Significant Bit (LSB) Steganography**.

It allows users to retrieve hidden messages, decrypt encrypted content, and share encoded images through WhatsApp. The graphical interface provides a simple and interactive environment for secure message hiding and retrieval.

Key applications include **secure communication**, **confidential information sharing**, **digital privacy protection**, and **image-based data hiding**.

</div>

---

<div id="features">

## ✨ Features

- 🔐 Secure Text Encryption Using Fernet Cryptography
- 🖼️ Secret Message Hiding Inside Images
- 🔍 Hidden Message Extraction
- 🔓 Encrypted Message Decryption
- 🎯 Least Significant Bit (LSB) Encoding
- 🔑 Automatic Encryption Key Generation
- 🪟 Interactive Tkinter GUI
- 📁 PNG Image Upload and Export
- 📱 WhatsApp Image Sharing Integration
- 🛡️ Dual-Layer Data Protection

</div>

---

<div id="technology-stack">

## 🛠️ Technology Stack

| Technology  |         Purpose           |
|-------------|---------------------------|
| Python 3.10 | Core Programming Language |
| Pillow (PIL) | Image Processing |
| Cryptography | Secure Encryption and Decryption |
| Fernet      | Symmetric Encryption |
| Tkinter     | Graphical User Interface |
| PyWhatKit   | WhatsApp Image Sharing |
| PyAutoGUI   | GUI Automation |
| OS Module   | Operating System Interaction |

</div>

---

<div id="system-architecture">

## ⚙️ System Architecture

```mermaid
graph TD
A[User Input Text] --> B[Fernet Encryption]
B --> C[Encrypted Text]
C --> D[Binary Conversion]
D --> E[LSB Image Encoding]
E --> F[PNG Image Generation]
F --> G[Encoded Image Storage]
G --> H[Image Retrieval]
H --> I[LSB Decoding]
I --> J[Encrypted Text Extraction]
J --> K[Fernet Decryption]
K --> L[Original Secret Message]
F --> M[WhatsApp Image Sharing]
```

</div>

---

<div id="installation">

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/YourUsername/SegcryptX.git
```

### Navigate to Project Directory

```bash
cd SegcryptX
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Alternatively, Install Required Libraries

```bash
pip install Pillow cryptography pywhatkit pyautogui
```

### Run Application

```bash
python SegcryptX.py
```

### Start Using the Application

1. Click **Encrypt & Hide Text** to enter your confidential message.
2. Select a PNG image from your computer.
3. Save the generated encoded image.
4. Click **Show Encryption Key** and securely save the generated key.
5. Click **Retrieve & Decrypt Text** to recover the original message.
6. Use **Share via WhatsApp** to share the encoded image with the recipient.

</div>

---

<div id="supported-operations">

## 🎮 Supported Operations

| Operation | Action / Functionality |
|---------------------------|------------------------------------------|
| Text Encryption | Encrypts confidential messages using Fernet |
| Image Encoding | Hides encrypted text inside PNG images |
| LSB Encoding | Modifies pixel least significant bits |
| Message Extraction | Retrieves hidden binary information |
| Text Decryption | Recovers the original secret message |
| Key Generation | Generates a Fernet encryption key |
| WhatsApp Sharing | Shares encoded images through WhatsApp |

</div>

---

<div id="screenshots">

## 📸 Screenshots

### SEGCRYPTX Main Interface

![SegcryptX Interface](screenshots/main_interface.png)

---

<div id="performance-highlights">

## ⚡ Performance Highlights

- Secure Fernet-Based Text Encryption
- Efficient LSB Image Encoding
- Hidden Message Extraction
- Authenticated Message Decryption
- PNG-Based Lossless Image Processing
- Lightweight and Interactive GUI
- WhatsApp Image Sharing Integration
- Simple and User-Friendly Interface
- No Additional Hardware Required

</div>

---

<div id="security-highlights">

## 🛡️ Security Highlights

- Secure Text Encryption Using Fernet Cryptography
- Confidential Data Hiding Using LSB Steganography
- PNG Image Support for Preserving Embedded Data
- Encryption Key Generation for Message Decryption
- Dual-Layer Protection Through Encryption and Steganography
- Authenticated Encryption Using Fernet
- Secure Message Extraction and Recovery

### Important Security Note

- The Fernet encryption key is generated at application startup.
- Save the original encryption key securely because a new application session generates a different key.
- Without the correct encryption key, previously encrypted messages cannot be decrypted.
- Use PNG images to preserve embedded data without lossy compression.
- Ensure the selected image has sufficient capacity for the encrypted message.
- Avoid modifying or compressing encoded images before extraction.
- The current implementation requires improvements in image-capacity validation and message-length handling.

</div>

---

<div id="roadmap">

## 🛣️ Roadmap

### Current Features

- [x] Fernet Text Encryption
- [x] LSB Image Steganography
- [x] Hidden Message Extraction
- [x] Secret Message Decryption
- [x] Encryption Key Display
- [x] Tkinter GUI
- [x] PNG Image Support
- [x] WhatsApp Image Sharing

### Upcoming Features

- [ ] Automatic Encryption Key Storage
- [ ] Image Capacity Validation
- [ ] Password-Based Key Management
- [ ] Support for Multiple Image Formats
- [ ] Drag-and-Drop Image Upload
- [ ] Batch Image Encoding
- [ ] Improved Error Handling
- [ ] Enhanced GUI Design
- [ ] Advanced Image Steganography
- [ ] Secure Cloud-Based Image Sharing

</div>

---

<div id="future-scope">

## 🚀 Future Scope

The project can be extended into advanced secure communication applications such as:

- Advanced Image Steganography Systems
- AES-Based Secure Communication
- Audio and Video Steganography
- Cloud-Based Secure File Sharing
- QR Code-Based Key Exchange
- Password-Protected Message Retrieval
- Multiple File Format Support
- AI-Based Steganography Applications
- Secure Digital Communication Platforms
- Advanced Encryption Key Management

</div>

---

<div id="project-structure">

## 📂 Project Structure

```text
SegcryptX/
│
├── screenshots/
│   ├── main_interface.png
│   ├── encryption.png
│   ├── decryption.png
│   └── whatsapp_sharing.png
│
├── SegcryptX.py
│
├── requirements.txt
│
└── README.md
```

</div>

---

<p align="center">
⭐ If you found this project useful, consider giving it a star!
</p>

<p align="center">
🔐 Secure Your Messages. Hide Your Information. Share With Confidence.
</p>
