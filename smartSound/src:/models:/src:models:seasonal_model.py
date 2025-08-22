from prophet import Prophet
import pandas as pd
import numpy as np

class SeasonalPredictor:
    def __init__(self):
        self.models = {}
    
    def prepare_seasonal_data(self, maintenance_data, weather_data):
        """تحضير البيانات للموسمية"""
        df = pd.merge(maintenance_data, weather_data, on='date')
        df['failure_rate'] = df['failures'] / df['operational_hours']
        return df
    
    def train_prophet_model(self, df, equipment_type):
        """تدريب نموذج Prophet للتنبؤ الموسمي"""
        prophet_df = df[['date', 'failure_rate']].rename(
            columns={'date': 'ds', 'failure_rate': 'y'}
        )
        
        model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False,
            changepoint_prior_scale=0.05
        )
        
        model.add_seasonality(
            name='monthly',
            period=30.5,
            fourier_order=5
        )
        
        model.fit(prophet_df)
        self.models[equipment_type] = model
        return model
    
    def predict_seasonal_failures(self, equipment_type, periods=365):
        """التنبؤ بالأعطال الموسمية"""
        if equipment_type not in self.models:
            raise ValueError(f"No model trained for {equipment_type}")
        
        future = self.models[equipment_type].make_future_dataframe(
            periods=periods
        )
        
        forecast = self.models[equipment_type].predict(future)
        return forecast
    
    def get_seasonal_recommendations(self, forecast, season):
        """توليد توصيات صيانة موسمية"""
        recommendations = {
            'summer': [
                'تنظيف مرشحات المكيفات',
                'فحص مستوى غاز التبريد',
                'تنظيف المكثفات'
            ],
            'winter': [
                'عزل الأنابيب ضد التجمد',
                'فحص أنظمة التدفئة',
                'تشحيم الأجزاء المتحركة'
            ],
            'rainy': [
                'فحص أنظمة الصرف',
                'كشف التسربات',
                'فحص العزل الكهربائي'
            ]
        }
        
        # تحليل التنبؤات لتحديد الموسم
        current_season = season.lower()
        return recommendations.get(current_season, [])