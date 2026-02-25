import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --- การตั้งค่าหน้าเว็บและดีไซน์ ---
st.set_page_config(page_title="Professional Data Analyst Dashboard", layout="wide")

# เพิ่มสีพื้นหลังและปรับปรุงรูปแบบด้วย CSS
st.markdown("""
    <style>
    /* ปรับแต่งพื้นหลังหลัก */
    .stApp {
        background: linear-gradient(to right, #f8f9fa, #e9ecef);
    }
    
    /* ปรับแต่ง Sidebar */
    [data-testid="stSidebar"] {
        background-color: #2c3e50;
    }
    [data-testid="stSidebar"] .main .block-container {
        color: white;
    }
    
    /* ปรับแต่ง Card/Container */
    div.stButton > button:first-child {
        background-color: #007bff;
        color: white;
        border-radius: 8px;
        border: none;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background-color: #0056b3;
        transform: translateY(-2px);
    }
    
    /* ปรับแต่งหัวข้อ */
    h1 {
        color: #1a1a1a;
        font-family: 'Sarabun', sans-serif;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# ส่วนหัวข้อหลัก
st.title("📊 ระบบจัดการและวิเคราะห์ข้อมูลยอดขาย (Level 4)")
st.write("โครงการทดสอบสมรรถนะรายปี: อาชีพนักวิเคราะห์ข้อมูล")

# --- ฟังก์ชันจัดการไฟล์ข้อมูล ---
def load_data():
    file_path = 'sales_data.csv'
    if not os.path.exists(file_path):
        initial_data = pd.DataFrame({
            "Date": ["2023-01-15", "2023-01-20"],
            "Product_ID": ["P001", "P002"],
            "Product Name": ["Laptop", "Mouse"],
            "Category": ["IT", "IT"],
            "Quantity": [10, 50],
            "Unit Price": [25000, 500],
            "Region": ["North", "South"]
        })
        initial_data.to_csv(file_path, index=False)
    return pd.read_csv(file_path)

df = load_data()

# --- เมนู Sidebar (ปรับปรุงหัวข้อ) ---
st.sidebar.markdown("<h2 style='color: white;'>🧭 เมนูหลัก</h2>", unsafe_allow_html=True)
menu = st.sidebar.radio("", [
    "0. จัดการข้อมูล (เพิ่ม/ลบ)",
    "1. ตรวจสอบคุณภาพข้อมูล", 
    "2. ทำความสะอาดข้อมูล", 
    "3. วิเคราะห์ข้อมูล",
    "4. ความปลอดภัยข้อมูล",
    "5. การแสดงผลข้อมูล (Visualization)"
])

# --- ส่วนที่ 0: จัดการข้อมูล ---
if menu == "0. จัดการข้อมูล (เพิ่ม/ลบ)":
    st.header("📂 จัดการฐานข้อมูล (Manage Data)")
    
    with st.container():
        st.subheader("➕ เพิ่มข้อมูลยอดขายใหม่")
        with st.form("add_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            new_date = c1.date_input("วันที่ขาย")
            new_id = c2.text_input("รหัสสินค้า")
            new_name = c3.text_input("ชื่อสินค้า")
            new_cat = c1.selectbox("หมวดหมู่", ["IT", "Furniture", "Electronics"])
            new_qty = c2.number_input("จำนวน", min_value=1)
            new_price = c3.number_input("ราคาต่อหน่วย", min_value=1)
            new_reg = c1.selectbox("ภูมิภาค", ["North", "South", "Central", "East", "West"])
            
            if st.form_submit_button("บันทึกข้อมูล"):
                new_row = pd.DataFrame([[str(new_date), new_id, new_name, new_cat, new_qty, new_price, new_reg]], 
                                     columns=df.columns)
                df = pd.concat([df, new_row], ignore_index=True)
                df.to_csv('sales_data.csv', index=False)
                st.success("บันทึกข้อมูลสำเร็จ!")
                st.rerun()

    st.divider()

    with st.container():
        st.subheader("🗑️ ลบข้อมูลที่ไม่ต้องการ")
        st.dataframe(df, use_container_width=True)
        delete_idx = st.number_input("ระบุเลขลำดับที่ต้องการลบ", min_value=0, max_value=len(df)-1, step=1)
        if st.button("ยืนยันการลบ"):
            df = df.drop(df.index[delete_idx])
            df.to_csv('sales_data.csv', index=False)
            st.warning("ลบข้อมูลเรียบร้อยแล้ว")
            st.rerun()

# --- ส่วนที่ 1: ตรวจสอบคุณภาพ ---
elif menu == "1. ตรวจสอบคุณภาพข้อมูล":
    st.header("🔍 1. ตรวจสอบคุณภาพข้อมูล (Verify Data Quality)")
    
    if st.button("เริ่มการประมวลผลเชิงลึกรายบรรทัด"):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### ❓ Missing Values")
            null_rows = df[df.isnull().any(axis=1)]
            if not null_rows.empty:
                st.error(f"ตรวจพบข้อมูลไม่สมบูรณ์ {len(null_rows)} แถว")
                st.dataframe(null_rows)
            else:
                st.success("ข้อมูลทุกแถวครบถ้วน")

        with col2:
            st.markdown("### 👯 ข้อมูลซ้ำ (Duplicates)")
            duplicate_rows = df[df.duplicated(keep=False)]
            if not duplicate_rows.empty:
                st.warning(f"พบข้อมูลซ้ำ {len(df[df.duplicated()])} รายการ")
                st.dataframe(duplicate_rows)
            else:
                st.success("ไม่พบข้อมูลซ้ำ")

        st.divider()
        st.subheader("🆔 ตรวจสอบชนิดข้อมูลทีละรายการ")
        def check_type(value): return type(value).__name__
        type_map = df.applymap(check_type)
        st.dataframe(type_map, use_container_width=True)

# --- ส่วนที่ 2: ทำความสะอาดข้อมูล ---
elif menu == "2. ทำความสะอาดข้อมูล":
    st.header("🧼 2. ทำความสะอาดข้อมูล (Data Cleaning)")
    
    st.info("🎯 **เกณฑ์:** ลบซ้ำ / กรองยอดติดลบ / จัดรูปแบบวันที่มาตรฐาน")

    if st.button("เริ่มดำเนินการทำความสะอาด"):
        df_before = df.copy()
        
        # 1. ลบซ้ำ
        df_clean = df_before.drop_duplicates()
        # 2. กรองยอดผิดปกติ
        df_clean = df_clean[(df_clean['Quantity'] > 0) & (df_clean['Unit Price'] > 0)]
        # 3. จัดวันที่
        df_clean['Date'] = pd.to_datetime(df_clean['Date'], errors='coerce')
        df_clean = df_clean.dropna(subset=['Date'])
        
        st.session_state['df_clean'] = df_clean
        
        st.success("✅ ทำความสะอาดเสร็จสิ้น!")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("ข้อมูลซ้ำที่ถูกลบ", f"{len(df_before) - len(df_before.drop_duplicates())}")
        c2.metric("ยอดรวมที่ผ่านเกณฑ์", f"{len(df_clean)}")
        
        st.dataframe(df_clean, use_container_width=True)

# --- ส่วนที่ 3: วิเคราะห์ข้อมูล ---
elif menu == "3. วิเคราะห์ข้อมูล":
    st.header("📈 3. วิเคราะห์ข้อมูลเชิงธุรกิจ")
    
    if 'df_clean' in st.session_state:
        data = st.session_state['df_clean'].copy()
        data['Total_Sales'] = data['Quantity'] * data['Unit Price']

        col_left, col_right = st.columns(2)
        
        with col_left:
            st.subheader("🗓️ ยอดขายรวมต่อเดือน")
            data['Month'] = data['Date'].dt.to_period('M').astype(str)
            monthly = data.groupby('Month')['Total_Sales'].sum().reset_index()
            st.table(monthly)

        with col_right:
            st.subheader("🌍 ยอดขายตามภูมิภาค")
            region_sales = data.groupby('Region')['Total_Sales'].sum().reset_index()
            st.table(region_sales)

        st.divider()
        st.subheader("🏆 สินค้าขายดีที่สุด 5 อันดับ")
        top_products = data.groupby('Product Name')['Quantity'].sum().sort_values(ascending=False).head(5).reset_index()
        st.table(top_products)

        st.success(f"**Insight:** ภูมิภาคที่มียอดซื้อสูงสุดคือ **{region_sales.loc[region_sales['Total_Sales'].idxmax(), 'Region']}**")
    else:
        st.warning("⚠️ กรุณาทำขั้นตอนที่ 2 ก่อน")

# --- ส่วนที่ 4: ความปลอดภัย ---
elif menu == "4. ความปลอดภัยข้อมูล":
    st.header("🛡️ 4. การจัดการความปลอดภัย (Security)")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🔑 Access Control (RBAC)")
        access_rights = pd.DataFrame([
            {"บทบาท": "Admin", "สิทธิ์": "Full Control"},
            {"บทบาท": "Analyst", "สิทธิ์": "Read/Clean/Analyze"},
            {"บทบาท": "Viewer", "สิทธิ์": "Dashboard Only"}
        ])
        st.table(access_rights)

    with col2:
        st.markdown("### 🚫 Data Protection")
        st.info("🛡️ **Encryption:** เข้ารหัส At Rest\n\n🕵️ **Audit:** บันทึก Log ทุกการเข้าถึง")

# --- ส่วนที่ 5: การแสดงผลกราฟ ---
elif menu == "5. การแสดงผลข้อมูล (Visualization)":
    st.header("📊 5. สรุปผลด้วยภาพ (Data Visualization)")
    
    if 'df_clean' in st.session_state:
        data = st.session_state['df_clean'].copy()
        data['Total_Sales'] = data['Quantity'] * data['Unit Price']
        
        # ปรับสไตล์กราฟให้ดู Modern
        sns.set_style("whitegrid")
        
        c1, c2 = st.columns(2)
        
        with c1:
            st.subheader("📈 แนวโน้มรายเดือน")
            data['Month'] = data['Date'].dt.to_period('M').astype(str)
            monthly_trend = data.groupby('Month')['Total_Sales'].sum().reset_index()
            fig1, ax1 = plt.subplots()
            sns.lineplot(data=monthly_trend, x='Month', y='Total_Sales', marker='o', color='#007bff', ax=ax1)
            st.pyplot(fig1)

        with c2:
            st.subheader("🗺️ ยอดขายตามภูมิภาค")
            region_comp = data.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False).reset_index()
            fig2, ax2 = plt.subplots()
            sns.barplot(data=region_comp, x='Region', y='Total_Sales', palette='Blues_d', ax=ax2)
            st.pyplot(fig2)

        st.success("✅ รายงานพร้อมสำหรับการนำเสนอ")
    else:
        st.warning("⚠️ กรุณาทำขั้นตอนที่ 2 ก่อน")