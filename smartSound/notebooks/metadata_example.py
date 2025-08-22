# في notebooks/metadata_example.ipynb
import json
import pandas as pd

# قراءة المعلومات الوصفية
with open("data/processed/metadata/pump_normal_001.json") as f:
    metadata = json.load(f)

# عرض المعلومات
print("معلومات المعدة:", metadata['equipment_type'])
print("حالة التشغيل:", metadata.get('fault_type', 'normal'))