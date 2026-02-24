#!/usr/bin/env python3
"""
Test script for Leucad PDF Report Generation
Generates a sample PDF report from the sample incident data
"""

from leucad_core_v3_demo import (
    analyze_incident_report,
    detect_temporal_patterns,
    detect_sequential_patterns,
    detect_anomalies,
    generate_summary,
    generate_insights
)
from leucad_report_generator import generate_leucad_report
import os

def main():
    print("="*60)
    print("Leucad v3 - PDF Report Generation Test")
    print("="*60)
    
    # Check if sample data exists
    sample_file = "sample_incident_report.csv"
    if not os.path.exists(sample_file):
        print(f"\n❌ Error: {sample_file} not found")
        print("Please ensure the sample CSV file is in the same directory.")
        return
    
    print(f"\n📂 Analyzing {sample_file}...")
    
    # Run analysis
    df_exploded, patterns, df_no_hazards = analyze_incident_report(sample_file)
    print("✓ Analysis complete")
    
    # Detect patterns
    print("\n🔍 Detecting patterns...")
    temporal_patterns = detect_temporal_patterns(df_exploded)
    sequential_patterns = detect_sequential_patterns(df_exploded)
    anomalies = detect_anomalies(df_exploded, patterns)
    summary_df = generate_summary(patterns)
    insights = generate_insights(df_exploded, patterns, temporal_patterns, sequential_patterns, anomalies)
    print("✓ Pattern detection complete")
    
    # Generate PDF report
    output_file = "leucad_sample_report.pdf"
    print(f"\n📄 Generating PDF report: {output_file}")
    
    generate_leucad_report(
        output_file,
        df_exploded,
        patterns,
        temporal_patterns,
        sequential_patterns,
        anomalies,
        summary_df,
        insights,
        report_title="Sample Workplace Safety Analysis"
    )
    
    print(f"\n✅ Success! PDF report generated: {output_file}")
    print(f"📊 Report includes:")
    print(f"   • {len(insights)} key insights")
    print(f"   • {len(summary_df)} risk patterns")
    print(f"   • {len(anomalies)} anomalies detected")
    print(f"   • Heatmaps and temporal charts")
    print(f"   • Sequential pattern analysis")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
