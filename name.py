import tkinter as tk

root = tk.Tk()
root.title("นับถอยหลัง")

count_label = tk.Label(root, text="", font=("Arial", 48))
count_label.pack(pady=20)

info_label = tk.Label(root, text="", font=("Arial", 20))
info_label.pack(pady=20)

def countdown(count):
    if count > 0:
        count_label.config(text=str(count))
        root.after(1000, countdown, count - 1)
    else:
        count_label.config(text="หมดเวลา!")
        show_info()

def show_info():
    info = (
        "ชื่อ - นามสกุล: นายเอกราช ลุนณี\n"
        "ชื่อเล่น: กันต์\n"
        "ห้องเรียน: ม.5/8\n"
        "แผนการเรียน: วิทย์-คณิต\n"
        "อยากเรียนคณะ: วิศวกรรมศาสตร์"
    )
    info_label.config(text=info)

countdown(10)

root.mainloop()
