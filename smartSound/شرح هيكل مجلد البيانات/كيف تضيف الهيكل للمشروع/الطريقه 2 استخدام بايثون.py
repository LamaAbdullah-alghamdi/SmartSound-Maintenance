# create_data_structure.py
import os
import pandas as pd

def create_data_structure():
    # الهيكل الرئيسي
    directories = [
        'data/raw/normal_operation',
        'data/raw/faulty_operation',
        'data/raw/background_noise',
        'data/processed/features',
        'data/processed/labels',
        'data/processed/metadata',
        'data/models',
        'data/external'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f'تم إنشاء: {directory}')
    
    # إنشاء ملفات مثاليه
    create_example_files()

def create_example_files():
    # مثال لملف metadata
    metadata = {
        'filename': ['pump_normal_1.wav', 'pump_faulty_1.wav'],
        'equipment_type': ['pump', 'pump'],
        'status': ['normal', 'faulty'],
        'duration_sec': [5.0, 5.0]
    }
    
    pd.DataFrame(metadata).to_csv('data/processed/metadata/audio_metadata.csv', index=False)
    
    # مثال لملف الطقس
    weather_data = {
        'date': ['2024-01-01', '2024-01-02'],
        'temperature': [25.0, 23.5],
        'humidity': [45.0, 60.0]
    }
    
    pd.DataFrame(weather_data).to_csv('data/external/weather_data.csv', index=False)
    
    print("تم إنشاء الملفات التوضيحية")

if __name__ == "__main__":
    create_data_structure()