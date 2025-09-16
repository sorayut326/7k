import tkinter as tk

# -------------------------
# กำหนดข้อมูลนักเรียน
# -------------------------
student_info = {
    "ชื่อ-นามสกุล": "สรยุทธ บุตรวงค์",
    "ชื่อเล่น": "เล่",
    "ห้องเรียน": "ม.5/8",
    "แผนการเรียน": "วิทย์-คณิต",
    "อยากเรียนคณะ": "วิศวกรรมศาสตร์"
}

# -------------------------
# ฟังก์ชันนับถอยหลัง
# -------------------------
def countdown(time_left):
    if time_left > 0:
        label.config(text=f"เหลือเวลา: {time_left} วินาที")
        root.after(1000, countdown, time_left - 1)
    else:
        show_info()

# -------------------------
# ฟังก์ชันแสดงข้อมูล
# -------------------------
def show_info():
    info_text = ""
    for key, value in student_info.items():
        info_text += f"{key}: {value}\n"
    label.config(text=info_text)

# -------------------------
# GUI หลัก
# -------------------------
root = tk.Tk()
root.title("โปรแกรมนับถอยหลังและแสดงข้อมูลนักเรียน")

label = tk.Label(root, text="", font=("Arial", 18), justify="left")
label.pack(padx=20, pady=50)

# เริ่มนับถอยหลัง 10 วินาที
countdown(10)

root.mainloop()
