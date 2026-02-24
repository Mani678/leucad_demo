#!/usr/bin/env python3
"""
Generate Leucad v3 - Gap Analysis & Roadmap PDF
Comprehensive document covering all missing features and implementation priorities
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether, ListFlowable, ListItem
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from datetime import datetime

def create_gap_analysis_pdf():
    """Generate comprehensive gap analysis PDF"""
    
    filename = "Leucad_v3_Gap_Analysis_and_Roadmap.pdf"
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=1*inch,
        bottomMargin=0.75*inch
    )
    
    # Setup styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Title'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    section_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#e74c3c'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold',
        borderWidth=2,
        borderColor=colors.HexColor('#e74c3c'),
        borderPadding=8,
        backColor=colors.HexColor('#fef5f5')
    )
    
    subsection_style = ParagraphStyle(
        'SubSection',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#3498db'),
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    emphasis_style = ParagraphStyle(
        'Emphasis',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#e74c3c'),
        fontName='Helvetica-Bold',
        backColor=colors.HexColor('#fff5f5'),
        borderWidth=1,
        borderColor=colors.HexColor('#e74c3c'),
        borderPadding=8,
        leftIndent=20,
        rightIndent=20
    )
    
    success_style = ParagraphStyle(
        'Success',
        parent=styles['Normal'],
        fontSize=11,
        textColor=colors.HexColor('#27ae60'),
        fontName='Helvetica-Bold',
        backColor=colors.HexColor('#f0fff4'),
        borderWidth=1,
        borderColor=colors.HexColor('#27ae60'),
        borderPadding=8,
        leftIndent=20,
        rightIndent=20
    )
    
    # Build story
    story = []
    
    # Cover page
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("Leucad v3", title_style))
    story.append(Paragraph("Gap Analysis & Implementation Roadmap", styles['Heading2']))
    story.append(Spacer(1, 0.5*inch))
    
    meta_data = [
        f"<b>Document Type:</b> Technical Gap Analysis",
        f"<b>Version:</b> 1.0",
        f"<b>Generated:</b> {datetime.now().strftime('%B %d, %Y')}",
        f"<b>Purpose:</b> Pre-Demo Testing Review",
        f"<b>Status:</b> Current MVP at 70% Phase 1 Completion"
    ]
    
    for item in meta_data:
        story.append(Paragraph(item, styles['Normal']))
        story.append(Spacer(1, 8))
    
    story.append(PageBreak())
    
    # Table of Contents
    story.append(Paragraph("Table of Contents", section_style))
    story.append(Spacer(1, 12))
    
    toc_items = [
        "1. Executive Summary",
        "2. What We Built (Current State)",
        "3. Critical Gaps - Infrastructure",
        "4. Critical Gaps - Intelligence & AI",
        "5. Critical Gaps - Data Ingestion",
        "6. Health & Safety KPI Gaps",
        "7. Production Readiness Gaps",
        "8. Priority Matrix & Implementation Timeline",
        "9. Phase 1 Completion Requirements",
        "10. Recommendations for Demo Testing"
    ]
    
    for item in toc_items:
        story.append(Paragraph(item, styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(PageBreak())
    
    # Section 1: Executive Summary
    story.append(Paragraph("1. Executive Summary", section_style))
    story.append(Spacer(1, 12))
    
    exec_summary = """
    Leucad v3 has achieved a <b>solid foundation (70% of Phase 1)</b> with excellent pattern 
    detection capabilities, professional dashboard, and automated PDF reporting. However, 
    several critical components are missing for full production deployment and regulatory 
    compliance.
    """
    story.append(Paragraph(exec_summary, styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Status box
    story.append(Paragraph("<b>CURRENT STATUS:</b>", success_style))
    story.append(Spacer(1, 8))
    
    status_items = [
        "✅ <b>Pattern Detection:</b> 90% complete - Excellent AI capabilities",
        "✅ <b>Dashboard:</b> 95% complete - Production-quality UI",
        "✅ <b>PDF Reports:</b> 100% complete - Professional output",
        "⚠️ <b>Data Ingestion:</b> 60% complete - CSV only, needs multi-format",
        "❌ <b>Database:</b> 0% complete - Critical blocker",
        "❌ <b>H&S KPIs:</b> 25% complete - Missing regulatory metrics",
        "⚠️ <b>Production Ready:</b> 60% complete - Needs auth & deployment"
    ]
    
    for item in status_items:
        story.append(Paragraph(item, styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(PageBreak())
    
    # Section 2: What We Built
    story.append(Paragraph("2. What We Built (Current State)", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("2.1 Achievements", subsection_style))
    achievements = [
        "<b>AI-Powered Hazard Detection:</b> NLP-based semantic understanding with confidence scoring",
        "<b>Pattern Recognition:</b> Temporal, sequential, and anomaly detection beyond human capability",
        "<b>Risk Scoring:</b> Multi-factor calculation (severity × likelihood × frequency × confidence)",
        "<b>Interactive Dashboard:</b> Professional web interface with charts, heatmaps, and tables",
        "<b>PDF Report Generation:</b> Automated export with all analysis sections",
        "<b>Data Validation:</b> Comprehensive input validation and error handling",
        "<b>Mitigation Recommendations:</b> Category-specific actionable guidance"
    ]
    
    for achievement in achievements:
        story.append(Paragraph(f"• {achievement}", styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("2.2 Technical Stack", subsection_style))
    
    tech_data = [
        ['Component', 'Technology', 'Status'],
        ['Backend', 'Python 3.x', '✅ Complete'],
        ['AI/ML', 'Sentence Transformers, NLP', '✅ Complete'],
        ['Data Processing', 'Pandas, NumPy', '✅ Complete'],
        ['Dashboard', 'Dash (React-based)', '✅ Complete'],
        ['Charts', 'Plotly', '✅ Complete'],
        ['PDF Generation', 'ReportLab', '✅ Complete'],
        ['Database', 'None', '❌ Missing'],
        ['Authentication', 'None', '❌ Missing'],
        ['Deployment', 'Local only', '⚠️ Partial']
    ]
    
    tech_table = Table(tech_data, colWidths=[2*inch, 2.5*inch, 1.5*inch])
    tech_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9f9f9')])
    ]))
    
    story.append(tech_table)
    story.append(PageBreak())
    
    # Section 3: Critical Infrastructure Gaps
    story.append(Paragraph("3. Critical Gaps - Infrastructure", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>⚠️ CRITICAL BLOCKER:</b> These gaps prevent production deployment", emphasis_style))
    story.append(Spacer(1, 12))
    
    # Gap 3.1: Database
    story.append(Paragraph("3.1 Database Layer (CRITICAL)", subsection_style))
    
    db_missing = """
    <b>Current State:</b> All data exists only in memory. When the dashboard closes, 
    everything is lost. No historical tracking, no user data, no persistent storage.
    """
    story.append(Paragraph(db_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Missing:</b>", styles['Normal']))
    db_gaps = [
        "PostgreSQL or SQLite implementation",
        "Incident history storage",
        "User account management",
        "Historical trend comparison (month-over-month)",
        "Session persistence",
        "Data backup and recovery"
    ]
    
    for gap in db_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Impact:</b>", styles['Normal']))
    story.append(Paragraph(
        "Cannot track improvements over time, cannot build adaptive learning, "
        "cannot support multiple users, cannot generate trend reports.",
        styles['Normal']
    ))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Fix:</b> 3-5 days", emphasis_style))
    story.append(Spacer(1, 12))
    
    # Gap 3.2: Authentication
    story.append(Paragraph("3.2 User Authentication & Authorization (CRITICAL)", subsection_style))
    
    auth_missing = """
    <b>Current State:</b> No login system. Anyone with the URL can access everything. 
    No user roles, no access control, no audit logging.
    """
    story.append(Paragraph(auth_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Missing:</b>", styles['Normal']))
    auth_gaps = [
        "Login/logout functionality",
        "User registration system",
        "Role-based access (Admin, Manager, Viewer)",
        "Multi-tenant support (company isolation)",
        "Password encryption and security",
        "Session management",
        "Audit logging (who did what, when)"
    ]
    
    for gap in auth_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Fix:</b> 3-5 days", emphasis_style))
    
    story.append(PageBreak())
    
    # Gap 3.3: Cloud Deployment
    story.append(Paragraph("3.3 Cloud Deployment (HIGH PRIORITY)", subsection_style))
    
    cloud_missing = """
    <b>Current State:</b> Runs on localhost:8050 only. Cannot be accessed remotely. 
    No HTTPS, no scalability, no production infrastructure.
    """
    story.append(Paragraph(cloud_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Missing:</b>", styles['Normal']))
    cloud_gaps = [
        "AWS/Azure/GCP deployment setup",
        "HTTPS/SSL certificates",
        "Domain configuration",
        "Production database hosting",
        "Load balancing (for multiple users)",
        "Backup and disaster recovery",
        "Monitoring and logging (Sentry, CloudWatch)",
        "Auto-scaling configuration"
    ]
    
    for gap in cloud_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Fix:</b> 1-2 weeks (first deployment)", emphasis_style))
    
    story.append(PageBreak())
    
    # Section 4: Intelligence & AI Gaps
    story.append(Paragraph("4. Critical Gaps - Intelligence & AI", section_style))
    story.append(Spacer(1, 12))
    
    # Gap 4.1: Adaptive Learning
    story.append(Paragraph("4.1 Adaptive Learning & Memory (MAJOR GAP)", subsection_style))
    
    learning_missing = """
    <b>Current State:</b> Uses fixed rules and thresholds. Does not learn or improve 
    from feedback. Same accuracy on day 1 and day 1000.
    """
    story.append(Paragraph(learning_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>Your Vision:</b> 'Leucad gets smarter over time. The more reports it sees, the better it understands.'", emphasis_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Missing:</b>", styles['Normal']))
    learning_gaps = [
        "Feedback loop (users mark predictions as correct/incorrect)",
        "Automatic threshold adjustment based on accuracy",
        "Learning company-specific patterns",
        "Historical pattern evolution tracking",
        "Model retraining capability",
        "Confidence improvement over time"
    ]
    
    for gap in learning_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "<b>Why Missing:</b> Requires database to store feedback and historical patterns. "
        "Cannot implement without persistent storage.",
        styles['Normal']
    ))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Fix:</b> 1-2 weeks (requires database first)", emphasis_style))
    story.append(Spacer(1, 12))
    
    # Gap 4.2: Natural Language Generation
    story.append(Paragraph("4.2 Conversational Natural Language (MEDIUM PRIORITY)", subsection_style))
    
    nlg_comparison = [
        ['Current Output', 'Your Vision'],
        [
            'Highest risk location: Production Floor (20.6)',
            'Your night shift in Zone C has a rising risk of slips over the past 2 weeks'
        ],
        [
            'Most critical hazard: Behavioral',
            'This primarily affects new hires handling heavy machinery without PPE'
        ],
        [
            'Recommendation: Conduct safety training',
            'Recommend: Add floor mats, retrain staff, and enforce PPE protocols'
        ]
    ]
    
    nlg_table = Table(nlg_comparison, colWidths=[3*inch, 3*inch])
    nlg_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#95a5a6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#ecf0f1'), colors.white])
    ]))
    
    story.append(nlg_table)
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Fix:</b> 2-3 days", emphasis_style))
    
    story.append(PageBreak())
    
    # Gap 4.3: Advanced ML Clustering
    story.append(Paragraph("4.3 Advanced ML Clustering (MEDIUM PRIORITY)", subsection_style))
    
    ml_missing = """
    <b>Current Approach:</b> Rule-based grouping by location and predefined categories. 
    Uses fixed hazard types (Physical, Chemical, etc.).
    """
    story.append(Paragraph(ml_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What Could Be Added:</b>", styles['Normal']))
    ml_gaps = [
        "K-means clustering for automatic hazard grouping",
        "DBSCAN for density-based pattern discovery",
        "Unsupervised learning to discover new hazard categories",
        "Similarity-based incident clustering",
        "Dynamic category creation based on data",
        "Hierarchical clustering for multi-level patterns"
    ]
    
    for gap in ml_gaps:
        story.append(Paragraph(f"⚠️ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Add:</b> 3-5 days", emphasis_style))
    
    story.append(PageBreak())
    
    # Section 5: Data Ingestion Gaps
    story.append(Paragraph("5. Critical Gaps - Data Ingestion", section_style))
    story.append(Spacer(1, 12))
    
    ingestion_intro = """
    <b>Current Capability:</b> CSV and Excel files only, with rigid schema requirements. 
    Cannot process PDFs, logs, or unstructured documents.
    """
    story.append(Paragraph(ingestion_intro, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>Your Phase 1 Vision:</b> 'Ingests incident reports, safety audits, maintenance logs, compliance documents, near miss records'", emphasis_style))
    story.append(Spacer(1, 12))
    
    # Gap 5.1: PDF Ingestion
    story.append(Paragraph("5.1 PDF Safety Audit Ingestion", subsection_style))
    
    pdf_gaps = [
        "Parse PDF audit reports",
        "Extract structured findings",
        "Identify hazards from text",
        "Map to risk categories",
        "Handle multiple PDF formats",
        "OCR for scanned documents"
    ]
    
    for gap in pdf_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Effort:</b> 2-3 days", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Gap 5.2: Maintenance Logs
    story.append(Paragraph("5.2 Maintenance Log Parsing", subsection_style))
    
    log_gaps = [
        "Parse equipment maintenance logs",
        "Extract failure patterns",
        "Link equipment failures to incidents",
        "Timestamp correlation",
        "Equipment tracking"
    ]
    
    for gap in log_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Effort:</b> 2-3 days", styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Gap 5.3: Flexible Schema
    story.append(Paragraph("5.3 Flexible Schema Handling", subsection_style))
    
    schema_missing = """
    <b>Current Limitation:</b> Requires exact columns (Description, Severity, Likelihood, 
    Location, Date). Fails if column names differ or data structure varies.
    """
    story.append(Paragraph(schema_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Needed:</b>", styles['Normal']))
    schema_gaps = [
        "Auto-detect column names (e.g., 'Incident Description' → Description)",
        "Handle missing fields gracefully",
        "Support custom company fields",
        "Multiple language support",
        "Flexible date format parsing",
        "Infer severity/likelihood if missing"
    ]
    
    for gap in schema_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Effort:</b> 2-3 days", styles['Normal']))
    
    story.append(PageBreak())
    
    # Section 6: Health & Safety KPI Gaps
    story.append(Paragraph("6. Health & Safety KPI Gaps", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph(
        "<b>CRITICAL FINDING:</b> Only 25% of standard H&S KPIs are implemented. "
        "Missing most regulatory compliance metrics.",
        emphasis_style
    ))
    story.append(Spacer(1, 12))
    
    # KPI Table
    kpi_data = [
        ['KPI / Metric', 'Status', 'Required For'],
        ['Risk Scoring', '✅ Done', 'Internal analysis'],
        ['Hazard Identification Rate', '✅ Done', 'Pattern detection'],
        ['Severity Classification', '⚠️ Partial', 'Risk assessment'],
        ['Incident Frequency', '⚠️ Partial', 'Trend tracking'],
        ['LTIFR (Lost Time Injury)', '❌ Missing', 'OSHA, Nigerian OSHA'],
        ['TRIFR (Total Recordable)', '❌ Missing', 'OSHA, ISO 45001'],
        ['DART Rate', '❌ Missing', 'OSHA compliance'],
        ['Severity Rate', '❌ Missing', 'Nigerian Factories Act'],
        ['Near Miss Rate', '❌ Missing', 'Leading indicators'],
        ['PPE Compliance Rate', '❌ Missing', 'Safety culture'],
        ['Training Completion', '❌ Missing', 'Proactive metrics'],
        ['Audit Compliance Score', '❌ Missing', 'ISO 45001'],
        ['Corrective Action Rate', '❌ Missing', 'Follow-up tracking']
    ]
    
    kpi_table = Table(kpi_data, colWidths=[2.5*inch, 1*inch, 2.5*inch])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fff5f5')])
    ]))
    
    story.append(kpi_table)
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("6.1 Why KPIs Are Missing", subsection_style))
    
    kpi_reasons = """
    The primary reason most KPIs cannot be calculated is <b>missing data fields</b> in the 
    incident reports:
    """
    story.append(Paragraph(kpi_reasons, styles['Normal']))
    story.append(Spacer(1, 12))
    
    missing_data = [
        "<b>Hours Worked:</b> Required for all rate-based KPIs (LTIFR, TRIFR, etc.)",
        "<b>Days Lost:</b> Needed for severity rate calculations",
        "<b>Injury Classification:</b> Medical treatment vs. first aid vs. near miss",
        "<b>Employee Count:</b> For per-capita calculations",
        "<b>Training Records:</b> For proactive metrics",
        "<b>Audit Results:</b> For compliance scoring",
        "<b>Corrective Actions:</b> For completion tracking"
    ]
    
    for item in missing_data:
        story.append(Paragraph(f"❌ {item}", styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("<b>Effort to Fix:</b> 5-7 days to add KPI calculations and expand data schema", emphasis_style))
    
    story.append(PageBreak())
    
    # Section 7: Production Readiness
    story.append(Paragraph("7. Production Readiness Gaps", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("7.1 Real-Time Capabilities", subsection_style))
    
    realtime_missing = """
    <b>Current State:</b> Batch processing only. Upload file → Wait for analysis → View results. 
    No real-time monitoring, no streaming data, no live alerts.
    """
    story.append(Paragraph(realtime_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Missing:</b>", styles['Normal']))
    realtime_gaps = [
        "Real-time incident notification system",
        "Email alerts for critical patterns",
        "SMS notifications",
        "Slack/Teams integration",
        "Threshold-based automatic alerts",
        "Live dashboard updates",
        "Streaming data processing"
    ]
    
    for gap in realtime_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Effort:</b> 2-3 days", styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("7.2 API Endpoints", subsection_style))
    
    api_missing = """
    <b>Current State:</b> Web dashboard only. No programmatic access, no external integrations.
    """
    story.append(Paragraph(api_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Needed (for Phase 2 IoT integration):</b>", styles['Normal']))
    api_gaps = [
        "REST API for incident submission",
        "API for analysis retrieval",
        "Webhook support for sensor data",
        "Authentication tokens (API keys)",
        "Rate limiting",
        "API documentation (Swagger/OpenAPI)"
    ]
    
    for gap in api_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Effort:</b> 1 week", styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("7.3 Testing & Quality Assurance", subsection_style))
    
    testing_missing = """
    <b>Current State:</b> Basic manual testing only. No automated test suite, no CI/CD pipeline.
    """
    story.append(Paragraph(testing_missing, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>What's Missing:</b>", styles['Normal']))
    testing_gaps = [
        "Unit tests for core functions",
        "Integration tests for dashboard",
        "Performance benchmarking",
        "Load testing (100+ concurrent users)",
        "Edge case testing",
        "Automated regression testing",
        "CI/CD pipeline (GitHub Actions)"
    ]
    
    for gap in testing_gaps:
        story.append(Paragraph(f"❌ {gap}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 8))
    story.append(Paragraph("<b>Effort:</b> 1-2 weeks", styles['Normal']))
    
    story.append(PageBreak())
    
    # Section 8: Priority Matrix
    story.append(Paragraph("8. Priority Matrix & Implementation Timeline", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("8.1 Priority Classification", subsection_style))
    story.append(Spacer(1, 12))
    
    priority_data = [
        ['Priority', 'Gaps', 'Impact', 'Timeline'],
        [
            '🔴 CRITICAL',
            'Database, Authentication, Cloud Deploy',
            'Blocks production use',
            '2-3 weeks'
        ],
        [
            '🟡 HIGH',
            'Multi-source ingestion, Adaptive learning, H&S KPIs',
            'Limits functionality',
            '2-3 weeks'
        ],
        [
            '🟢 MEDIUM',
            'NLG, ML clustering, Alerting, APIs',
            'Improves quality',
            '2-3 weeks'
        ],
        [
            '🔵 LOW',
            'Mobile app, Custom dashboards, Documentation',
            'Nice-to-have',
            '4+ weeks'
        ]
    ]
    
    priority_table = Table(priority_data, colWidths=[1.2*inch, 2.3*inch, 1.5*inch, 1*inch])
    priority_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#ecf0f1'), colors.white])
    ]))
    
    story.append(priority_table)
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("8.2 Recommended Implementation Sequence", subsection_style))
    story.append(Spacer(1, 12))
    
    phases_data = [
        ['Phase', 'Focus', 'Duration', 'Deliverable'],
        ['Demo Phase', 'Test current MVP', '1-2 weeks', 'User feedback, requirements'],
        ['Phase A', 'Database + Auth', '1 week', 'Data persistence, user management'],
        ['Phase B', 'H&S KPIs', '1 week', 'Regulatory compliance metrics'],
        ['Phase C', 'Multi-source ingestion', '1 week', 'PDF, logs, flexible schema'],
        ['Phase D', 'Cloud deployment', '1 week', 'Production infrastructure'],
        ['Phase E', 'Adaptive learning', '2 weeks', 'ML that improves over time'],
        ['Phase F', 'APIs & integrations', '1 week', 'Phase 2 preparation']
    ]
    
    phases_table = Table(phases_data, colWidths=[1*inch, 2*inch, 1*inch, 2*inch])
    phases_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#d5f4e6'), colors.white])
    ]))
    
    story.append(phases_table)
    story.append(Spacer(1, 12))
    
    story.append(Paragraph(
        "<b>Total Timeline to 100% Phase 1:</b> 8-10 weeks (after demo feedback)",
        emphasis_style
    ))
    
    story.append(PageBreak())
    
    # Section 9: Phase 1 Completion Requirements
    story.append(Paragraph("9. Phase 1 Completion Requirements", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("9.1 Minimum Requirements for Production Launch", subsection_style))
    story.append(Spacer(1, 12))
    
    min_reqs = [
        "✅ <b>Core Intelligence:</b> Already excellent (pattern detection, risk scoring)",
        "❌ <b>Database:</b> Must add - Cannot launch without data persistence",
        "❌ <b>Authentication:</b> Must add - Security requirement",
        "⚠️ <b>Multi-source ingestion:</b> At least PDF support for audits",
        "⚠️ <b>H&S KPIs:</b> At least top 5 (LTIFR, TRIFR, Severity, Incident Rate, Near Miss)",
        "❌ <b>Cloud deployment:</b> Must add - Cannot sell localhost-only",
        "⚠️ <b>Documentation:</b> User manual and admin guide"
    ]
    
    for req in min_reqs:
        story.append(Paragraph(req, styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("9.2 Nice-to-Have for Competitive Advantage", subsection_style))
    story.append(Spacer(1, 12))
    
    nice_to_have = [
        "Adaptive learning (learns from feedback)",
        "Advanced ML clustering",
        "Real-time alerting",
        "Mobile app",
        "API endpoints",
        "Natural language generation (conversational insights)"
    ]
    
    for item in nice_to_have:
        story.append(Paragraph(f"• {item}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(PageBreak())
    
    # Section 10: Demo Testing Recommendations
    story.append(Paragraph("10. Recommendations for Demo Testing", section_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("<b>Your Decision: Test current MVP first ✅ CORRECT APPROACH</b>", success_style))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph("10.1 What You CAN Demo Now", subsection_style))
    story.append(Spacer(1, 12))
    
    can_demo = [
        "<b>Pattern Detection:</b> Show how Leucad finds hidden correlations in incidents",
        "<b>Risk Scoring:</b> Demonstrate priority ranking and risk heatmaps",
        "<b>Temporal Analysis:</b> 'Your Thursdays are dangerous' - time-based insights",
        "<b>Anomaly Detection:</b> Unusual incidents flagged automatically",
        "<b>PDF Reports:</b> One-click professional report generation",
        "<b>Dashboard UX:</b> Professional, intuitive interface"
    ]
    
    for item in can_demo:
        story.append(Paragraph(f"✅ {item}", styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("10.2 What You CANNOT Demo (Be Honest)", subsection_style))
    story.append(Spacer(1, 12))
    
    cannot_demo = [
        "Historical trend comparison (no database)",
        "Multi-source ingestion (CSV only)",
        "Learning/adaptation over time",
        "OSHA compliance KPIs",
        "Multi-user access",
        "Real-time monitoring"
    ]
    
    for item in cannot_demo:
        story.append(Paragraph(f"❌ {item}", styles['Normal']))
        story.append(Spacer(1, 4))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("10.3 Key Questions to Ask During Demo", subsection_style))
    story.append(Spacer(1, 12))
    
    demo_questions = [
        "Do you find the pattern detection valuable?",
        "Are the insights actionable?",
        "What data sources do you currently use? (To prioritize multi-source)",
        "Which KPIs are most important to you? (To prioritize implementation)",
        "Would you pay for this? How much?",
        "What's missing that would make this a must-have?"
    ]
    
    for q in demo_questions:
        story.append(Paragraph(f"• {q}", styles['Normal']))
        story.append(Spacer(1, 6))
    
    story.append(Spacer(1, 12))
    story.append(Paragraph("10.4 Positioning for Demo", subsection_style))
    story.append(Spacer(1, 12))
    
    positioning = """
    <b>Recommended Pitch:</b><br/>
    "Leucad is an <b>AI-powered Risk Intelligence Platform</b> that analyzes your incident 
    reports to find hidden patterns humans miss. We're currently testing our MVP with 
    select partners. This demo shows our core pattern detection capabilities - we're 
    gathering feedback to prioritize which additional features to build next."
    """
    story.append(Paragraph(positioning, styles['Normal']))
    story.append(Spacer(1, 12))
    
    story.append(Paragraph(
        "<b>Be transparent about MVP status.</b> Smart customers appreciate honesty and "
        "will give better feedback if they know you're still building.",
        emphasis_style
    ))
    
    story.append(PageBreak())
    
    # Final Summary
    story.append(Paragraph("Summary & Next Steps", section_style))
    story.append(Spacer(1, 12))
    
    summary_points = [
        "<b>Current State:</b> 70% of Phase 1 complete. Excellent pattern detection, professional dashboard, missing infrastructure.",
        
        "<b>Strengths:</b> AI intelligence is solid. Pattern recognition exceeds expectations. Dashboard is production-quality.",
        
        "<b>Critical Gaps:</b> No database (blocks everything), no authentication (security risk), no cloud deployment (can't sell).",
        
        "<b>H&S Compliance:</b> Only 25% of standard KPIs implemented. Need to add regulatory metrics for enterprise sales.",
        
        "<b>Demo Strategy:</b> ✅ Correct to test now. Focus on intelligence capabilities, be transparent about MVP status.",
        
        "<b>After Demo:</b> Prioritize gaps based on user feedback. Most likely order: Database → Auth → KPIs → Cloud → Learning.",
        
        "<b>Timeline to 100%:</b> 8-10 weeks of focused development after demo feedback."
    ]
    
    for point in summary_points:
        story.append(Paragraph(point, styles['Normal']))
        story.append(Spacer(1, 12))
    
    story.append(Spacer(1, 20))
    story.append(Paragraph(
        "<b>Bottom Line:</b> You have a strong foundation that demonstrates real AI value. "
        "Demo it, learn from users, then build what matters most to them. This is the "
        "right approach.",
        success_style
    ))
    
    story.append(Spacer(1, 20))
    story.append(Paragraph("—", styles['Normal']))
    story.append(Paragraph(
        f"Document generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
        styles['Normal']
    ))
    story.append(Paragraph("For internal review before demo testing", styles['Normal']))
    
    # Build PDF
    doc.build(story)
    print(f"✅ PDF generated: {filename}")
    return filename

if __name__ == "__main__":
    print("="*60)
    print("Generating Leucad v3 Gap Analysis PDF...")
    print("="*60)
    filename = create_gap_analysis_pdf()
    print(f"\n📄 Complete! PDF saved as: {filename}")
    print("\n📊 Contents:")
    print("  • Executive Summary")
    print("  • Current State Assessment")
    print("  • 16 Critical Gaps Identified")
    print("  • H&S KPI Analysis")
    print("  • Priority Matrix")
    print("  • Implementation Timeline")
    print("  • Demo Testing Guide")
    print("\n" + "="*60)
