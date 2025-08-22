# src/utils/data_loader.py
import torchaudio
import librosa
import numpy as np
import torch

class AudioDataLoader:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
    
    def load_audio(self, file_path):
        """تحميل الملف الصوتي"""
        try:
            waveform, sample_rate = torchaudio.load(file_path)
            if sample_rate != self.sample_rate:
                waveform = torchaudio.transforms.Resample(
                    sample_rate, self.sample_rate
                )(waveform)
            return waveform, self.sample_rate
        except Exception as e:
            print(f"خطأ في تحميل الملف: {e}")
            return None, None
    
    def extract_features(self, waveform, sample_rate):
        """استخراج الميزات من الصوت"""
        features = {}
        
        # MFCC
        mfcc = torchaudio.transforms.MFCC(
            sample_rate=sample_rate,
            n_mfcc=40
        )(waveform)
        features['mfcc'] = mfcc
        
        # Mel Spectrogram
        mel_spectrogram = torchaudio.transforms.MelSpectrogram(
            sample_rate=sample_rate,
            n_mels=128
        )(waveform)
        features['mel_spectrogram'] = mel_spectrogram
        
        return features
    
    def batch_load_audio(self, file_paths):
        """تحميل مجموعة من الملفات"""
        results = []
        for file_path in file_paths:
            audio_data, sr = self.load_audio(file_path)
            if audio_data is not None:
                features = self.extract_features(audio_data, sr)
                results.append({
                    'file_path': file_path,
                    'audio_data': audio_data,
                    'sample_rate': sr,
                    'features': features
                })
        return results