
import streamlit as st

# =========================
# ตั้งค่าเว็บไซต์
# =========================
st.set_page_config(
    page_title="LOST AND FOUND SYSTEM",
    page_icon="🔎",
    layout="wide"
)

# =========================
# ระบบเก็บข้อมูล
# =========================
if "items" not in st.session_state:
    st.session_state.items = []

# =========================
# หัวข้อเว็บไซต์
# =========================
st.title("🔎 LOST AND FOUND SYSTEM")
st.write("ระบบแจ้งของหายและแจ้งพบของ")
st.divider()

# =========================
# เมนูหลัก
# =========================
menu = st.sidebar.selectbox(
    "📌 เมนูการใช้งาน",
    [
        "หน้าหลัก",
        "แจ้งของหาย",
        "แจ้งพบของ",
        "รายการของหายและของที่พบ"
    ]
)

# =========================
# หน้าหลัก
# =========================
if menu == "หน้าหลัก":

    st.header("🏠 หน้าหลักระบบ")

    col1, col2, col3 = st.columns(3)

    lost = sum(
        1 for x in st.session_state.items
        if x["type"] == "ของหาย"
    )

    found = sum(
        1 for x in st.session_state.items
        if x["type"] == "ของที่พบ"
    )

    total = len(st.session_state.items)

    col1.metric("🔍 แจ้งของหาย", lost)
    col2.metric("📦 แจ้งพบของ", found)
    col3.metric("📋 รายการทั้งหมด", total)

    st.info(
        "ยินดีต้อนรับสู่ระบบแจ้งของหายและแจ้งพบของ "
        "สามารถเลือกเมนูด้านซ้ายเพื่อเริ่มใช้งาน"
    )

# =========================
# แจ้งของหาย
# =========================
elif menu == "แจ้งของหาย":

    st.header("📝 แบบฟอร์มแจ้งของหาย")

    with st.form("lost_form"):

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
                "เอกสาร",
                "อื่น ๆ"
            ]
        )

        location = st.text_input("สถานที่ที่ทำหาย")
        date = st.date_input("วันที่ทำหาย")
        detail = st.text_area("รายละเอียดเพิ่มเติม")

        submit = st.form_submit_button(
            "ยืนยันการแจ้งของหาย"
        )

        if submit:

            if not all([
                name.strip(),
                phone.strip(),
                item.strip(),
                location.strip()
            ]):
                st.error("กรุณากรอกข้อมูลให้ครบถ้วน")

            elif not phone.strip().isdigit():
                st.error("กรุณากรอกเบอร์โทรศัพท์เป็นตัวเลข")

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
# แจ้งพบของ
# =========================
elif menu == "แจ้งพบของ":

    st.header("📦 แบบฟอร์มแจ้งพบของ")

    with st.form("found_form"):

        name = st.text_input("ชื่อผู้พบ")
        phone = st.text_input("เบอร์โทรศัพท์")
        item = st.text_input("ชื่อสิ่งของที่พบ")

        category = st.selectbox(
            "ประเภทสิ่งของ",
            [
                "อุปกรณ์การเรียน",
                "อุปกรณ์อิเล็กทรอนิกส์",
                "ของใช้ส่วนตัว",
                "กระเป๋า",
                "เอกสาร",
                "อื่น ๆ"
            ]
        )

        location = st.text_input("สถานที่ที่พบ")
        date = st.date_input("วันที่พบของ")
        detail = st.text_area("รายละเอียดสิ่งของ")

        submit = st.form_submit_button(
            "ยืนยันการแจ้งพบของ"
        )

        if submit:

            if not all([
                name.strip(),
                phone.strip(),
                item.strip(),
                location.strip()
            ]):
                st.error("กรุณากรอกข้อมูลให้ครบถ้วน")

            elif not phone.strip().isdigit():
                st.error("กรุณากรอกเบอร์โทรศัพท์เป็นตัวเลข")

            else:
                st.session_state.items.append({
                    "type": "ของที่พบ",
                    "name": name,
                    "phone": phone,
                    "item": item,
                    "category": category,
                    "location": location,
                    "date": str(date),
                    "detail": detail,
                    "status": "รอเจ้าของมาติดต่อ"
                })

                st.success("แจ้งพบของเรียบร้อยแล้ว!")

# =========================
# รายการของหายและของที่พบ
# =========================
elif menu == "รายการของหายและของที่พบ":

    st.header("📋 รายการของหายและของที่พบ")

    search = st.text_input(
        "🔍 ค้นหาสิ่งของ",
        placeholder="กรอกชื่อสิ่งของที่ต้องการค้นหา"
    )

    status_filter = st.selectbox(
        "กรองตามสถานะ",
        [
            "ทั้งหมด",
            "กำลังตามหา",
            "รอเจ้าของมาติดต่อ",
            "ได้รับคืนแล้ว"
        ]
    )

    items = st.session_state.items

    filtered_items = [
        (i, data)
        for i, data in enumerate(items)
        if search.lower() in data["item"].lower()
        and (
            status_filter == "ทั้งหมด"
            or data["status"] == status_filter
        )
    ]

    if not filtered_items:

        st.info("ไม่พบรายการสิ่งของ")

    else:

        for i, data in filtered_items:

            with st.expander(
                f"{i + 1}. {data['item']} ({data['type']})"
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

                new_status = st.selectbox(
                    "เปลี่ยนสถานะ",
                    [
                        "กำลังตามหา",
                        "รอเจ้าของมาติดต่อ",
                        "ได้รับคืนแล้ว"
                    ],
                    index=[
                        "กำลังตามหา",
                        "รอเจ้าของมาติดต่อ",
                        "ได้รับคืนแล้ว"
                    ].index(data["status"]),
                    key=f"status_{i}"
                )

                if st.button(
                    "บันทึกสถานะ",
                    key=f"save_{i}"
                ):
                    st.session_state.items[i]["status"] = new_status
                    st.success("เปลี่ยนสถานะเรียบร้อยแล้ว!")
                    st.rerun()

                if st.button(
                    "🗑️ ลบรายการ",
                    key=f"delete_{i}"
                ):
                    st.session_state.items.pop(i)
                    st.success("ลบรายการเรียบร้อยแล้ว!")
                    st.rerun()

# =========================
# ท้ายเว็บไซต์
# =========================
st.divider()

st.caption(
    "🔎 LOST AND FOUND SYSTEM | ระบบแจ้งของหายและแจ้งพบของ"
)
