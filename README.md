# Ukraine Air Raid Alerts - Time Series Analysis

A Python application for analyzing and visualizing air raid alert statistics in Ukraine (2022-present).

## 📋 Overview

This application analyzes historical air raid alert data using mock data based on real statistical patterns from the Ukrainian alert.in.ua service. It provides comprehensive time series analysis with visualizations and detailed reports.

## 🎯 Features

- **Time Series Analysis**: Track alert patterns from Feb 24, 2022 to present day
- **Regional Analysis**: Distribution of alerts across 41+ Ukrainian regions
- **Temporal Patterns**: Hourly, daily, and interval-based analysis
- **Statistical Calculations**: Mean, median, trends, correlations
- **Interactive Dashboard**: HTML-based visualizations with Plotly
- **Multiple Chart Types**: Bar charts, line graphs, pie charts, heatmaps
- **Comprehensive Reports**: Plain text summaries with key insights
- **Dynamic Date Range**: Automatically extends to current date

## 📂 Project Structure

```
AirAlertsAnalyzer/
├── data/
│   └── mock_data.json          # Mock alert statistics
├── src/
│   ├── __init__.py
│   ├── data_loader.py          # Data loading and generation
│   ├── analyzer.py             # Statistical analysis
│   ├── visualizer.py           # Chart generation
│   └── report_generator.py     # Report creation
├── output/
│   ├── charts/                 # Individual chart files
│   ├── reports/                # Text reports
│   └── dashboard.html          # Main interactive dashboard
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

1. Navigate to project directory:
```bash
cd ~/Projects/AirAlertsAnalyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

```bash
python main.py
```

This will:
1. Load mock data
2. Generate daily records spanning 2022-02-24 to today
3. Perform statistical analysis
4. Generate text report (console + file)
5. Create all visualizations
6. Generate interactive HTML dashboard

## 📊 Output Files

### Charts (in `output/charts/`)
- `01_regional_distribution.html` - Top regions by alarm count
- `02_time_series.html` - Daily alarms over time with moving average
- `03_day_of_week_pie.html` - Distribution by day of week
- `04_hourly_distribution.html` - Alarm patterns by hour
- `05_monthly_trend.html` - Monthly aggregated trends
- `06_time_intervals_pie.html` - Distribution by time interval

### Reports (in `output/reports/`)
- `summary_report.txt` - Comprehensive analysis report

### Dashboard (in `output/`)
- `dashboard.html` - Interactive multi-panel visualization

## 📈 Key Metrics Analyzed

| Metric | Description |
|--------|-------------|
| Total Alarms | Sum of all alert events |
| Daily Average | Mean alarms per day |
| Peak Hour | Hour with most alerts |
| Peak Day | Day of week with most alerts |
| Top Regions | Geographic concentration |
| Trends | 30-day trend analysis |
| Correlations | Relationships between variables |

## 🔧 Technical Stack

- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **matplotlib** - Static visualizations
- **seaborn** - Statistical visualization
- **plotly** - Interactive charts
- **scipy** - Statistical analysis

## 📝 Mock Data Notes

- **Data Period**: 2022-02-24 to Present (dynamically updated)
- **Daily Records**: ~1,500+ records with realistic variance
- **Pattern Basis**: Modeled from historical alert statistics
- **Regional Coverage**: 41 Ukrainian regions
- **Temporal Detail**: Hourly distribution patterns

## 🎨 Visualization Features

- Interactive Plotly charts with hover details
- PNG exports for sharing/presentation
- HTML dashboards with multiple panels
- Color-coded regional and temporal data
- Trend lines and moving averages
- Real-time date range updates

## 🔍 Analysis Capabilities

### Statistical Analysis
- Descriptive statistics (mean, median, std deviation)
- Trend analysis (increasing/decreasing/stable)
- Correlation analysis between variables
- Month-over-month comparisons

### Temporal Analysis
- Hourly distribution patterns
- Day-of-week frequency analysis
- Time interval aggregation
- Monthly trend tracking
- Rolling averages

### Geographic Analysis
- Regional alarm counts
- Top regions ranking
- Regional distribution visualization

## 📌 Example Output

```
UKRAINE AIR RAID ALERTS - TIME SERIES ANALYSIS REPORT

Analysis Period:     2022-02-24 to 2026-06-21
Total Days:          1573

OVERALL STATISTICS
Total Alarms:                         42,850
Total Media-Reported Events:          10,284
Total Artillery Threats:               6,039

Peak Hour:                            21:00
Peak Day of Week:                     Thursday
Average Duration:                     1.59 hours
```

## 🛠 Customization

### Modify Analysis Period
Edit `data/mock_data.json` metadata:
```json
"metadata": {
  "start_date": "2022-02-24",
  "end_date": "2026-06-21"
}
```

### Adjust Top Regions
In `main.py`, change visualizer call:
```python
visualizer.plot_regional_distribution(analyzer.get_top_regions(20))  # Show top 20
```

### Change Chart Styles
Edit `src/visualizer.py` to modify Plotly/matplotlib configurations

## 📄 License

Open source for educational and analytical purposes.

## 🤝 Contributing

Feel free to extend with:
- Real API data integration
- Additional analysis methods
- Enhanced visualizations
- Export to PDF/Excel
- Web-based UI (Flask/Django)

## 📞 Support

For issues or questions, refer to the code documentation and inline comments.

---

**Last Updated**: June 21, 2026
