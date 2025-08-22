# في notebooks/audio_data_demo.ipynb
from src.utils.data_loader import AudioDataLoader

# تحميل البيانات الصوتية
loader = AudioDataLoader()
audio_data, sr = loader.load_audio("data/raw/normal_operation/pump_normal_001.wav")

# استخراج الميزات
features = loader.extract_features(audio_data, sr)
print("الميزات المستخرجة:", features.keys())