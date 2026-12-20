from PIL import Image
from cryptography.fernet import Fernet
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import pywhatkit as kit
import pyautogui as pag
import os

class StegoCrypto:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("StegoCryptX")
        self.key = Fernet.generate_key()
        self.cipher = Fernet(self.key)
        self.build_ui()
        self.root.mainloop()

    def build_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(pady=20)

        # Encrypt and Hide
        tk.Button(frame, text="Encrypt & Hide Text", command=self.encrypt_and_hide).grid(row=0, column=0, padx=10)

        # Retrieve and Decrypt
        tk.Button(frame, text="Retrieve & Decrypt Text", command=self.retrieve_and_decrypt).grid(row=0, column=1, padx=10)

        # Display Key
        tk.Button(frame, text="Show Encryption Key", command=self.show_key).grid(row=1, column=0, columnspan=2, pady=10)

        # Share via WhatsApp
        tk.Button(frame, text="Share via WhatsApp", command=self.share_via_whatsapp).grid(row=2, column=0, columnspan=2, pady=10)
    def show_key(self):
        messagebox.showinfo("Encryption Key", f"Key (Save this for decryption):\n{self.key.decode()}")

    def encrypt_and_hide(self):
        text = tk.simpledialog.askstring("Input Text", "Enter the text to hide:")
        if not text:
            messagebox.showerror("Error", "No text provided!")
            return

        # Encrypt the text
        encrypted_text = self.cipher.encrypt(text.encode()).decode()

        # Open image
        file_path = filedialog.askopenfilename(title="Select Image", filetypes=[("PNG Images", "*.png")])
        if not file_path:
            messagebox.showerror("Error", "No image selected!")
            return

        try:
            image = Image.open(file_path)
            encoded_image = self.encode_text_into_image(image, encrypted_text)
            save_path = filedialog.asksaveasfilename(title="Save Encoded Image", defaultextension=".png",
                                                     filetypes=[("PNG Images", "*.png")])
            if save_path:
                encoded_image.save(save_path)
                messagebox.showinfo("Success", "Text successfully hidden and image saved!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to encode text into image: {e}")

    def encode_text_into_image(self, image, text):
        binary_text = ''.join(format(ord(c), '08b') for c in text)
        binary_text += '1111111111111110'  # End delimiter
        pixels = list(image.getdata())
        encoded_pixels = []

        binary_index = 0
        for pixel in pixels:
            if binary_index < len(binary_text):
                r, g, b = pixel[:3]
                r = (r & ~1) | int(binary_text[binary_index])  # Modify the least significant bit
                binary_index += 1
                encoded_pixels.append((r, g, b) + pixel[3:])
            else:
                encoded_pixels.append(pixel)

        image.putdata(encoded_pixels)
        return image

    def retrieve_and_decrypt(self):
        file_path = filedialog.askopenfilename(title="Select Encoded Image", filetypes=[("PNG Images", "*.png")])
        if not file_path:
            messagebox.showerror("Error", "No image selected!")
            return

        try:
            image = Image.open(file_path)
            binary_text = self.decode_text_from_image(image)

            # Decrypt the text
            if binary_text:
                decrypted_text = self.cipher.decrypt(binary_text.encode()).decode()
                messagebox.showinfo("Decrypted Text", f"Hidden text: {decrypted_text}")
            else:
                messagebox.showerror("Error", "No valid encoded text found!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to decode text: {e}")

    def decode_text_from_image(self, image):
        pixels = list(image.getdata())
        binary_text = ''
        for pixel in pixels:
            r = pixel[0]
            binary_text += str(r & 1)  # Extract the least significant bit

        # Split binary data at delimiter
        binary_text = binary_text.split('1111111111111110')[0]
        if not binary_text:
            return None

        decoded_text = ''.join(chr(int(binary_text[i:i+8], 2)) for i in range(0, len(binary_text), 8))
        return decoded_text

    def share_via_whatsapp(self):
        file_path = filedialog.askopenfilename(title="Select Image to Share", filetypes=[("PNG Images", "*.png")])
        if not file_path:
            messagebox.showerror("Error", "No image selected!")
            return

        phone_number = tk.simpledialog.askstring("Phone Number", "Enter recipient's WhatsApp number (e.g., +1234567890):")
        if not phone_number:
            messagebox.showerror("Error", "No phone number provided!")
            return

        try:
            # Use pywhatkit to send the image
            kit.sendwhats_image(phone_number, img_path=file_path, caption="MESSAGE !")
            #pag.press("Enter")
            messagebox.showinfo("Success", f"Image sent successfully to {phone_number}!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send image via WhatsApp: {e}")


if __name__ == "__main__":
    StegoCrypto()
