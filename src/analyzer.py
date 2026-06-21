"""
Analyzer Module - Statistical analysis of air raid alerts
"""

import pandas as pd
import numpy as np
from datetime import datetime


class Analyzer:
    """Analyze air raid alert time series data"""
    
    def __init__(self, daily_records: list, raw_data: dict):
        """Initialize analyzer with daily records and metadata"""
        self.daily_records = daily_records
        self.raw_data = raw_data
        self.df = None
        self._prepare_dataframe()
    
    def _prepare_dataframe(self):
        """Convert records to pandas DataFrame for analysis"""
        self.df = pd.DataFrame(self.daily_records)
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df['month'] = self.df['date'].dt.to_period('M')
        self.df['year'] = self.df['date'].dt.year
        print("✓ DataFrame prepared for analysis")
    
    def calculate_summary_statistics(self) -> dict:
        """Calculate summary statistics"""
        if self.df is None:
            return {}
        
        return {
            'total_alarms': int(self.df['alarms_count'].sum()),
            'total_explosions': int(self.df['explosions_media_reports'].sum()),
            'total_threats': int(self.df['artillery_threats'].sum()),
            'avg_alarms_per_day': round(self.df['alarms_count'].mean(), 2),
            'median_alarms_per_day': int(self.df['alarms_count'].median()),
            'max_alarms_per_day': int(self.df['alarms_count'].max()),
            'min_alarms_per_day': int(self.df['alarms_count'].min()),
            'std_alarms_per_day': round(self.df['alarms_count'].std(), 2),
            'avg_duration_hours': round(self.df['total_duration_hours'].mean(), 2),
            'longest_duration': self.raw_data['statistics'].get('longest_duration', 'N/A'),
            'date_range': f"{self.df['date'].min().date()} to {self.df['date'].max().date()}",
            'total_days': len(self.df)
        }
    
    def get_peak_day_of_week(self) -> tuple:
        """Get day of week with most alarms and count"""
        peak = self.df.groupby('day_of_week')['alarms_count'].sum().idxmax()
        count = int(self.df.groupby('day_of_week')['alarms_count'].sum().max())
        return peak, count
    
    def get_peak_hour(self) -> str:
        """Get peak hour from raw data"""
        hourly = self.raw_data.get('hourly_distribution', {})
        peak_hour = max(hourly, key=hourly.get)
        return peak_hour
    
    def get_peak_time_interval(self) -> tuple:
        """Get time interval with most alarms"""
        intervals = self.raw_data.get('time_intervals', {})
        peak_interval = max(intervals, key=intervals.get)
        count = intervals[peak_interval]
        return peak_interval, count
    
    def get_top_regions(self, n: int = 15) -> dict:
        """Get top N regions by alarm count"""
        regional = self.raw_data.get('regional_summary', {})
        sorted_regions = sorted(regional.items(), key=lambda x: x[1], reverse=True)
        return dict(sorted_regions[:n])
    
    def get_monthly_trend(self) -> pd.DataFrame:
        """Get monthly aggregated alarms"""
        monthly = self.df.groupby('month').agg({
            'alarms_count': 'sum',
            'explosions_media_reports': 'sum',
            'artillery_threats': 'sum'
        }).reset_index()
        monthly['month'] = monthly['month'].astype(str)
        return monthly
    
    def get_day_of_week_distribution(self) -> pd.DataFrame:
        """Get distribution by day of week"""
        dow_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        dow_data = self.df.groupby('day_of_week')['alarms_count'].agg(['sum', 'mean', 'count'])
        dow_data = dow_data.reindex(dow_order)
        return dow_data.reset_index()
    
    def get_hourly_distribution(self) -> dict:
        """Get hourly distribution from raw data"""
        return self.raw_data.get('hourly_distribution', {})
    
    def get_recent_trends(self, days: int = 30) -> dict:
        """Get recent trend analysis"""
        recent_df = self.df.tail(days)
        
        # Compare with period before
        period_df = self.df.iloc[len(self.df)-2*days:len(self.df)-days]
        
        recent_avg = recent_df['alarms_count'].mean()
        period_avg = period_df['alarms_count'].mean() if len(period_df) > 0 else recent_avg
        
        change_percent = ((recent_avg - period_avg) / period_avg * 100) if period_avg > 0 else 0
        
        return {
            'period_days': days,
            'recent_avg_alarms': round(recent_avg, 2),
            'change_from_previous': round(change_percent, 1),
            'trend': 'increasing' if change_percent > 5 else ('decreasing' if change_percent < -5 else 'stable')
        }
    
    def calculate_correlation(self) -> dict:
        """Calculate correlations between variables"""
        corr_matrix = self.df[['alarms_count', 'explosions_media_reports', 'artillery_threats']].corr()
        return {
            'alarms_vs_explosions': round(corr_matrix.loc['alarms_count', 'explosions_media_reports'], 3),
            'alarms_vs_threats': round(corr_matrix.loc['alarms_count', 'artillery_threats'], 3),
            'explosions_vs_threats': round(corr_matrix.loc['explosions_media_reports', 'artillery_threats'], 3)
        }
