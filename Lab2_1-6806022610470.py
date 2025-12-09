%%writefile DistanceCost.py
import streamlit as st

# 1. กำหนดค่าคงที่
RATE_GAS = 4  # รถยนต์ใช้น้ำมัน 4 บาท/กม.
RATE_EV = 1   # รถไฟฟ้า 1 บาท/กม.

# 2. ฟังก์ชันหลักของแอป Streamlit
def main():
    # ตั้งชื่อหัวข้อโปรแกรม
    st.title(" โปรแกรมคำนวณค่าใช้จ่ายการเดินทาง")

    # แสดงอัตราค่าใช้จ่ายให้ผู้ใช้ทราบ
    st.info(f"""
    **อัตราค่าใช้จ่าย:**
    -  รถยนต์ใช้น้ำมัน: {RATE_GAS} บาท/กม.
    -  รถไฟฟ้า: {RATE_EV} บาท/กม.
    """)

    st.divider()
    # --- ส่วนรับข้อมูล (Input) ---
    col1, col2 = st.columns(2)

    with col1:
            # รับค่าระยะทาง (กิโลเมตร)
            distance = st.number_input("ระบุระยะทาง (กิโลเมตร):", min_value=0.0, format="%.2f")

    with col2:
            # เลือกยานพาหนะ
            vehicle_type = st.radio(
                "เลือกยานพาหนะ:",
                ("รถยนต์ใช้น้ำมัน", "รถไฟฟ้า")
            )
    # --- ส่วนประมวลผลและแสดงผล (Process & Output) ---
    if st.button("คำนวณค่าใช้จ่าย", type="primary"):
        # ตรวจสอบเงื่อนไขเพื่อกำหนดอัตราค่าบริการ
        if vehicle_type == "รถยนต์ใช้น้ำมัน":
            rate = RATE_GAS
        else:
            rate = RATE_EV

        # คำนวณราคารวม
        total_cost = distance * rate

        # แสดงผลลัพธ์
        st.write("---")
        st.subheader(" สรุปผลการคำนวณ")
        st.write(f"ระยะทาง: **{distance:.2f}** กิโลเมตร")
        st.write(f"ยานพาหนะ: **{vehicle_type}** (อัตรา {rate} บาท/กม.)")
        st.success(f" **ค่าใช้จ่ายรวมทั้งสิ้น: {total_cost:.2f} บาท**")
        
if __name__ == "__main__":
    main()
