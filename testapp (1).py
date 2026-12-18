#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="ระบบช่วยแพ็คสินค้าและคำนวณค่าจัดส่งออนไลน์",
    page_icon="🎟️"
)

#กำหนดค่าจัดส่งตามขนาดกล่อง/รูปแบบการแพ็ค
prices = {
    "กล่องเล็ก":100,
    "กล่องกลาง":250,
    "กล่องใหญ่":400
}

#แสดงหัวข้อเว็บไซต์
st.title("🎟️ ระบบช่วยแพ็คสินค้าและคำนวณค่าจัดส่งออนไลน์")
st.write("ระบบช่วยเลือกขนาดกล่องแพ็คสินค้าและคำนวณค่าจัดส่งออนไลน์")

st.divider()

#แสดงประเภทการแพ็ค/กล่อง
st.subheader("ประเภทกล่องแพ็คสินค้า")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("กล่องเล็ก(S)")
  st.write("100 บาท")

with col2:
  st.info("กล่องกลาง(M)")
  st.write("250 บาท")

with col3:
  st.info("กล่องใหญ่(L)")
  st.write("400 บาท")

st.divider()

#แบบฟอร์มบันทึกการแพ็คและส่ง
st.subheader("แบบฟอร์มแพ็คสินค้าและคำนวณค่าจัดส่ง")
name = st.text_input("ชื่อผู้รับ/ผู้ส่ง")
ticket = st.selectbox(
    "เลือกขนาดกล่อง",
    ["กล่องเล็ก","กล่องกลาง","กล่องใหญ่"]
)
quantity = st.number_input(
    "จำนวนกล่อง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคา
price = prices[ticket]
total = price * quantity

st.write("ค่าบรรจุภัณฑ์: ",price,"บาท")
st.write("จำนวน: ",quantity,"กล่อง")
st.subheader(f"จำนวน{total:,}บาท")
st.divider()
#การยืนยันการจัดสั่ง
if st.button("ยืนยันการจัดส่ง"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ส่ง/ผู้รับ")
  else:
    st.success("บันทึกข้อมูลการจัดส่งสำเร็จแล้ว!")

    st.subheader("สรุปรายการจัดส่ง")

    st.write("ชื่อผู้ส่ง/ผู้รับ:",name)
    st.write("ขนาดกล่อง:",ticket)
    st.write("จำนวน:",quantity,"ใบ")
    st.write("ราคาต่อกล่อง:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("ONLINE DELIVERY")
