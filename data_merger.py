# ===============================================
# A. قسم الاستيراد (Imports Section)
# ===============================================
import os                # للتعامل مع المجلدات والملفات
import pandas as pd      # للمعالجة القوية للبيانات والجداول

# ===============================================
# B. قسم الإعدادات (Configuration)
# ===============================================

FOLDER_NAME = 'source_data' 

# بناء المسار المطلق للمجلد لضمان وصول بايثون إليه بدقة
DATA_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), FOLDER_NAME)

all_data_frames = []      # قائمة لتخزين الجداول بعد تنظيفها

print(f"🚀 بدء عملية البحث في المجلد: {DATA_FOLDER}...")

# ===============================================
# C. قسم المعالجة والقراءة والتنظيف (The Cleaning Loop)
# ===============================================

# التأكد من وجود المجلد أولاً لتجنب توقف البرنامج
if not os.path.exists(DATA_FOLDER):
    print(f"❌ خطأ: المجلد '{FOLDER_NAME}' غير موجود في هذا المسار!")
    exit()

for filename in os.listdir(DATA_FOLDER):
    if filename.endswith('.csv'):
        file_path = os.path.join(DATA_FOLDER, filename)
        
        try:
            # 1. قراءة الملف
            df = pd.read_csv(file_path)
            
            if df.empty:
                print(f"⚠️ تنبيه: الملف {filename} فارغ، سيتم تخطيه.")
                continue

            # ===== [عملية تنظيف البيانات - Data Cleaning] =====
            
            # أ. إزالة الصفوف الفارغة تماماً (Empty Rows)
            df.dropna(how='all', inplace=True)
            
            # ب. التعامل مع القيم المفقودة في عمود Amount
            # نتحقق أولاً من وجود العمود لتجنب الخطأ
            if 'Amount' in df.columns:
                df['Amount'] = df['Amount'].fillna(0) # استبدال الفراغات بـ 0
            
            # ج. إزالة الصفوف المكررة (Duplicates)
            df.drop_duplicates(inplace=True)
            
            # د. إضافة عمود المصدر للتتبع
            df['Source_File'] = filename
            
            # هـ. طباعة ملخص سريع لما حدث في هذا الملف
            print(f"✅ تم معالجة وتنظيف: {filename} (عدد الصفوف: {len(df)})")
            
            # 2. إضافة الجدول المنظف للقائمة
            all_data_frames.append(df)
            
        except Exception as e:
            print(f"❌ فشل في معالجة الملف {filename}: {e}")

# ===============================================
# D. قسم الدمج النهائي والحفظ (Final Merge & Export)
# ===============================================

if all_data_frames:
    # دمج كل الجداول المنظفة في جدول واحد كبير
    combined_df = pd.concat(all_data_frames, ignore_index=True)
    
    OUTPUT_NAME = 'Cleaned_Combined_Report.xlsx'
    
    try:
        # حفظ الملف النهائي بصيغة Excel
        combined_df.to_excel(OUTPUT_NAME, index=False)
        
        print("\n" + "="*40)
        print(f"⭐ مبروك! اكتملت العملية بنجاح.")
        print(f"📊 إجمالي الملفات المدمجة: {len(all_data_frames)}")
        print(f"📝 إجمالي الصفوف النهائية: {len(combined_df)}")
        print(f"📁 اسم الملف الناتج: {OUTPUT_NAME}")
        print("="*40)
        
    except Exception as e:
        print(f"❌ حدث خطأ أثناء حفظ ملف الإكسل: {e}")
else:
    print("\n❌ لم يتم العثور على أي بيانات صالحة للدمج.")
               

    
        

