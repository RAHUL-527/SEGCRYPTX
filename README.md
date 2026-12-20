<p align="center">
<img src="https://images.unsplash.com/photo-1519608487953-e999c86e7455?w=1600" alt="StegoCryptX Project Banner" width="100%">
</p>

<h1 align="center">
STEGOCRYPTX
</h1>

<p align="center">
Secure Image Steganography and Cryptography System
</p>

<p align="center">

!Python !Pillow !Cryptography !Tkinter !Steganography !WhatsApp !Status

</p>

📚 Table of Contents
Overview
Features
Technology Stack
System Architecture
Working Principle
Installation
Application Modules
Screenshots
Security Highlights
Roadmap
Future Scope
Project Structure

<div id="overview">

📖 Overview

StegoCryptX is a Python-based Image Steganography and Cryptography application designed to securely hide confidential text messages inside digital images.

The system combines Fernet Symmetric Encryption and Least Significant Bit (LSB) Steganography to provide an additional layer of privacy for text communication.

Using the Tkinter graphical user interface, users can enter confidential messages, encrypt them, embed the encrypted data into PNG images, and retrieve and decrypt hidden messages whenever required.

The application also integrates WhatsApp image sharing using PyWhatKit, allowing users to share encoded images with recipients.

Applications
Secure Text Communication
Confidential Information Sharing
Image-Based Data Hiding
Digital Privacy Protection
Secure Image Transmission
Educational Cryptography Projects

</div>

<div id="features">

✨ Features
🔐 Text Encryption Using Fernet Cryptography
🖼️ Secret Message Hiding Inside Images
🔍 Hidden Message Extraction
🔓 Encrypted Message Decryption
🎯 Least Significant Bit (LSB) Encoding
🔑 Encryption Key Generation
🪟 Interactive Tkinter GUI
📁 PNG Image Upload and Export
📱 WhatsApp Image Sharing Integration
🛡️ Dual-Layer Data Protection

</div>

<div id="technology-stack">

🛠️ Technology Stack
Technology	Purpose
Python 3.10+	Core Programming Language
Pillow (PIL)	Image Processing
Cryptography	Secure Text Encryption and Decryption
Fernet	Symmetric Encryption
Tkinter	Graphical User Interface
PyWhatKit	WhatsApp Image Sharing
PyAutoGUI	GUI Automation Support
OS Module	Operating System Interaction

</div>

<div id="system-architecture">

⚙️ System Architecture

The application follows a sequential encryption, embedding, extraction, and decryption workflow.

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

StegoCryptX uses two major techniques to protect confidential information.

1. Cryptographic Encryption
Accepts secret text from the user.
Generates a Fernet encryption key.
Encrypts the original message.
Produces encrypted ciphertext.
Uses the encryption key to decrypt the retrieved message.
2. Image Steganography
Converts encrypted text into binary representation.
Uses the Least Significant Bit of image red-channel values.
Embeds binary information into image pixels.
Adds an end delimiter to identify the hidden message.
Saves the resulting image in PNG format.
3. Message Extraction
Opens the previously encoded PNG image.
Extracts binary information from pixel values.
Identifies the end delimiter.
Converts the extracted binary data into encrypted text.
Decrypts the ciphertext using the Fernet key.
4. WhatsApp Integration
Allows users to select an encoded PNG image.
Accepts the recipient's WhatsApp number.
Uses PyWhatKit to initiate image sharing.
Sends the selected image with a caption.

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


Alternatively, install the required libraries directly:

bash
pip install Pillow cryptography pywhatkit pyautogui

Run Application
bash
python STEGOCRYPTX.py

Start Using the Application
Click Encrypt & Hide Text to enter your confidential message.
Select a PNG image.
Save the generated encoded image.
Click Show Encryption Key and securely save the key.
Select Retrieve & Decrypt Text to recover the original message.
Use Share via WhatsApp to share the encoded image.

</div>

<div id="application-modules">

🧩 Application Modules
Module	Functionality
Encrypt & Hide Text	Encrypts text and embeds it inside an image
Retrieve & Decrypt Text	Extracts and decrypts hidden messages
Show Encryption Key	Displays the generated Fernet key
Share via WhatsApp	Initiates WhatsApp image sharing
LSB Encoding	Embeds encrypted binary data into image pixels
LSB Decoding	Extracts hidden binary information from images

</div>

<div id="screenshots">

📸 Screenshots
StegoCryptX Main Interface

!StegoCryptX Interface

Encrypt and Hide Message

!Encryption Process

Retrieve and Decrypt Message

!Decryption Process

WhatsApp Image Sharing

!WhatsApp Sharing

Note: Replace these screenshot paths with actual screenshots of your application.

</div>

<div id="security-highlights">

🛡️ Security Highlights
Fernet Encryption: Protects the original message using authenticated symmetric encryption.
LSB Steganography: Conceals encrypted information within image pixel values.
PNG Image Support: Preserves pixel values when saving encoded images without lossy compression.
Encryption Key: Uses a generated secret key for message decryption.
Two-Layer Protection: Combines cryptographic encryption with image-based information hiding.

Security Note: The Fernet key is generated at application startup and is not permanently stored. Save the key securely because a new application session generates a different key. The current implementation also has limitations in message-length handling and image-capacity validation. Use only trusted images and recipients.

</div>

<div id="roadmap">

🛣️ Roadmap
Current Features
Fernet Text Encryption
LSB Image Steganography
Hidden Message Extraction
Secret Message Decryption
Encryption Key Display
Tkinter GUI
PNG Image Support
WhatsApp Image Sharing
Upcoming Features
Automatic Encryption Key Storage
Image Capacity Validation
Password-Based Key Management
Support for Multiple Image Formats
Drag-and-Drop Image Upload
Batch Image Encoding
Improved Error Handling
Enhanced GUI Design

</div>

<div id="future-scope">

🚀 Future Scope

StegoCryptX can be extended into more advanced secure communication applications.

Advanced Image Steganography Techniques
AES-Based Secure Communication
Audio and Video Steganography
Cloud-Based Secure File Sharing
QR Code-Based Key Exchange
Password-Protected Message Retrieval
Multiple File Format Support
Secure Digital Communication Platform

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
│
└── README.md


</div>

⚠️ Important Security Considerations
Keep the Fernet encryption key confidential.
The encryption key must be preserved to decrypt previously encoded messages.
Use PNG images to avoid data loss caused by lossy image compression.
Ensure that the image has sufficient pixel capacity for the encrypted message.
Do not modify or compress encoded images before extraction.
WhatsApp sharing depends on the availability of WhatsApp Web and the required desktop/browser automation environment.

<p align="center">
⭐ If you found this project useful, consider giving it a star!
</p>

<p align="center">
🔐 Secure Your Messages. Hide Your Information. Share With Confidence.
</p>
