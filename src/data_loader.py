"""
Data Loader Module - Handles loading and generating mock data
"""

import json
import os
from datetime import datetime, timedelta
import random
import numpy as np
from pathlib import Path


class DataLoader:
    """Load and generate mock data for air raid alerts analysis"""
    
    def __init__(self, data_file: str):
        """Initialize data loader with path to data file"""
        self.data_file = data_file
        self.raw_data = None
        self.daily_records = None
        
    def load_data(self) -> dict:
        """Load mock data from JSON file"""
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                self.raw_data = json.load(f)
            print(f"✓ Loaded mock data from {self.data_file}")
            return self.raw_data
        except FileNotFoundError:
            raise FileNotFoundError(f"Data file not found: {self.data_file}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON in data file: {self.data_file}")
    
    def generate_daily_records(self) -> list:
        """Generate complete daily records spanning from start_date to today"""
        if not self.raw_data:
            self.load_data()
        
        metadata = self.raw_data.get('metadata', {})
        start_date = datetime.strptime(metadata['start_date'], '%Y-%m-%d')
        end_date = datetime.now()  # Dynamic - current day
        
        regional_summary = self.raw_data.get('regional_summary', {})
        regions = list(regional_summary.keys())
        
        daily_records = []
        current_date = start_date
        
        while current_date <= end_date:
            # Generate daily record with realistic patterns
            day_of_week = current_date.weekday()  # 0=Monday, 6=Sunday
            hour = current_date.hour
            
            # Calculate baseline using day-of-week and hour patterns
            dow_pattern = self.raw_data['day_of_week_distribution']
            dow_name = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][day_of_week]
            dow_factor = dow_pattern[dow_name] / 900  # Normalize to ~1.0
            
            hourly_pattern = self.raw_data['hourly_distribution']
            hour_str = f"{hour:02d}:00"
            hour_factor = hourly_pattern.get(hour_str, 1200) / 1200
            
            # Add random variation and seasonal effects
            base_alarms = int(4 * dow_factor * hour_factor * (0.5 + random.random()))
            
            # Early war had more intensity
            war_progress = (current_date - start_date).days / (end_date - start_date).days
            intensity_factor = 1.0 - (war_progress * 0.3)  # Gradually decrease
            
            alarms_count = max(1, int(base_alarms * intensity_factor))
            
            record = {
                "date": current_date.strftime('%Y-%m-%d'),
                "day_of_week": dow_name,
                "alarms_count": alarms_count,
                "explosions_media_reports": max(0, int(alarms_count * 0.24 + random.randint(-2, 3))),
                "artillery_threats": max(0, int(alarms_count * 0.14 + random.randint(-1, 2))),
                "peak_hour": random.choice([20, 21, 22, 14, 15]),
                "total_duration_hours": round(alarms_count * 0.32 + random.uniform(-0.5, 1.5), 2),
                "regions_affected": random.sample(regions, min(3, len(regions)))
            }
            
            daily_records.append(record)
            current_date += timedelta(days=1)
        
        self.daily_records = daily_records
        print(f"✓ Generated {len(daily_records)} daily records ({start_date.date()} to {end_date.date()})")
        return daily_records
    
    def get_metadata(self) -> dict:
        """Get metadata with dynamic end_date (today)"""
        if not self.raw_data:
            self.load_data()
        
        metadata = self.raw_data['metadata'].copy()
        metadata['end_date'] = datetime.now().strftime('%Y-%m-%d')
        metadata['last_updated'] = datetime.now().strftime('%Y-%m-%d')
        return metadata
    
    def get_regional_summary(self) -> dict:
        """Get regional alarm counts"""
        if not self.raw_data:
            self.load_data()
        return self.raw_data.get('regional_summary', {})
    
    def get_statistics(self) -> dict:
        """Get overall statistics"""
        if not self.raw_data:
            self.load_data()
        return self.raw_data.get('statistics', {})
