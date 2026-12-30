
import os
import sys
import json
import platform
import webbrowser
import subprocess
import shutil
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

APP_NAME = "BABAR PRINTER DRIVER HUB"
PHONE = "03056673257"
SHOP = "BABAR MOBILE & COMPUTER REPAIRING CENTER"
LOCATION = "57 GD SAHIWAL"
DEVELOPER = "BABAR NAZEER"

BLUE = "#123f85"
DARK_BLUE = "#092b62"
LIGHT = "#eaf3ff"
WHITE = "#ffffff"
GREEN = "#16864a"
GOLD = "#f0b323"
RED = "#c93636"

BRANDS = {
    "HP": "https://support.hp.com/drivers",
    "CANON": "https://www.canon-europe.com/support/",
    "EPSON": "https://www.epson.com/support/",
    "BROTHER": "https://support.brother.com/",
    "SAMSUNG": "https://support.hp.com/drivers/printers",
    "XEROX": "https://www.xerox.com/en-us/support",
    "RICOH": "https://www.ricoh.com/support",
    "KYOCERA": "https://www.kyoceradocumentsolutions.com/",
    "LEXMARK": "https://support.lexmark.com/",
    "DELL": "https://www.dell.com/support/home/",
    "ZEBRA": "https://www.zebra.com/us/en/support-downloads.html",
    "PANTUM": "https://global.pantum.com/support/"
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

os.makedirs(DRIVER_ROOT, exist_ok=True)

selected_brand = "HP"
driver_files = []
filtered_files = []
selected_driver = None
installing = False


root = tk.Tk()
root.title(APP_NAME)
root.geometry("1200x780")
root.minsize(950, 650)
root.configure(bg=LIGHT)


# ---------------- HEADER ----------------

header = tk.Frame(root, bg=BLUE, height=70)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="BABAR PRINTER DRIVER HUB",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 21, "bold")
).pack(side="left", padx=20, pady=17)

tk.Label(
    header,
    text="PROFESSIONAL EDITION  |  WINDOWS 7 / 10 / 11",
    bg=BLUE,
    fg=GOLD,
    font=("Arial", 10, "bold")
).pack(side="right", padx=20)


# ---------------- MAIN AREA ----------------

main = tk.Frame(root, bg=LIGHT)
main.pack(fill="both", expand=True, padx=12, pady=12)

left = tk.Frame(main, bg=WHITE, bd=1, relief="solid")
left.pack(side="left", fill="both", expand=True, padx=(0, 7))

right = tk.Frame(
    main,
    bg=LIGHT,
    bd=1,
    relief="solid",
    width=290
)
right.pack(side="right", fill="y")
right.pack_propagate(False)


# ---------------- LEFT TITLE ----------------

tk.Label(
    left,
    text="PRINTER DRIVER CENTER",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 18, "bold")
).pack(pady=(14, 8))


# ---------------- BRAND SELECTION ----------------

tk.Label(
    left,
    text="SELECT PRINTER COMPANY",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 10, "bold")
).pack()

brand_frame = tk.Frame(left, bg=WHITE)
brand_frame.pack(pady=8)

brand_buttons = {}


# ---------------- STATUS ----------------

status_var = tk.StringVar(
    value="Ready - Select Printer Company"
)

def set_status(message):
    status_var.set(message)
    root.update_idletasks()


# ---------------- WINDOWS FILTER ----------------

filter_frame = tk.Frame(left, bg=WHITE)
filter_frame.pack(fill="x", padx=15, pady=5)

tk.Label(
    filter_frame,
    text="Windows Version:",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 10, "bold")
).pack(side="left", padx=5)

windows_var = tk.StringVar(value="All Windows")

windows_box = ttk.Combobox(
    filter_frame,
    textvariable=windows_var,
    values=[
        "All Windows",
        "Windows 7",
        "Windows 10",
        "Windows 11"
    ],
    state="readonly",
    width=18
)
windows_box.pack(side="left", padx=5)


# ---------------- SEARCH ----------------

search_frame = tk.Frame(left, bg=WHITE)
search_frame.pack(fill="x", padx=15, pady=5)

tk.Label(
    search_frame,
    text="Search Model:",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 10, "bold")
).pack(side="left", padx=5)

search_var = tk.StringVar()

search_entry = tk.Entry(
    search_frame,
    textvariable=search_var,
    font=("Arial", 11),
    relief="solid",
    bd=1
)
search_entry.pack(side="left", fill="x", expand=True, padx=5)


# ---------------- DRIVER LIST ----------------

tk.Label(
    left,
    text="AVAILABLE OFFLINE DRIVERS (.INF)",
    bg=WHITE,
    fg=BLUE,
    font=("Arial", 12, "bold")
).pack(pady=6)

list_frame = tk.Frame(left, bg=WHITE)
list_frame.pack(fill="both", expand=True, padx=15, pady=5)

driver_list = tk.Listbox(
    list_frame,
    font=("Arial", 10),
    bg="#f5f8ff",
    fg="#142b4c",
    selectbackground=BLUE,
    selectforeground=WHITE,
    activestyle="dotbox",
    height=9
)

scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=driver_list.yview
)

driver_list.configure(yscrollcommand=scrollbar.set)

driver_list.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")


# ---------------- DRIVER FUNCTIONS ----------------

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

        searchable = (
            display + " " + path
        ).lower()

        if query and query not in searchable:
            continue

        if version != "all windows":
            version_number = version.replace("windows ", "")

            if (
                "win" + version_number not in searchable
                and "windows " + version_number not in searchable
                and "windows" + version_number not in searchable
            ):
                continue

        results.append(path)

    return results


def update_search(*args):
    global filtered_files

    driver_list.delete(0, tk.END)
    filtered_files = get_filtered_drivers()

    for path in filtered_files:
        display = (
            os.path.basename(os.path.dirname(path))
            + " / "
            + os.path.basename(path)
        )
        driver_list.insert(tk.END, display)

    set_status(
        f"{len(filtered_files)} offline driver(s) found"
    )


def load_drivers():
    global driver_files, selected_driver

    selected_driver = None
    driver_files = []
    driver_list.delete(0, tk.END)

    folder = os.path.join(DRIVER_ROOT, selected_brand)

    os.makedirs(folder, exist_ok=True)

    for current, dirs, files in os.walk(folder):
        for filename in files:
            if filename.lower().endswith(".inf"):
                driver_files.append(
                    os.path.join(current, filename)
                )

    update_search()

    if not driver_files:
        set_status(
            f"No offline drivers in Drivers/{selected_brand}. "
            "Use ADD DRIVER FOLDER."
        )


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
        font=("Arial", 9, "bold"),
        width=9,
        relief="flat",
        cursor="hand2",
        command=lambda b=brand: select_brand(b)
    )

    btn.pack(side="left", padx=3, pady=3)
    brand_buttons[brand] = btn


def choose_driver():
    global selected_driver

    selection = driver_list.curselection()

    if not selection:
        messagebox.showwarning(
            "Select Driver",
            "Please select a driver first."
        )
        return False

    if selection[0] >= len(filtered_files):
        return False

    selected_driver = filtered_files[selection[0]]

    set_status(
        "Selected: " + os.path.basename(selected_driver)
    )

    return True


# ---------------- INSTALL DRIVER ----------------

def install_finished(process):
    global installing

    installing = False

    try:
        output = process.communicate()
        code = process.returncode

        if code == 0:
            set_status("Driver installation completed.")
            messagebox.showinfo(
                "Installation Complete",
                "Driver installation command completed.\n\n"
                "If required, restart Windows and check "
                "the printer."
            )
        else:
            error = ""

            if output:
                error = (
                    output[0] or output[1] or ""
                )[-1500:]

            set_status("Driver installation returned an error.")

            messagebox.showerror(
                "Installation Result",
                "Installation did not complete successfully.\n\n"
                "Exit Code: " + str(code)
                + "\n\n" + error
            )

    except Exception as error:
        messagebox.showerror(
            "Installation Error",
            str(error)
        )


def install_driver():
    global installing

    if installing:
        messagebox.showinfo(
            "Installation",
            "A driver installation is already running."
        )
        return

    if not choose_driver():
        return

    if not sys.platform.startswith("win"):
        messagebox.showinfo(
            "Windows Required",
            "Driver installation requires Windows."
        )
        return

    answer = messagebox.askyesno(
        "Install Printer Driver",
        "Selected Driver:\n\n"
        + selected_driver
        + "\n\n"
        "Administrator permission may be required.\n"
        "Only install trusted, compatible drivers.\n\n"
        "Continue?"
    )

    if not answer:
        return

    try:
        version = platform.release()

        if version == "7":
            command = [
                "pnputil.exe",
                "-i",
                "-a",
                selected_driver
            ]
        else:
            command = [
                "pnputil.exe",
                "/add-driver",
                selected_driver,
                "/install"
            ]

        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            creationflags=(
                subprocess.CREATE_NO_WINDOW
                if hasattr(subprocess, "CREATE_NO_WINDOW")
                else 0
            )
        )

        installing = True
        set_status("Installing driver... Please wait.")

        def monitor():
            process.wait()
            root.after(
                0,
                lambda: install_finished(process)
            )

        threading.Thread(
            target=monitor,
            daemon=True
        ).start()

    except Exception as error:
        installing = False
        messagebox.showerror(
            "Installation Error",
            str(error)
        )


# ---------------- ADD DRIVER FOLDER ----------------

def add_driver_folder():
    folder = filedialog.askdirectory(
        title="Select Extracted Printer Driver Folder"
    )

    if not folder:
        return

    has_inf = False

    for current, dirs, files in os.walk(folder):
        if any(f.lower().endswith(".inf") for f in files):
            has_inf = True
            break

    if not has_inf:
        messagebox.showwarning(
            "No INF Driver",
            "Selected folder does not contain any .inf file.\n\n"
            "Please extract the driver ZIP first."
        )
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
            "A folder with this name already exists."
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


# ---------------- OPEN OFFICIAL WEBSITE ----------------

def open_official_site():
    webbrowser.open(BRANDS[selected_brand])


def open_driver_folder():
    folder = os.path.join(
        DRIVER_ROOT,
        selected_brand
    )

    os.makedirs(folder, exist_ok=True)

    try:
        if sys.platform.startswith("win"):
            os.startfile(folder)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", folder])
        else:
            subprocess.Popen(["xdg-open", folder])

    except Exception as error:
        messagebox.showerror(
            "Folder Error",
            str(error)
        )


# ---------------- USB PRINTER DETECTION ----------------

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
            "Select-Object Name,PortName,WorkOffline,DriverName | "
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

        output = result.stdout.strip()

        if not output:
            messagebox.showinfo(
                "Printer Detection",
                "No installed printers were found in Windows."
            )
            return

        printers = json.loads(output)

        if isinstance(printers, dict):
            printers = [printers]

        usb_printers = []

        for printer in printers:
            name = printer.get("Name", "Unknown")
            port = printer.get("PortName", "Unknown")
            driver = printer.get("DriverName", "Unknown")
            offline = printer.get("WorkOffline", False)

            if str(port).upper().startswith("USB"):
                usb_printers.append(
                    "Printer: " + str(name)
                    + "\nPort: " + str(port)
                    + "\nDriver: " + str(driver)
                    + "\nOffline: " + str(offline)
                )

        if usb_printers:
            messagebox.showinfo(
                "USB Printers Found",
                "\n\n".join(usb_printers)
            )
        else:
            messagebox.showinfo(
                "USB Printer Detection",
                "No installed printer using a USB port was found.\n\n"
                "Connect the printer and install its driver first."
            )

    except Exception as error:
        messagebox.showerror(
            "Detection Error",
            str(error)
        )


# ---------------- OPEN PRINTER SETTINGS ----------------

def open_printer_settings():
    if not sys.platform.startswith("win"):
        return

    try:
        subprocess.Popen([
            "rundll32.exe",
            "shell32.dll,SHHelpShortcuts_RunDLL",
            "PrintersFolder"
        ])
    except Exception as error:
        messagebox.showerror(
            "Printer Settings",
            str(error)
        )


# ---------------- LEFT BUTTONS ----------------

buttons = tk.Frame(left, bg=WHITE)
buttons.pack(pady=12)

def make_button(parent, text, command, color=BLUE, width=20):
    return tk.Button(
        parent,
        text=text,
        bg=color,
        fg=WHITE,
        width=width,
        font=("Arial", 9, "bold"),
        relief="flat",
        cursor="hand2",
        activebackground=DARK_BLUE,
        activeforeground=WHITE,
        command=command
    )


make_button(
    buttons,
    "INSTALL DRIVER",
    install_driver,
    GREEN
).grid(row=0, column=0, padx=5, pady=5)

make_button(
    buttons,
    "ADD DRIVER FOLDER",
    add_driver_folder
).grid(row=0, column=1, padx=5, pady=5)

make_button(
    buttons,
    "OFFICIAL DOWNLOAD",
    open_official_site
).grid(row=1, column=0, padx=5, pady=5)

make_button(
    buttons,
    "OPEN DRIVER FOLDER",
    open_driver_folder
).grid(row=1, column=1, padx=5, pady=5)

make_button(
    buttons,
    "DETECT USB PRINTER",
    detect_usb_printer,
    GREEN,
    43
).grid(row=2, column=0, columnspan=2, padx=5, pady=5)

make_button(
    buttons,
    "WINDOWS PRINTER SETTINGS",
    open_printer_settings,
    "#536b89",
    43
).grid(row=3, column=0, columnspan=2, padx=5, pady=5)


# ---------------- STATUS BAR ----------------

status_frame = tk.Frame(left, bg="#dceaff")
status_frame.pack(fill="x", side="bottom", padx=8, pady=8)

tk.Label(
    status_frame,
    textvariable=status_var,
    bg="#dceaff",
    fg=GREEN,
    font=("Arial", 9, "bold"),
    anchor="w",
    wraplength=650
).pack(fill="x", padx=8, pady=7)


# ---------------- RIGHT PROFILE PANEL ----------------

tk.Label(
    right,
    text="BABAR MOBILE",
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 18, "bold"),
    pady=13
).pack(fill="x")


# LOGO

try:
    from PIL import Image, ImageTk

    logo_path = resource_path("babar_logo.png")

    if os.path.exists(logo_path):
        logo_img = Image.open(logo_path)
        logo_img.thumbnail((220, 140))

        logo_photo = ImageTk.PhotoImage(logo_img)

        logo_label = tk.Label(
            right,
            image=logo_photo,
            bg=LIGHT
        )

        logo_label.image = logo_photo
        logo_label.pack(pady=8)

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

photo_label.pack(padx=15, pady=8)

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


make_button(
    right,
    "CONTACT ON WHATSAPP",
    lambda: webbrowser.open(
        "https://wa.me/92" + PHONE[1:]
    ),
    GREEN,
    24
).pack(pady=9)


tk.Label(
    right,
    text="DEVELOPER",
    bg=LIGHT,
    fg=BLUE,
    font=("Arial", 10, "bold")
).pack(pady=(12, 3))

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


# ---------------- FOOTER ----------------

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


# ---------------- SEARCH EVENTS ----------------

search_var.trace_add(
    "write",
    update_search
)

windows_box.bind(
    "<<ComboboxSelected>>",
    update_search
)

select_brand("HP")

root.mainloop()
