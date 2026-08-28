import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import os
import file_security
import access_control
import otp_handler
import email_sender
  
class SecureFileApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure File Encryption")

        self.file_label = tk.Label(root, text="No file selected")
        self.file_label.pack()

        self.select_btn = tk.Button(root, text="Choose File", command=self.choose_file)
        self.select_btn.pack()

        self.encrypt_btn = tk.Button(root, text="Encrypt File", command=self.encrypt_file)
        self.encrypt_btn.pack()

        self.email_entry = tk.Entry(root, width=40)
        self.email_entry.pack()
        self.email_entry.insert(0, "Enter authorized email")

        self.add_email_btn = tk.Button(root, text="Authorize Email", command=self.add_email)
        self.add_email_btn.pack()

        self.decrypt_btn = tk.Button(root, text="Decrypt File", command=self.decrypt_file)
        self.decrypt_btn.pack()

        self.file_path = ""

    def choose_file(self):
        self.file_path = filedialog.askopenfilename(filetypes=[("All Files", "*.*")])
        self.file_label.config(text=os.path.basename(self.file_path))

    def encrypt_file(self):
        if not self.file_path:
            messagebox.showerror("Error", "No file selected")
            return

        encrypted_path = file_security.encrypt_file(self.file_path)
        if encrypted_path:
            messagebox.showinfo("Success", f"File encrypted: {encrypted_path}")
        else:
            messagebox.showerror("Error", "Encryption failed")

    def add_email(self):
        email = self.email_entry.get()
        if "@" in email:
            messagebox.showinfo("Success", access_control.add_registered_email(email))
        else:
            messagebox.showerror("Error", "Invalid email")

    def decrypt_file(self):
        encrypted_file = filedialog.askopenfilename(filetypes=[("Encrypted Files", "*.enc")])

        if not encrypted_file:
            messagebox.showerror("Error", "No file selected")
            return

        email = self.email_entry.get()
        if not access_control.is_email_registered(email):
            messagebox.showerror("Error", "Email not authorized")
            return

        otp = otp_handler.generate_otp(email)
        email_sender.send_email(email, otp)
        user_otp = simpledialog.askstring("OTP Verification", "Enter OTP sent to your email:")

        if otp_handler.verify_otp(email, user_otp) == "OTP verified":
            output_folder = filedialog.askdirectory(title="Select folder to save decrypted file")
            if not output_folder:
                messagebox.showerror("Error", "No folder selected")
                return

            decrypted_file = file_security.decrypt_file(encrypted_file, output_folder)
            messagebox.showinfo("Success", f"File decrypted: {decrypted_file}")
        else:
            messagebox.showerror("Error", "Invalid OTP")

if __name__ == "__main__":
    root = tk.Tk()
    app = SecureFileApp(root)
    root.mainloop()