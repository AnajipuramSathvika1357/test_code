import tkinter as tk
from tkinter import messagebox
import csv
import random
import string

url_dict = {}

# Generate short code
def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

# Shorten URL
def shorten_url():
    long_url = entry_url.get()

    if long_url == "":
        messagebox.showerror("Error", "Please enter a URL")
        return

    code = generate_code()
    url_dict[code] = long_url

    result.config(text="Short URL: " + code)
    entry_url.delete(0, tk.END)

# Expand URL
def expand_url():
    code = entry_code.get()

    if code in url_dict:
        messagebox.showinfo("Original URL", url_dict[code])
    else:
        messagebox.showerror("Error", "Short URL not found")

# Backup to CSV
def backup_csv():
    with open("backup.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ShortCode", "LongURL"])

        for key, value in url_dict.items():
            writer.writerow([key, value])

    messagebox.showinfo("Success", "Backup Saved")

# Restore from CSV
def restore_csv():
    try:
        with open("backup.csv", "r") as file:
            reader = csv.reader(file)
            next(reader)

            url_dict.clear()

            for row in reader:
                url_dict[row[0]] = row[1]

        messagebox.showinfo("Success", "Backup Restored")

    except FileNotFoundError:
        messagebox.showerror("Error", "Backup file not found")

# GUI
root = tk.Tk()
root.title("URL Shortener")
root.geometry("400x350")

tk.Label(root, text="Enter Long URL").pack()

entry_url = tk.Entry(root, width=40)
entry_url.pack()

tk.Button(root, text="Shorten URL", command=shorten_url).pack(pady=5)

result = tk.Label(root, text="")
result.pack()

tk.Label(root, text="Enter Short Code").pack()

entry_code = tk.Entry(root)
entry_code.pack()

tk.Button(root, text="Expand URL", command=expand_url).pack(pady=5)

tk.Button(root, text="Backup CSV", command=backup_csv).pack(pady=5)

tk.Button(root, text="Restore CSV", command=restore_csv).pack(pady=5)

root.mainloop()
