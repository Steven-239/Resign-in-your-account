import tkinter as tk
import random
import threading
import time
import winsound

def play_sound():
    winsound.Beep(1000, 500)  # Startup beep

def hacker_simulation():
    root = tk.Tk()
    root.title("SYSTEM BREACH!")
    root.attributes("-fullscreen", True)
    root.configure(bg="black")

    # Block all keys except Ctrl to exit
    def block_keys(event):
        if event.keysym == "Control_L" or event.keysym == "Control_R":
            root.destroy()
    root.bind_all("<Key>", block_keys)

    # Header
    header = tk.Label(root, text="YOUR SYSTEM HAS BEEN COMPROMISED!", fg="lime", bg="black", font=("Courier", 36, "bold"))
    header.pack(pady=20)

    # Main message
    main_msg = tk.Label(root, text="Your desktop files are being archived and uploaded to Cloud Share.\nIn 15 seconds, files will be copied.\nAll browsing and chat history will be uploaded.", fg="white", bg="black", font=("Courier", 20))
    main_msg.pack(pady=10)

    # Countdown
    countdown_label = tk.Label(root, text="Time left: 15 seconds", fg="red", bg="black", font=("Courier", 28, "bold"))
    countdown_label.pack(pady=10)

    # IP and Location
    info_label = tk.Label(root, text="IP Address: 192.168.45.123 | Location: Seremban, Malaysia", fg="yellow", bg="black", font=("Courier", 20))
    info_label.pack(pady=10)

    # Password cracking
    password_label = tk.Label(root, text="Cracking admin password: [........]", fg="cyan", bg="black", font=("Courier", 24))
    password_label.pack(pady=10)

    # Text area for code stream
    text_area = tk.Text(root, bg="black", fg="lime", font=("Courier", 14))
    text_area.pack(expand=True, fill="both")

    # Dynamic code stream
    def update_text():
        while True:
            if not text_area.winfo_exists():
                break  # Stop thread if widget is destroyed
            random_line = "".join(random.choice("01ABCDEFGHIJKLMNOPQRSTUVWXYZ") for _ in range(80))
            text_area.insert("end", random_line + "\n")
            text_area.see("end")
            time.sleep(0.05)

    threading.Thread(target=update_text, daemon=True).start()

    # Countdown timer
    def countdown():
        time_left = 15
        while time_left >= 0:
            countdown_label.config(text=f"Time left: {time_left} seconds")
            time.sleep(1)
            time_left -= 1
        # Switch to black screen with red warning
        for widget in root.winfo_children():
            widget.destroy()
        root.config(cursor="none")  # Hide mouse cursor
        warning_label = tk.Label(root, text="SYSTEM LOCKED!\nYour informations are being sent on the internet.", fg="red", bg="black", font=("Courier", 48, "bold"))
        warning_label.pack(expand=True)
        # Flashing effect
        def flash():
            while True:
                if not warning_label.winfo_exists():
                    break
                warning_label.config(fg="black")
                time.sleep(0.5)
                warning_label.config(fg="red")
                time.sleep(0.5)
        threading.Thread(target=flash, daemon=True).start()

    threading.Thread(target=countdown, daemon=True).start()

    # Password cracking animation
    def crack_password():
        target = "ADMIN123"
        guess = ["." for _ in target]
        for i in range(len(target)):
            if not password_label.winfo_exists():
                break
            guess[i] = target[i]
            password_label.config(text=f"Cracking admin password: [{''.join(guess)}]")
            time.sleep(0.5)
        if password_label.winfo_exists():
            password_label.config(text=f"Password cracked: [{target}]")

    threading.Thread(target=crack_password, daemon=True).start()

    play_sound()  # Play startup sound
    root.mainloop()

if __name__ == "__main__":
    hacker_simulation()