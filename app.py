import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="BOOKING MISUIC FEASTIVAY",
    page_icon="🎫"
)

#กำหนดราคาตั๋ว
prices = {
    "Standard":100,
    "VIP":250,
    "Premium":400
}

#แสดงหัวข้อเว็บไวต์
st.title("🎫BOOKING MISUIC FEASTIVAY")
st.write("ระบบจำหน่ายตั๋วออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("ประเภทตั๋ว")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Standard")
  st.write("100 บาท")

with col1:
  st.info("VIP")
  st.write("250 บาท")

with col1:
  st.info("Premium")
  st.write("400 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ใช้")
ticket = st.selectbox(
    "เลือกประเภทตั๋ว"
    ["Standard", "VIP", "Premium"]
)
quantity = st.number_input(
    "จำนวนตั๋ว", 
    min_value = 1,
    max_value = 10,
    value = 1
)

#คำนวนราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อตั๋ว: ", price, "บาท")
st.write("จำนวน: ", quantity, "ใบ")
st.subheader(f"ยอดรวม{total:,}บาท")

#การยืนยันคำสั่งซื่อ
if st.button("ยืนยัยการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("คำสั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheaber("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ: ", name)
    st.write("ประเภทตั๋ว: ", ticket)
    st.write("จำนวน: ", quantity, "ใบ")
    st.write("ราคาต่อตั๋ว: ", price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING MISUIC FEASTIVAY")
