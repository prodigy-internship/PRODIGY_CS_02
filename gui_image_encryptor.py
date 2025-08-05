
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import numpy as np
import io, os

# === Pixel Manipulation Encryption Methods ===
def xor_encrypt(img, key):
    arr = np.array(img)
    return Image.fromarray(np.uint8(arr ^ key))

def xor_shuffle_encrypt(img, key):
    arr = np.array(img)
    flat = arr.reshape(-1, arr.shape[-1] if arr.ndim == 3 else 1)
    np.random.seed(key)
    np.random.shuffle(flat)
    shuffled = flat.reshape(arr.shape)
    return Image.fromarray(np.uint8(shuffled ^ key))

def xor_shuffle_decrypt(img, key):
    arr = np.array(img)
    flat = arr.reshape(-1, arr.shape[-1] if arr.ndim == 3 else 1)
    xor_applied = flat ^ key
    indices = list(range(len(xor_applied)))
    np.random.seed(key)
    np.random.shuffle(indices)
    reverse_indices = np.argsort(indices)
    original = xor_applied[reverse_indices].reshape(arr.shape)
    return Image.fromarray(np.uint8(original))

# === GUI Setup ===
root = tk.Tk()
root.title("🔐 Simple Image Encryption Tool")
root.geometry("900x500")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

img_path = ""
encrypted_img = None

# === Image Preview Frame ===
frame_preview = tk.Frame(root, bg="white", width=320, height=270, bd=2, relief="ridge")
frame_preview.place(x=30, y=30)
preview_label = tk.Label(frame_preview, bg="white")
preview_label.pack(expand=True, fill="both")

def update_preview(img):
    img.thumbnail((300, 260))
    tk_img = ImageTk.PhotoImage(img)
    preview_label.configure(image=tk_img)
    preview_label.image = tk_img

# === Controls ===
def browse_image():
    global img_path
    path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg")])
    if path:
        img_path = path
        img = Image.open(path).convert("RGB")
        update_preview(img)
        status_label.config(text="Image loaded.")

algo_var = tk.StringVar(value="XOR")
tk.Label(root, text="Encryption Type:", fg="white", bg="#1e1e1e", font=("Segoe UI", 12)).place(x=380, y=40)
algo_menu = ttk.Combobox(root, textvariable=algo_var, values=["XOR", "XOR+Shuffle"], state="readonly", font=("Segoe UI", 11))
algo_menu.place(x=520, y=40)

tk.Label(root, text="Numeric Key (0–255):", fg="white", bg="#1e1e1e", font=("Segoe UI", 12)).place(x=380, y=90)
key_entry = tk.Entry(root, width=10, font=("Consolas", 13))
key_entry.insert(0, "123")
key_entry.place(x=540, y=90)

# === Encryption Logic ===
def encrypt():
    global encrypted_img
    if not img_path:
        messagebox.showerror("Error", "No image selected.")
        return
    try:
        key = int(key_entry.get())
        if not (0 <= key <= 255):
            raise ValueError
    except:
        messagebox.showerror("Error", "Key must be an integer between 0 and 255.")
        return

    img = Image.open(img_path).convert("RGB")
    mode = algo_var.get()
    encrypted_img = xor_encrypt(img, key) if mode == "XOR" else xor_shuffle_encrypt(img, key)
    update_preview(encrypted_img)
    status_label.config(text="✅ Image encrypted successfully.")

def decrypt():
    global encrypted_img
    if encrypted_img is None:
        messagebox.showerror("Error", "No encrypted image available.")
        return
    try:
        key = int(key_entry.get())
        if not (0 <= key <= 255):
            raise ValueError
    except:
        messagebox.showerror("Error", "Key must be an integer between 0 and 255.")
        return

    mode = algo_var.get()
    decrypted = xor_encrypt(encrypted_img, key) if mode == "XOR" else xor_shuffle_decrypt(encrypted_img, key)
    update_preview(decrypted)
    encrypted_img = decrypted  # allow saving
    status_label.config(text="✅ Image decrypted successfully.")

def save_img():
    if encrypted_img is None:
        messagebox.showerror("Error", "No image to save.")
        return
    path = filedialog.asksaveasfilename(defaultextension=".png")
    if path:
        encrypted_img.save(path)
        status_label.config(text=f"💾 Saved: {os.path.basename(path)}")

# === Buttons ===
btn_font = ("Segoe UI", 11, "bold")
btn_w = 20

tk.Button(root, text="📂 Browse Image", command=browse_image, width=btn_w, font=btn_font).place(x=380, y=150)
tk.Button(root, text="🔐 Encrypt", command=encrypt, width=btn_w, bg="#27ae60", fg="white", font=btn_font).place(x=380, y=200)
tk.Button(root, text="🔓 Decrypt", command=decrypt, width=btn_w, bg="#2980b9", fg="white", font=btn_font).place(x=380, y=250)
tk.Button(root, text="💾 Save Image", command=save_img, width=btn_w, font=btn_font).place(x=380, y=300)

status_label = tk.Label(root, text="", fg="white", bg="#1e1e1e", font=("Segoe UI", 11, "italic"))
status_label.place(x=380, y=360)

root.mainloop()

