import tkinter as tk

name = "ชื่อ - นามสกุล: ชยางกูร เชื้อเจริญ"
nickname = "ชื่อเล่น: ซีน"
room = "ห้องเรียน: ม.5/8"
program = "แผนการเรียน: วิทย์ - คณิต"
faculty = "อยากเรียนคณะ: วิทยาศาสตร์"

def countdown(count):
    label.config(text=str(count))
    if count > 0:
        root.after(1000, countdown, count-1)
    else:
        label.config(
            text=f"{name}\n\n{nickname}\n\n{room}\n\n{program}\n\n{faculty}",
            justify="center",
            anchor="center",
            padx=20,
            pady=20
        )

root = tk.Tk()
root.title("Personal Info Countdown")
root.geometry("500x400")

label = tk.Label(root, font=("Arial", 24), justify="center")
label.pack(expand=True, padx=30, pady=30)

countdown(10)

root.mainloop()
