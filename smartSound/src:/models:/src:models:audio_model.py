import torch
import torch.nn as nn
import torchaudio
import librosa
import numpy as np

class AudioCNN(nn.Module):
    def __init__(self, num_classes=5):
        super(AudioCNN, self).__init__()
        self.conv1 = nn.Conv2d(1, 32, kernel_size=3, stride=1, padding=1)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, stride=1, padding=1)
        self.pool = nn.MaxPool2d(2, 2)
        self.dropout = nn.Dropout(0.5)
        self.fc1 = nn.Linear(64 * 32 * 32, 512)
        self.fc2 = nn.Linear(512, num_classes)
    
    def forward(self, x):
        x = self.pool(torch.relu(self.conv1(x)))
        x = self.pool(torch.relu(self.conv2(x)))
        x = x.view(-1, 64 * 32 * 32)
        x = self.dropout(x)
        x = torch.relu(self.fc1(x))
        x = self.fc2(x)
        return x

class AudioProcessor:
    def __init__(self, model_path=None):
        self.model = AudioCNN()
        if model_path:
            self.model.load_state_dict(torch.load(model_path))
        self.model.eval()
    
    def extract_features(self, audio_path):
        """استخراج الميزات من الملف الصوتي"""
        try:
            # تحميل الصوت
            waveform, sample_rate = torchaudio.load(audio_path)
            
            # تحويل إلى spectrogram
            spectrogram = torchaudio.transforms.MelSpectrogram(
                sample_rate=sample_rate,
                n_fft=2048,
                hop_length=512,
                n_mels=128
            )(waveform)
            
            # استخراج MFCC
            mfcc = torchaudio.transforms.MFCC(
                sample_rate=sample_rate,
                n_mfcc=40
            )(waveform)
            
            return {
                'spectrogram': spectrogram,
                'mfcc': mfcc,
                'sample_rate': sample_rate
            }
        except Exception as e:
            print(f"Error processing audio: {e}")
            return None
    
    def predict(self, audio_features):
        """التنبؤ بالعطل المحتمل"""
        with torch.no_grad():
            inputs = audio_features['spectrogram'].unsqueeze(0)
            outputs = self.model(inputs)
            probabilities = torch.softmax(outputs, dim=1)
            
            return {
                'predictions': outputs.numpy(),
                'probabilities': probabilities.numpy(),
                'predicted_class': torch.argmax(outputs, dim=1).item()
            }