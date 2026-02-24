# Leucad v3 - PDF Report Export Documentation

## 🎯 Overview

The Leucad v3 dashboard now includes **automated PDF report generation** that exports your complete safety analysis into a professional, shareable document.

## 📄 What's Included in the PDF Report

### 1. **Cover Page**
- Report title
- Total incidents analyzed
- Analysis date range
- Generation timestamp

### 2. **Key Insights** 🎯
- Top risk location
- Most critical hazard type
- Riskiest day/time patterns
- Hazard combinations
- Anomaly count

### 3. **Top Risk Patterns** 📊
Professional table showing:
- Location
- Hazard type
- Frequency
- Risk score
- Confidence level
- Priority (color-coded: Critical=red, High=orange, Medium=yellow, Low=green)
- Recommended mitigation strategies

### 4. **Risk Heatmap** 🗺️
Visual matrix showing:
- Risk distribution across locations and hazard types
- Color intensity indicates severity
- Easy identification of hot spots

### 5. **Temporal Analysis** 📅
Charts showing:
- Risk by day of week
- Risk by month
- Incident counts overlaid
- Identifies high-risk time periods

### 6. **Hazard Combinations** 🔗
Table of hazards that frequently co-occur:
- Hazard pairs
- Co-occurrence counts
- Helps identify systemic issues

### 7. **Anomalies Detected** 🚨
Unusual incidents requiring investigation:
- Location
- Hazard type
- Date
- Reason flagged as anomalous

---

## 🚀 How to Use

### Option 1: Via Dashboard

1. **Upload your incident data** to the dashboard
2. Wait for analysis to complete
3. Click the **"📄 Export PDF Report"** button (appears after analysis)
4. PDF automatically downloads to your computer

### Option 2: Programmatically

```python
from leucad_core_v3_demo import (
    analyze_incident_report,
    detect_temporal_patterns,
    detect_sequential_patterns,
    detect_anomalies,
    generate_summary,
    generate_insights
)
from leucad_report_generator import generate_leucad_report

# Run analysis
df, patterns, no_hazards = analyze_incident_report("your_data.csv")
temporal = detect_temporal_patterns(df)
sequential = detect_sequential_patterns(df)
anomalies = detect_anomalies(df, patterns)
summary = generate_summary(patterns)
insights = generate_insights(df, patterns, temporal, sequential, anomalies)

# Generate PDF
generate_leucad_report(
    "output_report.pdf",
    df, patterns, temporal, sequential,
    anomalies, summary, insights,
    report_title="My Safety Analysis"
)
```

### Option 3: Test Script

```bash
# Using the included test script
python test_pdf_export.py

# Generates: leucad_sample_report.pdf
```

---

## 🛠️ Installation

### Install Required Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
- `reportlab` - PDF generation
- `kaleido` - Chart image export (for plotly)
- `pandas`, `numpy` - Data processing
- `plotly` - Charts and visualizations

### Verify Installation

```bash
python -c "import reportlab; import kaleido; print('✅ All dependencies installed')"
```

---

## 📐 Technical Details

### PDF Specifications
- **Page Size**: US Letter (8.5" x 11")
- **Margins**: 0.75" (left/right), 1" (top), 0.75" (bottom)
- **Font**: Helvetica (built-in, no external fonts needed)
- **Color Scheme**: Purple theme (#667eea, #764ba2)
- **File Size**: Typically 500KB - 2MB depending on data

### Chart Export
- **Format**: PNG images embedded in PDF
- **Resolution**: 800x600 pixels
- **DPI**: 96 (screen quality, good balance)
- Charts are temporarily saved and cleaned up automatically

### Data Handling
- All analysis data is serialized to JSON for storage
- DataFrames are reconstructed for PDF generation
- Temporal files are cleaned up after generation

---

## 🎨 Customization

### Change Report Title
```python
generate_leucad_report(
    "report.pdf",
    ...,
    report_title="Q1 2024 Safety Review"
)
```

### Modify Styling

Edit `leucad_report_generator.py`:

```python
# Change color scheme
self.styles.add(ParagraphStyle(
    name='CustomTitle',
    textColor=colors.HexColor('#YOUR_COLOR'),
    ...
))

# Adjust table colors
('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#YOUR_COLOR'))
```

### Add Custom Sections

```python
def _create_custom_section(self, data):
    story = []
    story.append(Paragraph("My Custom Section", self.styles['SectionHeader']))
    # Add your content
    return story

# Then add to generate_report():
story.extend(self._create_custom_section(custom_data))
```

---

## 🔧 Troubleshooting

### Issue: "kaleido" package not found

**Solution:**
```bash
pip install kaleido --break-system-packages
```

### Issue: Charts not appearing in PDF

**Possible causes:**
1. Kaleido not installed properly
2. Insufficient disk space for temp files
3. Permission issues

**Solution:**
```bash
# Reinstall kaleido
pip uninstall kaleido
pip install kaleido

# Check temp directory permissions
python -c "import tempfile; print(tempfile.gettempdir())"
```

### Issue: PDF generation is slow

**Normal behavior:**
- Small datasets (<50 incidents): 2-5 seconds
- Medium datasets (50-200 incidents): 5-15 seconds
- Large datasets (>200 incidents): 15-30 seconds

**Optimization tips:**
- Limit anomalies table to top 20 (already implemented)
- Reduce chart resolution in code if needed
- Use smaller date ranges

### Issue: Unicode characters appear as boxes

**Cause:** ReportLab's built-in fonts don't support all Unicode

**Solution:** Already handled! The code uses:
- `<sub>` and `<super>` tags instead of Unicode subscripts/superscripts
- Standard ASCII characters for symbols
- Emoji in section headers are converted to text

---

## 📊 Example Output

### Sample Report Structure:

```
┌────────────────────────────────────┐
│  🛡️ Leucad v3                      │
│  Workplace Risk Analysis Report    │
│                                    │
│  Total Incidents: 30               │
│  Period: 2024-01-15 to 2024-03-28 │
└────────────────────────────────────┘

🎯 Key Insights
• Highest risk: Production Floor (20.6)
• Most critical: Behavioral hazards
• Riskiest day: Thursday

📊 Top Risk Patterns
[Professional table with 15 rows]

🗺️ Risk Heatmap
[Color-coded matrix visualization]

📅 Temporal Analysis
[Bar charts for day/month patterns]

🔗 Hazard Combinations
[Table of co-occurring hazards]

🚨 Anomalies Detected
[Table of unusual incidents]
```

---

## 💡 Best Practices

### 1. **Data Quality**
- Ensure dates are properly formatted
- Use consistent location names
- Fill required fields completely
- Clean data produces better reports

### 2. **Report Timing**
- Generate reports weekly/monthly for trends
- Create separate reports per department
- Archive reports for compliance

### 3. **Distribution**
- Share with safety managers
- Include in board presentations
- Attach to incident investigations
- Use for regulatory compliance

### 4. **Action Items**
- Review anomalies immediately
- Address high-priority patterns first
- Track mitigation implementation
- Compare reports over time

---

## 🔐 Security & Compliance

### Data Privacy
- Reports contain incident data - handle securely
- No data is transmitted externally
- All processing is local

### Compliance
Reports support:
- OSHA recordkeeping requirements
- ISO 45001 risk assessment documentation
- Internal audit trails
- Management review processes

### Storage Recommendations
- Archive reports for minimum 5 years
- Use version control for tracking
- Secure storage for sensitive data
- Regular backups

---

## 🚀 Performance

### Benchmarks (typical laptop)

| Dataset Size | Analysis Time | PDF Generation | Total Time |
|--------------|---------------|----------------|------------|
| 30 incidents | 2-3 sec       | 3-5 sec        | 5-8 sec    |
| 100 incidents| 5-7 sec       | 5-8 sec        | 10-15 sec  |
| 500 incidents| 15-20 sec     | 8-12 sec       | 23-32 sec  |
| 1000+ incidents | 30-45 sec  | 10-15 sec      | 40-60 sec  |

### Memory Usage
- Small datasets: ~100-200 MB
- Large datasets: ~500 MB - 1 GB
- Peak usage during chart generation

---

## 📝 Future Enhancements

Potential additions:
- [ ] Multi-language support
- [ ] Custom branding/logos
- [ ] Email distribution
- [ ] Automated scheduling
- [ ] Trend comparison with previous reports
- [ ] Interactive PDF forms
- [ ] Digital signatures
- [ ] Executive summary page
- [ ] Cost analysis section

---

## 🤝 Support

For issues or questions:
1. Check this documentation
2. Review error messages carefully
3. Verify all dependencies installed
4. Test with sample data first

---

Built with 💜 for workplace safety
