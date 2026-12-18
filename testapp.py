
%%writefile app.py
import streamlit as st

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="LOST AND FOUND SYSTEM",
    page_icon="🔎"
)

# สร้างพื้นที่เก็บข้อมูล
if "items" not in st.session_state:
    st.session_state.items = []

# หัวข้อเว็บไซต์
st.title("🔎 LOST AND FOUND SYSTEM")
st.write("ระบบแจ้งของหายและแจ้งพบของ")

st.divider()

# เมนูหลัก
menu = st.selectbox(
    "เลือกเมนูการใช้งาน",
    [
        "แจ้งของหาย",
        "แจ้งพบของ",
        "รายการของหายและของที่พบ"
    ]
)

# =========================
# เมนูแจ้งของหาย
# =========================
if menu == "แจ้งของหาย":

    st.subheader("📝 แบบฟอร์มแจ้งของหาย")

    name = st.text_input("ชื่อผู้แจ้ง")
    phone = st.text_input("เบอร์โทรศัพท์")
    item = st.text_input("ชื่อสิ่งของที่หาย")

    category = st.selectbox(
        "ประเภทสิ่งของ",
        [
            "อุปกรณ์การเรียน",
            "อุปกรณ์อิเล็กทรอนิกส์",
            "ของใช้ส่วนตัว",
            "กระเป๋า",
            "อื่น ๆ"
        ]
    )

    location = st.text_input("สถานที่ที่ทำหาย")
    date = st.date_input("วันที่ทำหาย")
    detail = st.text_area("รายละเอียดเพิ่มเติม")

    if st.button("ยืนยันการแจ้งของหาย"):

        if name.strip() == "" or phone.strip() == "" or item.strip() == "" or location.strip() == "":
            st.error("กรุณากรอกข้อมูลให้ครบถ้วน")

        else:
            st.session_state.items.append({
                "type": "ของหาย",
                "name": name,
                "phone": phone,
                "item": item,
                "category": category,
                "location": location,
                "date": str(date),
                "detail": detail,
                "status": "กำลังตามหา"
            })

            st.success("แจ้งของหายเรียบร้อยแล้ว!")

# =========================
# เมนูแจ้งพบของ
# =========================
elif menu == "แจ้งพบของ":

    st.subheader("📦 แบบฟอร์มแจ้งพบของ")

    name = st.text_input("ชื่อผู้พบ")
    phone = st.text_input("เบอร์โทรศัพท์")
    item = st.text_input("ชื่อสิ่งของที่พบ")

    location = st.text_input("สถานที่ที่พบ")
    date = st.date_input("วันที่พบของ")
    detail = st.text_area("รายละเอียดสิ่งของ")

    if st.button("ยืนยันการแจ้งพบของ"):

        if name.strip() == "" or phone.strip() == "" or item.strip() == "" or location.strip() == "":
            st.error("กรุณากรอกข้อมูลให้ครบถ้วน")

        else:
            st.session_state.items.append({
                "type": "ของที่พบ",
                "name": name,
                "phone": phone,
                "item": item,
                "category": "ของที่พบ",
                "location": location,
                "date": str(date),
                "detail": detail,
                "status": "รอเจ้าของมาติดต่อ"
            })

            st.success("แจ้งพบของเรียบร้อยแล้ว!")

# =========================
# เมนูแสดงรายการ
# =========================
elif menu == "รายการของหายและของที่พบ":

    st.subheader("📋 รายการของหายและของที่พบ")

    if len(st.session_state.items) == 0:

        st.info("ยังไม่มีรายการแจ้งของหายหรือแจ้งพบของ")

    else:

        for i, data in enumerate(st.session_state.items):

            with st.expander(
                f"{i+1}. {data['item']} ({data['type']})"
            ):

                st.write("ประเภทการแจ้ง:", data["type"])
                st.write("ชื่อผู้แจ้ง:", data["name"])
                st.write("เบอร์โทรศัพท์:", data["phone"])
                st.write("สิ่งของ:", data["item"])
                st.write("ประเภทสิ่งของ:", data["category"])
                st.write("สถานที่:", data["location"])
                st.write("วันที่:", data["date"])
                st.write("รายละเอียด:", data["detail"])
                st.write("สถานะ:", data["status"])

st.divider()

st.caption("LOST AND FOUND SYSTEM | ระบบแจ้งของหาย")
