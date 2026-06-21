"""
Visualizer Module - Generate charts and visualizations
"""

import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
from pathlib import Path


class Visualizer:
    """Generate various visualizations for alert data"""
    
    def __init__(self, output_dir: str = "output/charts"):
        """Initialize visualizer with output directory"""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (14, 8)
    
    def plot_regional_distribution(self, regions_data: dict, top_n: int = 15):
        """Plot bar chart of alarms by region"""
        regions_df = pd.DataFrame(list(regions_data.items()), columns=['Region', 'Alarms'])
        regions_df = regions_df.sort_values('Alarms', ascending=False).head(top_n)
        
        fig = px.bar(
            regions_df,
            x='Region',
            y='Alarms',
            title=f'Top {top_n} Regions by Number of Alarms',
            labels={'Region': 'Region', 'Alarms': 'Number of Alarms'},
            color='Alarms',
            color_continuous_scale='Blues'
        )
        fig.update_layout(
            xaxis_tickangle=-45,
            height=600,
            showlegend=False
        )
        fig.write_html(self.output_dir / "01_regional_distribution.html")
        fig.write_image(str(self.output_dir / "01_regional_distribution.png"), width=1200, height=600)
        print("✓ Saved: 01_regional_distribution.html")
    
    def plot_time_series(self, daily_records: list):
        """Plot time series of daily alarms"""
        df = pd.DataFrame(daily_records)
        df['date'] = pd.to_datetime(df['date'])
        df_sorted = df.sort_values('date')
        
        # Calculate 7-day moving average
        df_sorted['ma7'] = df_sorted['alarms_count'].rolling(window=7).mean()
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df_sorted['date'],
            y=df_sorted['alarms_count'],
            name='Daily Alarms',
            mode='lines',
            line=dict(color='rgba(31, 119, 180, 0.3)'),
            fill='tozeroy'
        ))
        
        fig.add_trace(go.Scatter(
            x=df_sorted['date'],
            y=df_sorted['ma7'],
            name='7-Day Moving Average',
            mode='lines',
            line=dict(color='red', width=2)
        ))
        
        fig.update_layout(
            title='Daily Alarms Over Time (2022-2026)',
            xaxis_title='Date',
            yaxis_title='Number of Alarms',
            height=600,
            hovermode='x unified'
        )
        
        fig.write_html(self.output_dir / "02_time_series.html")
        fig.write_image(str(self.output_dir / "02_time_series.png"), width=1400, height=600)
        print("✓ Saved: 02_time_series.html")
    
    def plot_day_of_week_distribution(self, dow_data: pd.DataFrame):
        """Plot pie chart for day of week distribution"""
        fig = px.pie(
            dow_data,
            values='alarms_count',
            names='day_of_week',
            title='Distribution of Alarms by Day of Week',
            color_discrete_sequence=px.colors.sequential.Blues_r
        )
        
        fig.update_layout(height=500, width=700)
        fig.write_html(self.output_dir / "03_day_of_week_pie.html")
        fig.write_image(str(self.output_dir / "03_day_of_week_pie.png"), width=700, height=500)
        print("✓ Saved: 03_day_of_week_pie.html")
    
    def plot_hourly_distribution(self, hourly_data: dict):
        """Plot line chart for hourly distribution"""
        df = pd.DataFrame(list(hourly_data.items()), columns=['Hour', 'Alarms'])
        df['Hour'] = pd.Categorical(df['Hour'], categories=df['Hour'].unique(), ordered=True)
        df = df.sort_values('Hour')
        
        fig = px.line(
            df,
            x='Hour',
            y='Alarms',
            title='Alarm Distribution by Hour of Day',
            markers=True,
            line_shape='spline'
        )
        
        fig.update_traces(marker=dict(size=8), line=dict(width=3))
        fig.update_layout(
            height=500,
            xaxis_tickangle=-45
        )
        
        fig.write_html(self.output_dir / "04_hourly_distribution.html")
        fig.write_image(str(self.output_dir / "04_hourly_distribution.png"), width=1200, height=500)
        print("✓ Saved: 04_hourly_distribution.html")
    
    def plot_monthly_trend(self, monthly_data: pd.DataFrame):
        """Plot monthly aggregated alarms"""
        fig = make_subplots(specs=[[{"secondary_y": False}]])
        
        fig.add_trace(go.Bar(
            x=monthly_data['month'],
            y=monthly_data['alarms_count'],
            name='Alarms',
            marker_color='blue'
        ))
        
        fig.add_trace(go.Scatter(
            x=monthly_data['month'],
            y=monthly_data['explosions_media_reports'],
            name='Explosions',
            mode='lines+markers',
            line=dict(color='red', width=2)
        ))
        
        fig.update_layout(
            title='Monthly Trend: Alarms and Explosions',
            xaxis_title='Month',
            yaxis_title='Count',
            height=500,
            xaxis_tickangle=-45,
            hovermode='x unified'
        )
        
        fig.write_html(self.output_dir / "05_monthly_trend.html")
        fig.write_image(str(self.output_dir / "05_monthly_trend.png"), width=1200, height=500)
        print("✓ Saved: 05_monthly_trend.html")
    
    def plot_time_intervals(self, time_intervals: dict):
        """Plot distribution by time intervals"""
        df = pd.DataFrame(list(time_intervals.items()), columns=['Interval', 'Alarms'])
        
        fig = px.pie(
            df,
            values='Alarms',
            names='Interval',
            title='Distribution of Alarms by Time Interval',
            color_discrete_sequence=px.colors.sequential.Purples_r
        )
        
        fig.update_layout(height=500, width=700)
        fig.write_html(self.output_dir / "06_time_intervals_pie.html")
        fig.write_image(str(self.output_dir / "06_time_intervals_pie.png"), width=700, height=500)
        print("✓ Saved: 06_time_intervals_pie.html")
    
    def create_dashboard(self, daily_records: list, analyzer):
        """Create comprehensive HTML dashboard"""
        df = pd.DataFrame(daily_records)
        df['date'] = pd.to_datetime(df['date'])
        
        # Create subplots
        fig = make_subplots(
            rows=3, cols=2,
            subplot_titles=(
                "Daily Alarms Over Time",
                "Top 10 Regions",
                "Day of Week Distribution",
                "Hourly Pattern",
                "Monthly Trend",
                "Alarm Statistics"
            ),
            specs=[
                [{"type": "scatter"}, {"type": "bar"}],
                [{"type": "pie"}, {"type": "scatter"}],
                [{"type": "bar"}, {"type": "table"}]
            ]
        )
        
        # Time series
        fig.add_trace(
            go.Scatter(x=df['date'], y=df['alarms_count'], name='Daily Alarms',
                      line=dict(color='blue', width=1), opacity=0.7),
            row=1, col=1
        )
        
        # Top regions
        top_regions = analyzer.get_top_regions(10)
        regions_df = pd.DataFrame(list(top_regions.items()), columns=['Region', 'Alarms'])
        fig.add_trace(
            go.Bar(x=regions_df['Region'], y=regions_df['Alarms'], name='Alarms',
                  marker_color='lightblue'),
            row=1, col=2
        )
        
        # Day of week pie
        dow_dist = analyzer.get_day_of_week_distribution()
        fig.add_trace(
            go.Pie(labels=dow_dist['day_of_week'], values=dow_dist['alarms_count'],
                   name='Day of Week'),
            row=2, col=1
        )
        
        # Hourly pattern
        hourly = analyzer.get_hourly_distribution()
        hours = list(hourly.keys())
        values = list(hourly.values())
        fig.add_trace(
            go.Scatter(x=hours, y=values, name='Hourly', mode='lines+markers',
                      line=dict(color='green')),
            row=2, col=2
        )
        
        # Monthly trend
        monthly = analyzer.get_monthly_trend()
        fig.add_trace(
            go.Bar(x=monthly['month'], y=monthly['alarms_count'], name='Monthly Alarms',
                  marker_color='orange'),
            row=3, col=1
        )
        
        # Statistics table
        stats = analyzer.calculate_summary_statistics()
        stats_table = [
            ['Metric', 'Value'],
            ['Total Alarms', str(stats['total_alarms'])],
            ['Average/Day', str(stats['avg_alarms_per_day'])],
            ['Max/Day', str(stats['max_alarms_per_day'])],
            ['Date Range', stats['date_range']]
        ]
        
        fig.add_trace(
            go.Table(header=dict(values=stats_table[0]),
                    cells=dict(values=[list(i) for i in zip(*stats_table[1:])])),
            row=3, col=2
        )
        
        fig.update_xaxes(title_text="Date", row=1, col=1)
        fig.update_yaxes(title_text="Alarms", row=1, col=1)
        fig.update_xaxes(title_text="Region", row=1, col=2, tickangle=-45)
        fig.update_xaxes(title_text="Hour", row=2, col=2, tickangle=-45)
        fig.update_xaxes(title_text="Month", row=3, col=1, tickangle=-45)
        
        fig.update_layout(
            title_text="Ukraine Air Raid Alerts Analysis Dashboard",
            height=1200,
            width=1600,
            showlegend=False
        )
        
        fig.write_html(self.output_dir.parent / "dashboard.html")
        print("✓ Saved: dashboard.html")
