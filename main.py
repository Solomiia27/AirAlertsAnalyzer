"""
Main Application - Ukraine Air Raid Alerts Time Series Analysis
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_loader import DataLoader
from analyzer import Analyzer
from visualizer import Visualizer
from report_generator import ReportGenerator


def main():
    """Main application entry point"""
    
    print("\n" + "="*80)
    print("  UKRAINE AIR RAID ALERTS - TIME SERIES ANALYSIS")
    print("="*80 + "\n")
    
    # Initialize components
    data_file = Path(__file__).parent / 'data' / 'mock_data.json'
    output_charts = Path(__file__).parent / 'output' / 'charts'
    output_reports = Path(__file__).parent / 'output' / 'reports'
    
    # Load data
    print("[1/5] Loading data...")
    loader = DataLoader(str(data_file))
    raw_data = loader.load_data()
    daily_records = loader.generate_daily_records()
    
    # Analyze
    print("\n[2/5] Analyzing data...")
    analyzer = Analyzer(daily_records, raw_data)
    summary_stats = analyzer.calculate_summary_statistics()
    print(f"  • Total alarms in dataset: {summary_stats['total_alarms']:,}")
    print(f"  • Analysis period: {summary_stats['date_range']}")
    print(f"  • Average alarms per day: {summary_stats['avg_alarms_per_day']:.1f}")
    
    # Generate Report
    print("\n[3/5] Generating reports...")
    report_gen = ReportGenerator(str(output_reports))
    report_content = report_gen.generate_summary_report(analyzer)
    report_gen.save_report(report_content)
    report_gen.print_console_summary(analyzer)
    
    # Create Visualizations
    print("\n[4/5] Creating visualizations...")
    visualizer = Visualizer(str(output_charts))
    
    try:
        visualizer.plot_regional_distribution(analyzer.get_top_regions(15))
        visualizer.plot_time_series(daily_records)
        visualizer.plot_day_of_week_distribution(analyzer.get_day_of_week_distribution())
        visualizer.plot_hourly_distribution(analyzer.get_hourly_distribution())
        visualizer.plot_monthly_trend(analyzer.get_monthly_trend())
        visualizer.plot_time_intervals(raw_data.get('time_intervals', {}))
        visualizer.create_dashboard(daily_records, analyzer)
        print("\n✓ All visualizations created successfully")
    except Exception as e:
        print(f"\n⚠ Visualization warning (kaleido may not be installed): {e}")
        print("  Charts saved as HTML, PNG export skipped")
    
    # Summary
    print("\n[5/5] Summary")
    print("\n" + "="*80)
    print("  ANALYSIS COMPLETE")
    print("="*80)
    print(f"\n📊 Output Files Generated:")
    print(f"   • Charts:  {output_charts.absolute()}")
    print(f"   • Reports: {output_reports.absolute()}")
    print(f"   • Dashboard: {Path(__file__).parent / 'output' / 'dashboard.html'}")
    print("\n✓ Open 'output/dashboard.html' in your browser for interactive visualization\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
