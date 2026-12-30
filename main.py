
import os
import sys
import webbrowser
import subprocess
import shutil
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

APP_NAME = "BABAR PRINTER DRIVER HUB"
PHONE = "03056673257"
SHOP = "BABAR MOBILE & COMPUTER REPAIRING CENTER"
LOCATION = "57 GD SAHIWAL"
DEVELOPER = "BABAR NAZEER"

BLUE = "#123f85"
LIGHT = "#eaf3ff"
WHITE = "#ffffff"
GREEN = "#16864a"

BRANDS = {
    "HP": "https://support.hp.com/drivers",
    "CANON": "https://www.canon-europe.com/support/",
    "EPSON": "https://www.epson.com/support/",
}

def resource_path(filename):
    if getattr(sys, "frozen", False):
        base = sys._MEIPASS
    else:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, filename)

if getattr(sys, "frozen", False):
    APP_FOLDER = os.path.dirname(sys.executable)
else:
    APP_FOLDER = os.path.dirname(os.path.abspath(__file__))

DRIVER_ROOT = os.path.join(APP_FOLDER, "Drivers")

selected_brand = "HP"
driver_files = []
selected_driver = None

root = tk.Tk()
root.title(APP_NAME)
root.geometry("1150x740")
root.minsize(900, 620)
root.configure(bg=LIGHT)

# HEADER
header = tk.Frame(root, bg=BLUE, height=65)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="BABAR PRINTER DRIVER HUB",
    bg=BLUE, fg=WHITE,
    font=("Arial", 20, "bold")
).pack(side="left", padx=20, pady=15)

tk.Label(
    header,
    text="WINDOWS 7 / 10 / 11",
    bg=BLUE, fg=WHITE,
    font=("Arial", 11, "bold")
).pack(side="right", padx=20)

main = tk.Frame(root, bg=LIGHT)
main.pack(fill="both", expand=True, padx=12, pady=12)

# LEFT PANEL
left = tk.Frame(main, bg=WHITE, bd=1, relief="solid")
left.pack(side="left", fill="both", expand=True, padx=(0, 6))

tk.Label(
    left,
    text="DRIVER INSTALLATION",
    bg=WHITE, fg=BLUE,
    font=("Arial", 17, "bold")
).pack(pady=12)

tk.Label(
    left,
    text="Select Printer Company",
    bg=WHITE,
    font=("Arial", 11, "bold")
).pack()

brand_frame = tk.Frame(left, bg=WHITE)
brand_frame.pack(pady=10)

brand_buttons = {}

def select_brand(brand):
    global selected_brand, selected_driver
    selected_brand = brand
    selected_driver = None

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
        bg="#e4edfa",
        fg=BLUE,
        font=("Arial", 11, "bold"),
        width=10,
        relief="flat",
        command=lambda b=brand: select_brand(b)
    )
    btn.pack(side="left", padx=5)
    brand_buttons[brand] = btn

# WINDOWS SELECTION
tk.Label(
    left,
    text="Select Windows Version",
    bg=WHITE,
    font=("Arial", 10, "bold")
).pack(pady=(5, 3))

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
windows_box.pack(pady=4)

# SEARCH
tk.Label(
    left,
    text="Search Printer Model",
    bg=WHITE,
    font=("Arial", 10, "bold")
).pack(pady=(8, 3))

search_var = tk.StringVar()

tk.Entry(
    left,
    textvariable=search_var,
    font=("Arial", 11),
    width=32
).pack(pady=4)

# DRIVER LIST
tk.Label(
    left,
    text="Available Offline Drivers",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(pady=7)

driver_list = tk.Listbox(
    left,
    font=("Arial", 10),
    bg="#f5f8ff",
    selectbackground=BLUE,
    height=7
)
driver_list.pack(fill="both", expand=True, padx=18, pady=5)

status_var = tk.StringVar(value="Ready - Select Printer Company")

tk.Label(
    left,
    textvariable=status_var,
    bg=WHITE,
    fg=GREEN,
    font=("Arial", 9, "bold"),
    wraplength=450
).pack(pady=6)

# DRIVER FUNCTIONS
def get_filtered_drivers():
    query = search_var.get().lower().strip()
    version = windows_var.get().lower()
    results = []

    for path in driver_files:
        display = (
            os.path.basename(os.path.dirname(path))
            + " / "
            + os.path.basename(path)
        )

        if query and query not in display.lower():
            continue

        if version != "all windows":
            if version not in path.lower():
                continue

        results.append(path)

    return results

def update_search(*args):
    driver_list.delete(0, tk.END)

    for path in get_filtered_drivers():
        display = (
            os.path.basename(os.path.dirname(path))
            + " / "
            + os.path.basename(path)
        )
        driver_list.insert(tk.END, display)

    status_var.set(
        str(driver_list.size()) + " offline driver(s) found"
    )

def load_drivers():
    global driver_files, selected_driver

    selected_driver = None
    driver_files = []
    driver_list.delete(0, tk.END)

    folder = os.path.join(DRIVER_ROOT, selected_brand)

    if not os.path.isdir(folder):
        status_var.set(
            "No offline drivers yet. Add a driver folder."
        )
        return

    for current, dirs, files in os.walk(folder):
        for filename in files:
            if filename.lower().endswith(".inf"):
                driver_files.append(
                    os.path.join(current, filename)
                )

    update_search()

def choose_driver():
    global selected_driver

    selection = driver_list.curselection()

    if not selection:
        messagebox.showwarning(
            "Select Driver",
            "Please select a driver first."
        )
        return False

    matches = get_filtered_drivers()

    if selection[0] >= len(matches):
        return False

    selected_driver = matches[selection[0]]

    status_var.set(
        "Selected: " + os.path.basename(selected_driver)
    )
    return True

def install_driver():
    if not choose_driver():
        return

    if not sys.platform.startswith("win"):
        messagebox.showinfo(
            "Windows Required",
            "Driver installation requires Windows."
        )
        return

    answer = messagebox.askyesno(
        "Install Driver",
        "Install this selected driver?\n\n"
        "Administrator permission may be required.\n"
        "Only install trusted and compatible drivers."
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

        status_var.set("Driver installation command started.")

    except Exception as error:
        messagebox.showerror(
            "Installation Error",
            str(error)
        )

def add_driver_folder():
    folder = filedialog.askdirectory(
        title="Select Driver Folder"
    )

    if not folder:
        return

    destination = os.path.join(
        DRIVER_ROOT,
        selected_brand
    )
    os.makedirs(destination, exist_ok=True)

    name = os.path.basename(folder.rstrip("/\\"))
    target = os.path.join(destination, name)

    if os.path.exists(target):
        messagebox.showwarning(
            "Folder Exists",
            "This folder already exists."
        )
        return

    try:
        shutil.copytree(folder, target)
        load_drivers()

        messagebox.showinfo(
            "Success",
            "Driver folder added successfully."
        )

    except Exception as error:
        messagebox.showerror(
            "Copy Error",
            str(error)
        )

def open_official_site():
    webbrowser.open(BRANDS[selected_brand])

def open_driver_folder():
    folder = os.path.join(
        DRIVER_ROOT,
        selected_brand
    )
    os.makedirs(folder, exist_ok=True)

    if sys.platform.startswith("win"):
        os.startfile(folder)
    else:
        messagebox.showinfo(
            "Driver Folder",
            folder
        )

# USB PRINTER DETECTION
def detect_usb_printer():
    if not sys.platform.startswith("win"):
        messagebox.showinfo(
            "Windows Required",
            "USB printer detection requires Windows."
        )
        return

    try:
        powershell_command = (
            "Get-CimInstance Win32_Printer | "
            "Select-Object Name,PortName,WorkOffline | "
            "ConvertTo-Json -Compress"
        )

        result = subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-Command",
                powershell_command
            ],
            capture_output=True,
            text=True,
            timeout=25
        )

        if result.returncode != 0:
            raise Exception(
                result.stderr or "Printer query failed."
            )

        import json

        output = result.stdout.strip()

        if not output:
            messagebox.showinfo(
                "Printer Detection",
                "Windows mein koi installed printer nahi mila."
            )
            return

        printers = json.loads(output)

        if isinstance(printers, dict):
            printers = [printers]

        usb_printers = []

        for printer in printers:
            name = printer.get("Name", "Unknown")
            port = printer.get("PortName", "Unknown")
            offline = printer.get("WorkOffline", False)

            if str(port).upper().startswith("USB"):
                usb_printers.append(
                    "Printer: " + str(name)
                    + "\nPort: " + str(port)
                    + "\nOffline: " + str(offline)
                )

        if usb_printers:
            details = "\n\n".join(usb_printers)
            messagebox.showinfo(
                "USB Printers Found",
                details
            )
        else:
            messagebox.showinfo(
                "Printer Detection",
                "Koi installed USB-port printer nahi mila.\n\n"
                "Ho sakta hai printer connected na ho, "
                "ya Windows mein driver install na ho."
            )

    except Exception as error:
        messagebox.showerror(
            "Detection Error",
            str(error)
        )

# BUTTONS
buttons = tk.Frame(left, bg=WHITE)
buttons.pack(pady=10)

tk.Button(
    buttons,
    text="INSTALL DRIVER",
    bg=GREEN,
    fg=WHITE,
    width=18,
    font=("Arial", 10, "bold"),
    command=install_driver
).grid(row=0, column=0, padx=4, pady=4)

tk.Button(
    buttons,
    text="ADD DRIVER FOLDER",
    bg=BLUE,
    fg=WHITE,
    width=18,
    font=("Arial", 10, "bold"),
    command=add_driver_folder
).grid(row=0, column=1, padx=4, pady=4)

tk.Button(
    buttons,
    text="OFFICIAL DOWNLOAD",
    bg="#e4edfa",
    fg=BLUE,
    width=18,
    command=open_official_site
).grid(row=1, column=0, padx=4, pady=4)

tk.Button(
    buttons,
    text="OPEN DRIVER FOLDER",
    bg="#e4edfa",
    fg=BLUE,
    width=18,
    command=open_driver_folder
).grid(row=1, column=1, padx=4, pady=4)

tk.Button(
    buttons,
    text="DETECT USB PRINTER",
    bg=GREEN,
    fg=WHITE,
    width=39,
    font=("Arial", 10, "bold"),
    command=detect_usb_printer
).grid(row=2, column=0, columnspan=2, padx=4, pady=5)

# RIGHT PROFILE PANEL
right = tk.Frame(
    main,
    bg=LIGHT,
    bd=1,
    relief="solid",
    width=310
)
right.pack(side="right", fill="y", padx=(6, 0))
right.pack_propagate(False)

tk.Label(
    right,
    text="BABAR MOBILE",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 18, "bold"),
    pady=12
).pack(fill="x")

# LOGO
try:
    from PIL import Image, ImageTk

    logo_path = resource_path("babar_logo.png")

    if os.path.exists(logo_path):
        logo_img = Image.open(logo_path)
        logo_img.thumbnail((220, 150))
        logo_photo = ImageTk.PhotoImage(logo_img)

        logo_label = tk.Label(
            right,
            image=logo_photo,
            bg=LIGHT
        )
        logo_label.image = logo_photo
        logo_label.pack(pady=7)

except Exception:
    pass

# OWNER PHOTO
photo_label = tk.Label(
    right,
    text="BABAR NAZEER",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 14, "bold"),
    width=22,
    height=7
)
photo_label.pack(padx=15, pady=7)

try:
    from PIL import Image, ImageTk

    photo_path = resource_path("babar.png")

    if os.path.exists(photo_path):
        img = Image.open(photo_path)
        img.thumbnail((180, 180))
        photo = ImageTk.PhotoImage(img)

        photo_label.configure(
            image=photo,
            text=""
        )
        photo_label.image = photo

except Exception:
    pass

tk.Label(
    right,
    text=SHOP,
    bg=LIGHT,
    fg=BLUE,
    font=("Arial", 11, "bold"),
    wraplength=260,
    justify="center"
).pack(padx=10, pady=5)

tk.Label(
    right,
    text=LOCATION,
    bg=LIGHT,
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(pady=5)

tk.Label(
    right,
    text="WhatsApp: " + PHONE,
    bg=LIGHT,
    fg=GREEN,
    font=("Arial", 11, "bold")
).pack(pady=5)

tk.Button(
    right,
    text="CONTACT ON WHATSAPP",
    bg=GREEN,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    command=lambda: webbrowser.open(
        "https://wa.me/92" + PHONE[1:]
    )
).pack(pady=8)

tk.Label(
    right,
    text="DEVELOPER",
    bg=LIGHT,
    fg=BLUE,
    font=("Arial", 10, "bold")
).pack(pady=(10, 3))

tk.Label(
    right,
    text=DEVELOPER,
    bg=LIGHT,
    fg=BLUE,
    font=("Arial", 16, "bold")
).pack()

tk.Label(
    right,
    text="Your Trusted Tech Partner!",
    bg=LIGHT,
    fg=GREEN,
    font=("Arial", 10, "italic")
).pack(pady=10)

# FOOTER
tk.Label(
    root,
    text=(
        "BABAR PRINTER DRIVER HUB  |  "
        "Windows 7 / 10 / 11  |  "
        "Developed by Babar Nazeer"
    ),
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 9, "bold"),
    pady=10
).pack(fill="x")

search_var.trace_add("write", update_search)
windows_box.bind(
    "<<ComboboxSelected>>",
    update_search
)

select_brand("HP")

root.mainloop()
