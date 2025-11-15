# Baccarat Neon

แอป Tkinter สำหรับบันทึกผลบาคาร่าและสรุปสถิติ พร้อมธีม Neon สลับภาษา TH/EN แนะนำแนวโน้มถัดไป แสดงความแม่นยำ และล็อกขนาดหน้าต่างให้คงที่

## Description
Baccarat Neon — Tkinter baccarat tracker with Neon UI, TH/EN toggle, next-move suggestions, accuracy stats, and a fixed-size window.

## ภาพหน้าจอ (Screenshots)
TH UI  
![Baccarat Neon - TH](image_th.png)

EN UI  
![Baccarat Neon - EN](image_en.png)

## คุณสมบัติ
- กระดานผล 6×18 แสดงจุด `P/B/T`
- สลับภาษา TH/EN ผ่านปุ่มบนหัวข้อ
- แนะนำผลถัดไปจากรูปแบบที่ผ่านมา พร้อมเปอร์เซ็นต์ความมั่นใจ
- บันทึกผลการทาย (ถูก/ผิด) และผลเงินจริง (ได้/เสีย)
- แสดงความแม่นยำรวมและสถิติละเอียด
- ล็อกขนาดหน้าต่าง เพื่อให้ UI คงที่

## การติดตั้ง
- Python 3.8+ (พร้อม `tkinter`)
- ดาวน์โหลดโปรเจ็กต์แล้วเปิดโฟลเดอร์

## การใช้งาน
```bash
python main.py
```
- ปุ่ม `PLAYER (P)`, `TIE (T)`, `BANKER (B)` เพื่อบันทึกผล
- `ลบล่าสุด` เพื่อย้อนกลับ, `เริ่มต้นใหม่` เพื่อล้างข้อมูล
- `แสดงสถิติละเอียด` เพื่อดูสรุปผลและความแม่นยำ
- คีย์ลัด: `p` = Player, `b` = Banker, `t` = Tie, `Backspace` = ลบล่าสุด

## หมายเหตุ
- หากภาพไม่แสดงบน GitHub ให้ตรวจสอบว่าไฟล์ภาพอยู่ในรากโปรเจ็กต์และชื่อไฟล์ตรงตาม README (`image_th.png`, `image_en.png`)
- `main.py` แอปหลักและ UI
- `image_th.png` ภาพหน้าจอภาษาไทย
- `image_en.png` ภาพหน้าจอภาษาอังกฤษ
- `README.md` คำอธิบายโปรเจ็กต์