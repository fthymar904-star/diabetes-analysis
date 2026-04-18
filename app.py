import streamlit as st
import pandas as pd

# إعدادات الصفحة
st.set_page_config(page_title="توقع مرض السكري", layout="centered")

# عنوان الموقع بشكل جذاب
st.title("🏥 نظام ذكي لتوقع مرض السكري")
st.write("أدخلي البيانات المطلوبة أدناه للحصول على تحليل فوري")

# إنشاء قائمة جانبية للمدخلات (Sidebar) مثل الموقع الذي أعجبك
st.sidebar.header("بيانات المستخدم")

age = st.sidebar.slider("العمر", 0, 100, 25)
bmi = st.sidebar.number_input("مؤشر كتلة الجسم (BMI)", 10.0, 50.0, 22.0)
glucose = st.sidebar.slider("مستوى الجلوكوز", 0, 200, 100)

# منطقة رفع الملفات
st.subheader("📁 تحليل ملف بيانات")
uploaded_file = st.file_uploader("ارفعي ملف الـ CSV الخاص بكِ هنا", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.success("تم رفع البيانات بنجاح!")
    st.dataframe(data.head())
else:
    st.info("في انتظار رفع ملف البيانات أو إدخال البيانات يدوياً من اليسار.")

# زر التوقع
if st.button("تحليل الحالة الآن"):
    st.balloons() # حركة احتفالية
    st.write(f"تحليل مبدئي: العمر {age} مع مستوى جلوكوز {glucose}...")
    st.warning("هذا مجرد نموذج تجريبي، يرجى استشارة طبيب.")
