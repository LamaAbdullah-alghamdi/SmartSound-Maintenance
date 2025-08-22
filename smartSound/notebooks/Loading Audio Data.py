from src.utils.data_loader import AudioDataLoader

loader = AudioDataLoader()
audio_data, sr = loader.load_audio("data/raw/normal_operation/pump_normal_001.wav")
features = loader.extract_features(audio_data, sr)