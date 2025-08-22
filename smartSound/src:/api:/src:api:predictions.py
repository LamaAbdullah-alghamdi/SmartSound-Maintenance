from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import numpy as np
from src.models.audio_model import AudioProcessor
from src.models.seasonal_model import SeasonalPredictor
from src.models.pattern_detection import PatternDetector

app = FastAPI()

class AudioRequest(BaseModel):
    audio_data: bytes
    facility_id: str
    equipment_type: str

class PredictionResponse(BaseModel):
    prediction: str
    confidence: float
    recommendations: list
    seasonal_alerts: list
    pattern_alerts: list

# تهيئة النماذج
audio_processor = AudioProcessor('models/audio_model.pth')
seasonal_predictor = SeasonalPredictor()
pattern_detector = PatternDetector()

@app.post("/predict", response_model=PredictionResponse)
async def predict_failure(request: AudioRequest):
    try:
        # معالجة الصوت
        audio_features = audio_processor.process_audio(request.audio_data)
        prediction = audio_processor.predict(audio_features)
        
        # التنبؤ الموسمي
        seasonal_forecast = seasonal_predictor.predict_seasonal_failures(
            request.equipment_type
        )
        
        # كشف الأنماط
        patterns = pattern_detector.detect_cross_facility_patterns(
            request.facility_id, prediction
        )
        
        return PredictionResponse(
            prediction=prediction['predicted_class'],
            confidence=float(prediction['probabilities'].max()),
            recommendations=seasonal_predictor.get_seasonal_recommendations(
                seasonal_forecast, get_current_season()
            ),
            seasonal_alerts=[],
            pattern_alerts=pattern_detector.generate_pattern_alerts(patterns)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))