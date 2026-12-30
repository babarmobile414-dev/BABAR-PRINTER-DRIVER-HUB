
import os
import sys
import webbrowser
import subprocess
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

APP_NAME = "BABAR PRINTER DRIVER HUB"
PHONE = "03056673257"
SHOP = "BABAR MOBILE & COMPUTER REPAIRING CENTER"
LOCATION = "57 GD SAHIWAL"
DEVELOPER = "BABAR NAZEER"

# Official driver websites
BRANDS = {
    "HP": "https://support.hp.com/drivers",
    "CANON": "https://www.canon-europe.com/support/",
    "EPSON": "https://www.epson.com/support/",
}

driver_root = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "Drivers")

selected_brand = "HP"
selected_driver = None
driver_files = []

root = tk.Tk()
root.title(APP_NAME)
root.geometry("1150x700")
root.minsize(850, 550)
root.configure(bg="#eaf3ff")

BLUE = "#123f85"
LIGHT_BLUE = "#eaf3ff"
WHITE = "#ffffff"
GREEN = "#16864a"

# Header
header = tk.Frame(root, bg=BLUE, height=65)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="🖨 BABAR PRINTER DRIVER HUB",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 20, "bold")
).pack(side="left", padx=20, pady=15)

tk.Label(
    header,
    text="Windows 7 / 10 / 11",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 11, "bold")
).pack(side="right", padx=20)

# Main screen
main = tk.Frame(root, bg=LIGHT_BLUE)
main.pack(fill="both", expand=True, padx=12, pady=12)

# Left installation section
left = tk.Frame(main, bg=WHITE, bd=1, relief="solid")
left.pack(side="left", fill="both", expand=True, padx=(0, 6))

tk.Label(
    left,
    text="DRIVER INSTALLATION",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 17, "bold")
).pack(pady=15)

tk.Label(
    left,
    text="Select Printer Company",
    bg=WHITE,
    font=("Arial", 11, "bold")
).pack()

brand_frame = tk.Frame(left, bg=WHITE)
brand_frame.pack(pady=12)

brand_buttons = {}

def select_brand(brand):
    global selected_brand
    selected_brand = brand

    for name, button in brand_buttons.items():
        button.configure(
            bg=BLUE if name == brand else "#e4edfa",
            fg=WHITE if name == brand else BLUE
        )

    load_drivers()

for brand in BRANDS:
    btn = tk.Button(
        brand_frame,
        text=brand,
        font=("Arial", 11, "bold"),
        bg="#e4edfa",
        fg=BLUE,
        width=10,
        relief="flat",
        command=lambda b=brand: select_brand(b)
    )
    btn.pack(side="left", padx=5)
    brand_buttons[brand] = btn

# Windows selection
tk.Label(
    left,
    text="Select Windows",
    bg=WHITE,
    font=("Arial", 10, "bold")
).pack(pady=(8, 3))

windows_var = tk.StringVar(value="All Windows")

windows_box = ttk.Combobox(
    left,
    textvariable=windows_var,
    values=[
        "All Windows",
        "Windows 7",
        "Windows 10",
        "Windows 11"
    ],
    state="readonly",
    width=25
)
windows_box.pack(pady=5)

# Search
tk.Label(
    left,
    text="Search Printer Model",
    bg=WHITE,
    font=("Arial", 10, "bold")
).pack(pady=(10, 3))

search_var = tk.StringVar()

search_entry = tk.Entry(
    left,
    textvariable=search_var,
    font=("Arial", 11),
    width=32
)
search_entry.pack(pady=5)

# Driver list
tk.Label(
    left,
    text="Available Offline Drivers",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(pady=8)

driver_list = tk.Listbox(
    left,
    font=("Arial", 10),
    bg="#f5f8ff",
    selectbackground=BLUE,
    height=9
)
driver_list.pack(fill="both", expand=True, padx=18, pady=5)

status_var = tk.StringVar(
    value="Ready - Select a printer company"
)

tk.Label(
    left,
    textvariable=status_var,
    bg=WHITE,
    fg=GREEN,
    font=("Arial", 9, "bold"),
    wraplength=450
).pack(pady=8)

# Driver functions
def load_drivers():
    global driver_files, selected_driver

    selected_driver = None
    driver_files = []
    driver_list.delete(0, tk.END)

    folder = os.path.join(driver_root, selected_brand)

    if not os.path.isdir(folder):
        status_var.set(
            "Offline folder not found. Add drivers in Drivers/"
            + selected_brand
        )
        return

    for current, dirs, files in os.walk(folder):
        for filename in files:
            if filename.lower().endswith(".inf"):
                full_path = os.path.join(current, filename)
                driver_files.append(full_path)

    update_search()

def update_search(*args):
    driver_list.delete(0, tk.END)

    query = search_var.get().lower()
    version = windows_var.get().lower()

    for path in driver_files:
        name = os.path.basename(path)
        folder_name = os.path.basename(os.path.dirname(path))
        display = folder_name + " / " + name

        if query and query not in display.lower():
            continue

        if version != "all windows":
            if version not in path.lower():
                continue

        driver_list.insert(tk.END, display)

    status_var.set(
        str(driver_list.size()) + " offline driver(s) found"
    )

def choose_driver():
    global selected_driver

    selection = driver_list.curselection()

    if not selection:
        messagebox.showwarning(
            "Select Driver",
            "Please select a driver first."
        )
        return

    query = search_var.get().lower()
    version = windows_var.get().lower()
    matches = []

    for path in driver_files:
        display = os.path.basename(
            os.path.dirname(path)
        ) + " / " + os.path.basename(path)

        if query and query not in display.lower():
            continue

        if version != "all windows" and version not in path.lower():
            continue

        matches.append(path)

    if selection[0] < len(matches):
        selected_driver = matches[selection[0]]
        status_var.set(
            "Selected: " + os.path.basename(selected_driver)
        )

def install_driver():
    choose_driver()

    if not selected_driver:
        return

    if not sys.platform.startswith("win"):
        messagebox.showinfo(
            "Windows Required",
            "Driver installation is available on Windows."
        )
        return

    answer = messagebox.askyesno(
        "Install Driver",
        "Install this driver using Windows PnPUtil?\n\n"
        "Administrator permission may be required.\n"
        "Only install drivers from trusted manufacturers."
    )

    if not answer:
        return

    try:
        subprocess.Popen([
            "pnputil.exe",
            "/add-driver",
            selected_driver,
            "/install"
        ])
        status_var.set("Windows driver installation started.")
    except Exception as error:
        messagebox.showerror(
            "Installation Error",
            str(error)
        )

def add_driver_folder():
    folder = filedialog.askdirectory(
        title="Select Driver Folder"
    )

    if folder:
        os.makedirs(driver_root, exist_ok=True)

        destination = os.path.join(
            driver_root,
            selected_brand
        )

        os.makedirs(destination, exist_ok=True)

        import shutil

        name = os.path.basename(folder.rstrip("/\\"))
        target = os.path.join(destination, name)

        if os.path.exists(target):
            messagebox.showwarning(
                "Folder Exists",
                "This folder already exists."
            )
            return

        shutil.copytree(folder, target)
        load_drivers()

        messagebox.showinfo(
            "Success",
            "Driver folder added successfully."
        )

def open_official_site():
    webbrowser.open(BRANDS[selected_brand])

def open_driver_folder():
    folder = os.path.join(driver_root, selected_brand)
    os.makedirs(folder, exist_ok=True)

    if sys.platform.startswith("win"):
        os.startfile(folder)
    else:
        messagebox.showinfo(
            "Driver Folder",
            folder
        )

# Buttons
button_frame = tk.Frame(left, bg=WHITE)
button_frame.pack(pady=12)

tk.Button(
    button_frame,
    text="INSTALL DRIVER",
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=17,
    command=install_driver
).grid(row=0, column=0, padx=4, pady=4)

tk.Button(
    button_frame,
    text="ADD DRIVER FOLDER",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=18,
    command=add_driver_folder
).grid(row=0, column=1, padx=4, pady=4)

tk.Button(
    button_frame,
    text="OFFICIAL DOWNLOAD",
    bg="#e4edfa",
    fg=BLUE,
    font=("Arial", 10, "bold"),
    width=17,
    command=open_official_site
).grid(row=1, column=0, padx=4, pady=4)

tk.Button(
    button_frame,
    text="OPEN DRIVER FOLDER",
    bg="#e4edfa",
    fg=BLUE,
    font=("Arial", 10, "bold"),
    width=18,
    command=open_driver_folder
).grid(row=1, column=1, padx=4, pady=4)

# Right profile panel
right = tk.Frame(main, bg="#eaf3ff", bd=1, relief="solid", width=300)
right.pack(side="right", fill="y", padx=(6, 0))
right.pack_propagate(False)

tk.Label(
    right,
    text="BABAR MOBILE",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 18, "bold"),
    pady=14
).pack(fill="x")

# Owner photo
photo_label = tk.Label(
    right,
    text="BABAR NAZEER\n\nAdd babar.jpg",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 15, "bold"),
    width=22,
    height=9
)
photo_label.pack(padx=15, pady=18)

try:
    from PIL import Image, ImageTk

    photo_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "babar.jpg"
    )

    if os.path.exists(photo_path):
        img = Image.open(photo_path)
        img.thumbnail((210, 210))
        photo = ImageTk.PhotoImage(img)
        photo_label.configure(image=photo, text="")
        photo_label.image = photo

except ImportError:
    pass

tk.Label(
    right,
    text=SHOP,
    bg="#eaf3ff",
    fg=BLUE,
    font=("Arial", 11, "bold"),
    wraplength=255,
    justify="center"
).pack(padx=10, pady=5)

tk.Label(
    right,
    text=LOCATION,
    bg="#eaf3ff",
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(pady=5)

tk.Label(
    right,
    text="WhatsApp: " + PHONE,
    bg="#eaf3ff",
    fg=GREEN,
    font=("Arial", 11, "bold")
).pack(pady=8)

tk.Button(
    right,
    text="CONTACT ON WHATSAPP",
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    command=lambda: webbrowser.open(
        "https://wa.me/92" + PHONE[1:]
    )
).pack(pady=10)

tk.Label(
    right,
    text="DEVELOPER",
    bg="#eaf3ff",
    fg=BLUE,
    font=("Arial", 10, "bold")
).pack(pady=(20, 3))

tk.Label(
    right,
    text=DEVELOPER,
    bg="#eaf3ff",
    fg=BLUE,
    font=("Arial", 16, "bold")
).pack()

tk.Label(
    right,
    text="Your Trusted Tech Partner!",
    bg="#eaf3ff",
    fg=GREEN,
    font=("Arial", 10, "italic")
).pack(pady=15)

# Footer
footer = tk.Label(
    root,
    text="BABAR PRINTER DRIVER HUB  |  Windows 7 / 10 / 11  |  Developed by Babar Nazeer",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 9, "bold"),
    pady=10
)
footer.pack(fill="x")

search_var.trace_add("write", update_search)
windows_box.bind("<<ComboboxSelected>>", update_search)

select_brand("HP")

root.mainloop()
