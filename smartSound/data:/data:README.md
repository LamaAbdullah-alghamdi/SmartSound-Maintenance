# data/README.md

# SmartSound Maintenance - Dataset Description

## Dataset Structure

data/
├── raw/ # Raw audio files
│ ├── normal_operation/ # Normal operation sounds
│ ├── faulty_operation/ # Faulty operation sounds
│ └── background_noise/ # Background noise samples
├── processed/ # Processed features
│ ├── features/ # Extracted features (MFCC, spectrograms)
│ ├── labels/ # Label files
│ └── metadata/ # Metadata about samples
├── models/ # Trained model weights
│ ├── audio_model.pth
│ ├── seasonal_model.pkl
│ └── pattern_detector.pkl
└── external/ # External datasets
└── weather_data.csv


## Audio Data Specifications

### File Format
- **Format**: WAV (PCM)
- **Sample Rate**: 44.1 kHz
- **Bit Depth**: 16-bit
- **Channels**: Mono
- **Duration**: 5 seconds per sample

### Sample Categories

#### Normal Operation
- `pump_normal_*.wav` - Normal pump operation
- `motor_normal_*.wav` - Normal motor sounds
- `ac_normal_*.wav` - Normal AC unit operation

#### Faulty Operation
- `pump_bearing_fault_*.wav` - Bearing faults
- `motor_imbalance_*.wav` - Motor imbalance
- `ac_refrigerant_leak_*.wav` - Refrigerant leaks
- `pump_cavitation_*.wav` - Cavitation sounds

### Metadata Format
Each audio file has corresponding metadata in JSON format:

```json
{
  "filename": "pump_bearing_fault_001.wav",
  "equipment_type": "pump",
  "fault_type": "bearing_fault",
  "fault_severity": "medium",
  "recording_date": "2024-01-15",
  "location": "facility_alpha",
  "sample_rate": 44100,
  "duration": 5.0,
  "background_noise_level": "low"
}
## maintenance_record 

equipment_id,maintenance_date,maintenance_type,technician,parts_replaced,cost,duration_minutes
pump_001,2024-01-15,preventive,tech_123,bearing_seals,450.00,120
motor_005,2024-01-20,corrective,tech_456,rotor_assembly,1200.00,240

## weather_data 
date,temperature,humidity,pressure,precipitation,wind_speed
2024-01-15,25.3,45.2,1013.2,0.0,3.2
2024-01-16,23.8,52.1,1012.8,2.5,4.1

## loading_audio_data 
from src.utils.data_loader import AudioDataLoader

loader = AudioDataLoader()
audio_data, sr = loader.load_audio("data/raw/normal_operation/pump_normal_001.wav")
features = loader.extract_features(audio_data, sr)

## accessing_metadata 
import json

with open("data/raw/normal_operation/pump_normal_001.json") as f:
    metadata = json.load(f)

    