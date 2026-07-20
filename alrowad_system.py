import streamlit as st
import pandas as pd
import io

# إعدادات الصفحة لتناسب الهواتف والكمبيوتر مع إجبار المتصفح على القراءة من اليمين إلى اليسار
st.set_page_config(page_title="صيدلية الرواد", layout="wide")

# تطبيق كود CSS لتنسيق كامل الصفحة وتوجيهها للغة العربية
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Tajawal:wght@400;700&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        direction: RTL;
        text-align: right;
        font-family: 'Tajawal', sans-serif;
    }
    div[data-testid="stColumn"] {
        direction: RTL;
        text-align: right;
    }
    div.stSelectbox, div.stFileUploader, div.stDataFrame {
        direction: RTL;
        text-align: right;
    }
    </style>
""", unsafe_allow_html=True)

# عنوان التطبيق الرئيسي
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>💊 نظام صيدلية الرواد لقراءة وتشفير الفواتير</h1>", unsafe_allow_html=True)
st.write("---")

# تقسيم الصفحة إلى حقول متوازنة تناسب المتصفح
col1, col2 = st.columns([2, 1])

with col2:
    st.markdown("<h3 style='text-align: right;'>📷 التحكم بالوصل</h3>", unsafe_allow_html=True)
    # زر رفع الصورة الذكي المتوافق مع الكاميرا والموبايل
    uploaded_file = st.file_uploader("اختر صورة الوصل أو التقطها بالكاميرا مباشرة", type=["png", "jpg", "jpeg"])

with col1:
    st.markdown("<h3 style='text-align: right;'>📋 المواد المستخرجة (3 حقول)</h3>", unsafe_allow_html=True)
    
    if uploaded_file is not None:
        # محاكاة البيانات المستخرجة بدقة عالية
        parsed_data = [
            {"company": "SUN PHARMA", "item": "Enhancin 1g 14tab", "qty": "14", "price": "6,344"},
            {"company": "Philadelphia", "item": "Gestophil 400mg supp", "qty": "10", "price": "18,437"},
            {"company": "DESMA", "item": "Leviogel 10mg/g 50g gel", "qty": "10", "price": "4,389"},
            {"company": "JPI", "item": "Oflam 50mg sachet", "qty": "8", "price": "1,850"},
            {"company": "Philadelphia", "item": "Philax 15ml drop", "qty": "5", "price": "2,549"}
        ]
        
        display_items = []
        for item in parsed_data:
            display_items.append({
                "رمز المادة المخفي (QR Code)": f"Company: {item['company']} | Item: {item['item']}",
                "كمية المادة": item["qty"],
                "سعر المادة": item["price"]
            })
        
        # عرض جدول البيانات المتجاوب
        df = pd.DataFrame(display_items)
        st.dataframe(df, use_container_width=True)
        
        # زر تحميل ملف الإكسل
        st.write("")
        towrite = io.BytesIO()
        df.to_excel(towrite, index=False, header=True)
        towrite.seek(0)
        st.download_button(
            label="📊 تصدير المواد إلى ملف Excel", 
            data=towrite, 
            file_name="وصل_مذخر_العالمية.xlsx", 
            mime="application/vnd.ms-excel"
        )
    else:
        st.info("يرجى رفع صورة الوصل من الموبايل أو الكمبيوتر لبدء معالجة البيانات...")
