<p align="center"> <img src="https://images.unsplash.com/photo-1519608487953-e999c86e7455?w=1600" alt="StegoCryptX Project Banner" width="100%"> </p>

<h1 align="center"> STEGOCRYPTX </h1>

<p align="center"> A Secure Image Steganography and Cryptography System </p>

<p align="center">

!Python !Pillow (https://img.shields.io/badge/Pillow-Image_Processing-blue) !Cryptography !Tkinter !Steganography !PyWhatKit !PyAutoGUI !Status (https://img.shields.io/badge/Status-Active-brightgreen)

</p>

📚 Table of Contents

- Overview
- Features
- Technology Stack
- System Architecture
- Working Principle
- Installation
- Application Modules
- Screenshots
- Security Highlights
- Roadmap
- Future Scope
- Project Structure

<div id="overview">

📖 Overview

The StegoCryptX is a Python-based Image Steganography and Cryptography application designed to securely hide confidential text messages inside digital images.

Using advanced encryption and image processing techniques powered by Python, Cryptography (Fernet), Pillow (PIL), Tkinter, and PyWhatKit, the system encrypts secret messages, embeds encrypted information into PNG images using Least Significant Bit (LSB) steganography, and retrieves the hidden messages through decryption.

The application also integrates WhatsApp image sharing, allowing users to share encoded images with recipients.

Applications

- Secure Text Communication
- Confidential Information Sharing
- Image-Based Data Hiding
- Digital Privacy Protection
- Secure Image Transmission
- Cryptography and Steganography Learning

</div>

<div id="features">

✨ Features

- 🔐 Text Encryption Using Fernet Cryptography
- 🖼️ Secret Message Hiding Inside Images
- 🔍 Hidden Message Extraction
- 🔓 Encrypted Message Decryption
- 🎯 Least Significant Bit (LSB) Encoding
- 🔑 Encryption Key Generation
- 🪟 Interactive Tkinter GUI
- 📁 PNG Image Upload and Export
- 📱 WhatsApp Image Sharing Integration
- 🛡️ Dual-Layer Data Protection

</div>

<div id="technology-stack">

🛠️ Technology Stack

Technology | Purpose
Python 3.10+ | Core Programming Language
Pillow (PIL) | Image Processing
Cryptography | Secure Text Encryption and Decryption
Fernet | Symmetric Encryption
Tkinter | Graphical User Interface
PyWhatKit | WhatsApp Image Sharing
PyAutoGUI | GUI Automation Support
OS Module | Operating System Interaction

</div>

<div id="system-architecture">

⚙️ System Architecture

mermaid

graph TD

A[User Input Text]
--> B[Fernet Encryption]

B --> C[Encrypted Text]

C --> D[Binary Conversion]

D --> E[LSB Steganography]

E --> F[PNG Image Generation]

F --> G[Encoded Image Storage]

G --> H[Image Retrieval]

H --> I[LSB Decoding]

I --> J[Encrypted Text Extraction]

J --> K[Fernet Decryption]

K --> L[Original Secret Message]


</div>

<div id="working-principle">

🔬 Working Principle

The project utilizes two major security techniques:

1. Cryptographic Encryption

- Accepts confidential text from the user.
- Generates a Fernet encryption key.
- Encrypts the original message.
- Produces encrypted ciphertext.
- Uses the encryption key to decrypt the retrieved message.

2. Image Steganography

- Converts encrypted text into binary representation.
- Uses the Least Significant Bit of image red-channel values.
- Embeds binary information into image pixels.
- Adds an end delimiter to identify the hidden message.
- Saves the resulting image in PNG format.

3. Message Extraction

- Opens the previously encoded PNG image.
- Extracts binary information from pixel values.
- Identifies the end delimiter.
- Converts the extracted binary data into encrypted text.
- Decrypts the ciphertext using the Fernet key.

4. WhatsApp Integration

- Allows users to select an encoded PNG image.
- Accepts the recipient's WhatsApp number.
- Uses PyWhatKit to initiate image sharing.
- Shares the selected image with a caption.

</div>

<div id="installation">

🚀 Installation

Clone Repository

bash

git clone https://github.com/YourUsername/StegoCryptX.git


Navigate to Project Directory

bash

cd StegoCryptX


Install Dependencies

bash

pip install -r requirements.txt


Run Application

bash

python STEGOCRYPTX.py


</div>

<div id="application-modules">

🧩 Application Modules

Module | Functionality
Encrypt & Hide Text | Encrypts text and embeds it inside an image
Retrieve & Decrypt Text | Extracts and decrypts hidden messages
Show Encryption Key | Displays the generated Fernet key
Share via WhatsApp | Initiates WhatsApp image sharing
LSB Encoding | Embeds encrypted binary data into image pixels
LSB Decoding | Extracts hidden binary information from images

</div>

<div id="screenshots">

📸 Screenshots

StegoCryptX Main Interface

!StegoCryptX Interface

Encryption and Message Hiding

!Encryption Process

Message Retrieval and Decryption

!Decryption Process

WhatsApp Image Sharing

!WhatsApp Sharing

</div>

<div id="security-highlights">

🛡️ Security Highlights

- Fernet Encryption for confidential message protection.
- LSB Steganography for hiding encrypted information inside images.
- PNG Image Support for preserving embedded pixel data.
- Encryption Key Generation for secure message recovery.
- Dual-Layer Protection through encryption and steganography.
- Secure Message Extraction and Decryption.

Note: The encryption key is generated at application startup and is not permanently stored. Save the original key securely to decrypt previously encoded messages. Image capacity validation and robust message-length handling are also recommended improvements.

</div>

<div id="roadmap">

🛣️ Roadmap

Current Features

- [x]Fernet Text Encryption
- [x]LSB Image Steganography
- [x]Hidden Message Extraction
- [x]Secret Message Decryption
- [x]Encryption Key Display
- [x]Tkinter GUI
- [x]PNG Image Support
- [x]WhatsApp Image Sharing

Upcoming Features

- [ ]Automatic Encryption Key Storage
- [ ]Image Capacity Validation
- [ ]Password-Based Key Management
- [ ]Support for Multiple Image Formats
- [ ]Drag-and-Drop Image Upload
- [ ]Batch Image Encoding
- [ ]Improved Error Handling
- [ ]Enhanced GUI Design

</div>

<div id="future-scope">

🚀 Future Scope

The project can be extended into advanced secure communication applications such as:

- Advanced Image Steganography Systems
- AES-Based Secure Communication
- Audio and Video Steganography
- Cloud-Based Secure File Sharing
- QR Code-Based Key Exchange
- Password-Protected Message Retrieval
- Multiple File Format Support
- Secure Digital Communication Platforms

</div>

<div id="project-structure">

📂 Project Structure

text

StegoCryptX/
│
├── screenshots/
│   ├── main_interface.png
│   ├── encryption.png
│   ├── decryption.png
│   └── whatsapp_sharing.png
│
├── STEGOCRYPTX.py
│
├── requirements.txt
└── README.md


</div>

<p align="center"> ⭐ If you found this project useful, consider giving it a star! </p>

<p align="center"> 🔐 Secure Your Messages. Hide Your Information. Share With Confidence. </p>
