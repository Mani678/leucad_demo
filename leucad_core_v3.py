# leucad_core_v3.py
"""
Leucad v3 – Advanced AI Hazard Pattern Detection Engine
Features:
- Optimized NLP-based hazard detection with caching
- Enhanced negation detection
- Per-hazard confidence tracking
- Temporal, sequential, and anomaly pattern detection
- Configurable similarity thresholds
- Better handling of missing hazards
- Risk score normalization
"""

import pandas as pd
import numpy as np
import re
from sentence_transformers import SentenceTransformer, util
from datetime import datetime
from collections import defaultdict
import warnings
warnings.filterwarnings('ignore')

# Lazy-loaded model singleton
_model = None
def get_model():
    global _model
    if _model is None:
        print("Loading sentence transformer model...")
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

# Configuration
CONFIG = {
    'similarity_threshold': {
        'Physical': 0.55,
        'Chemical': 0.65,
        'Biological': 0.65,
        'Ergonomic': 0.60,
        'Electrical': 0.65,
        'Mechanical': 0.60,
        'Behavioral': 0.55
    },
    'default_threshold': 0.60,
    'risk_score_cap': 100.0
}

# Hazard categories & example phrases
HAZARD_CATEGORIES = {
    "Physical": ["slip", "trip", "fall", "fell", "tumble", "impact", "collision", "dropped", "stumble"],
    "Chemical": ["spill", "exposure", "gas leak", "toxic", "fumes", "chemical", "vapors", "corrosive"],
    "Biological": ["virus", "bacteria", "infection", "contamination", "biohazard", "pathogen"],
    "Ergonomic": ["strain", "repetitive", "posture", "manual handling", "lifting", "back pain", "RSI"],
    "Electrical": ["shock", "current", "circuit", "electrical", "short", "electrocution", "voltage"],
    "Mechanical": ["machine", "equipment", "moving part", "entanglement", "caught", "crushing", "pinch point"],
    "Behavioral": ["fatigue", "lack of PPE", "unsafe behavior", "training", "rushed", "distracted", "complacency"]
}

# Precompute embeddings for hazard phrases (lazy loaded)
_hazard_embeddings = None
def get_hazard_embeddings():
    global _hazard_embeddings
    if _hazard_embeddings is None:
        print("Precomputing hazard embeddings...")
        model = get_model()
        _hazard_embeddings = {}
        for category, phrases in HAZARD_CATEGORIES.items():
            _hazard_embeddings[category] = model.encode(phrases, convert_to_tensor=True)
    return _hazard_embeddings

# Risk scoring weights
SEVERITY_WEIGHTS = {"Low": 1, "Moderate": 2, "High": 3, "Critical": 4}
LIKELIHOOD_WEIGHTS = {"Rare": 1, "Occasional": 2, "Likely": 3, "Frequent": 4}

# Mitigation recommendations
MITIGATION_MAP = {
    "Physical": "Provide PPE, install anti-slip mats, improve lighting, enforce housekeeping standards",
    "Chemical": "Ensure proper ventilation, provide MSDS, install emergency showers, enforce PPE usage",
    "Biological": "Sanitize areas regularly, provide PPE, implement hygiene protocols, vaccinate workers",
    "Ergonomic": "Adjust workstations, provide ergonomic training, implement job rotation, use lifting aids",
    "Electrical": "Inspect circuits regularly, provide lockout/tagout procedures, ensure proper grounding",
    "Mechanical": "Guard machinery, enforce safe operation procedures, provide training, implement maintenance schedule",
    "Behavioral": "Conduct safety training, enforce PPE compliance, implement fatigue management, monitor work hours"
}

def has_negation(text):
    """Enhanced negation detection"""
    negation_patterns = [
        r'\b(no|not|none|never|without|neither)\b',
        r'\b(didn\'t|wasn\'t|isn\'t|haven\'t|hasn\'t|won\'t)\b',
        r'\b(no\s+\w+\s+occurred)\b',
        r'\b(nothing|nobody)\b'
    ]
    return any(re.search(pattern, text, re.IGNORECASE) for pattern in negation_patterns)

def detect_hazards(description):
    """
    NLP-based hazard detection with per-hazard confidence
    Returns: (list of (hazard, confidence) tuples)
    """
    description = str(description).lower().strip()
    
    # Handle negation
    if has_negation(description):
        return []
    
    # Get model and embeddings
    model = get_model()
    hazard_embeddings = get_hazard_embeddings()
    
    # Compute description embedding
    desc_emb = model.encode(description, convert_to_tensor=True)
    
    detected = []
    for category, embeddings in hazard_embeddings.items():
        sim_scores = util.pytorch_cos_sim(desc_emb, embeddings)
        max_score = sim_scores.max().item()
        
        # Use category-specific threshold
        threshold = CONFIG['similarity_threshold'].get(category, CONFIG['default_threshold'])
        
        if max_score > threshold:
            detected.append((category, round(max_score, 3)))
    
    return detected

def clean_incident_data(df):
    """Enhanced data cleaning and validation"""
    print(f"Initial rows: {len(df)}")
    
    # Remove duplicates
    df = df.drop_duplicates()
    print(f"After deduplication: {len(df)}")
    
    # Check required columns
    required_cols = ['Description', 'Severity', 'Likelihood', 'Location', 'Date']
    missing_cols = [col for col in required_cols if col not in df.columns]
    if missing_cols:
        raise ValueError(f"Missing required columns: {missing_cols}")
    
    # Drop rows with missing critical data
    initial_len = len(df)
    df = df.dropna(subset=required_cols)
    if len(df) < initial_len:
        print(f"Dropped {initial_len - len(df)} rows with missing data")
    
    # Validate and clean Severity/Likelihood
    valid_severity = ["Low", "Moderate", "High", "Critical"]
    valid_likelihood = ["Rare", "Occasional", "Likely", "Frequent"]
    
    df = df[df['Severity'].isin(valid_severity)]
    df = df[df['Likelihood'].isin(valid_likelihood)]
    
    # Convert and validate dates
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.dropna(subset=['Date'])
    
    print(f"Final cleaned rows: {len(df)}")
    return df.reset_index(drop=True)

def risk_score(severity, likelihood, frequency, confidence):
    """Calculate risk score with confidence weighting and capping"""
    base_score = (
        SEVERITY_WEIGHTS.get(severity, 1) * 
        LIKELIHOOD_WEIGHTS.get(likelihood, 1) * 
        frequency
    )
    
    # Weight by confidence (0-1 range)
    weighted_score = base_score * confidence
    
    # Cap the risk score
    return min(weighted_score, CONFIG['risk_score_cap'])

def analyze_incident_report(file_path):
    """Main analysis function with enhanced hazard detection"""
    # Load data
    df = pd.read_csv(file_path) if file_path.endswith(".csv") else pd.read_excel(file_path)
    df = clean_incident_data(df)
    
    # Detect hazards (optimized - single pass)
    print("Detecting hazards...")
    hazard_data = df['Description'].apply(detect_hazards)
    
    # Separate rows with and without hazards
    df['HazardData'] = hazard_data
    df['HasHazards'] = df['HazardData'].apply(lambda x: len(x) > 0)
    
    # Track incidents with no detected hazards
    df_no_hazards = df[~df['HasHazards']].copy()
    print(f"Incidents with no detected hazards: {len(df_no_hazards)}")
    
    # Process incidents with hazards
    df_with_hazards = df[df['HasHazards']].copy()
    
    # Explode hazard data into separate columns
    df_with_hazards['Hazards'] = df_with_hazards['HazardData'].apply(
        lambda x: [h[0] for h in x]
    )
    df_with_hazards['HazardConfidence'] = df_with_hazards['HazardData'].apply(
        lambda x: [h[1] for h in x]
    )
    
    # Create exploded dataframe
    df_exploded = df_with_hazards.explode(['Hazards', 'HazardConfidence']).copy()
    
    # Calculate risk score for each hazard
    df_exploded['Frequency'] = 1
    df_exploded['RiskScore'] = df_exploded.apply(
        lambda row: risk_score(
            row['Severity'], 
            row['Likelihood'], 
            row['Frequency'], 
            row['HazardConfidence']
        ), 
        axis=1
    )
    
    # Aggregate patterns
    patterns = df_exploded.groupby(['Location', 'Hazards']).agg({
        'RiskScore': 'sum',
        'Frequency': 'sum',
        'HazardConfidence': 'mean'
    }).reset_index()
    
    patterns = patterns.sort_values('RiskScore', ascending=False).reset_index(drop=True)
    
    return df_exploded, patterns, df_no_hazards

def detect_temporal_patterns(df):
    """Detect time-based patterns in incidents"""
    df = df.copy()
    df['DayOfWeek'] = df['Date'].dt.day_name()
    df['Hour'] = df['Date'].dt.hour
    df['Month'] = df['Date'].dt.month
    df['MonthName'] = df['Date'].dt.month_name()
    
    patterns = {
        'by_day': df.groupby('DayOfWeek')['RiskScore'].agg(['sum', 'count', 'mean']).sort_values('sum', ascending=False),
        'by_month': df.groupby('MonthName')['RiskScore'].agg(['sum', 'count', 'mean']).sort_values('sum', ascending=False),
        'by_hour': df.groupby('Hour')['RiskScore'].agg(['sum', 'count', 'mean']).sort_values('sum', ascending=False),
    }
    
    return patterns

def detect_sequential_patterns(df, min_support=2):
    """
    Detect hazard combinations that frequently occur together
    at the same location within a time window
    """
    # Group by location and date
    df = df.copy()
    df['DateOnly'] = df['Date'].dt.date
    
    # Find hazard combinations per location per day
    combos = df.groupby(['Location', 'DateOnly'])['Hazards'].apply(list).reset_index()
    
    # Count hazard pairs
    from collections import Counter
    pair_counts = Counter()
    
    for hazard_list in combos['Hazards']:
        if len(hazard_list) > 1:
            # Get unique hazards in this incident group
            unique_hazards = list(set(hazard_list))
            # Create pairs
            for i in range(len(unique_hazards)):
                for j in range(i+1, len(unique_hazards)):
                    pair = tuple(sorted([unique_hazards[i], unique_hazards[j]]))
                    pair_counts[pair] += 1
    
    # Filter by minimum support
    frequent_pairs = {pair: count for pair, count in pair_counts.items() if count >= min_support}
    
    return sorted(frequent_pairs.items(), key=lambda x: x[1], reverse=True)

def detect_anomalies(df, patterns):
    """
    Detect anomalous hazards - unusual hazards for a location
    based on historical patterns
    """
    # Build profile of "normal" hazards per location
    location_profiles = patterns.groupby('Location')['Hazards'].apply(list).to_dict()
    
    # Find incidents with hazards not typical for their location
    anomalies = []
    
    for idx, row in df.iterrows():
        location = row['Location']
        hazard = row['Hazards']
        
        if location in location_profiles:
            typical_hazards = location_profiles[location]
            
            # Count frequency of this hazard at this location
            hazard_freq = typical_hazards.count(hazard)
            
            # If this hazard is rare at this location (appears only once)
            if hazard_freq == 1:
                anomalies.append({
                    'Location': location,
                    'Hazard': hazard,
                    'Date': row['Date'],
                    'Description': row['Description'],
                    'RiskScore': row['RiskScore'],
                    'Confidence': row['HazardConfidence'],
                    'Reason': f"{hazard} is unusual for {location}"
                })
    
    return pd.DataFrame(anomalies)

def generate_summary(patterns_df):
    """Generate actionable pattern summary with recommendations"""
    summary = []
    
    for idx, row in patterns_df.iterrows():
        location = row['Location']
        hazard = row['Hazards']
        risk_score_val = row['RiskScore']
        frequency = row['Frequency']
        confidence = row['HazardConfidence']
        
        # Get mitigation recommendation
        mitigation = MITIGATION_MAP.get(hazard, "Conduct risk assessment and implement appropriate controls")
        
        # Determine priority level
        if risk_score_val > 30:
            priority = "Critical"
        elif risk_score_val > 15:
            priority = "High"
        elif risk_score_val > 8:
            priority = "Medium"
        else:
            priority = "Low"
        
        summary.append({
            "Location": location,
            "Hazard": hazard,
            "Frequency": frequency,
            "RiskScore": round(risk_score_val, 2),
            "Confidence": round(confidence, 2),
            "Priority": priority,
            "RecommendedMitigation": mitigation
        })
    
    return pd.DataFrame(summary)

def generate_insights(df, patterns, temporal_patterns, sequential_patterns, anomalies):
    """Generate high-level insights from all pattern types"""
    insights = []
    
    # Top risk location
    top_location = patterns.groupby('Location')['RiskScore'].sum().idxmax()
    top_location_score = patterns.groupby('Location')['RiskScore'].sum().max()
    insights.append(f"Highest risk location: {top_location} (Total Risk Score: {top_location_score:.1f})")
    
    # Most common hazard
    top_hazard = patterns.loc[patterns['RiskScore'].idxmax(), 'Hazards']
    insights.append(f"Most critical hazard type: {top_hazard}")
    
    # Temporal insight
    if 'by_day' in temporal_patterns:
        riskiest_day = temporal_patterns['by_day'].index[0]
        insights.append(f"Riskiest day of week: {riskiest_day}")
    
    # Sequential patterns
    if sequential_patterns:
        top_combo = sequential_patterns[0]
        insights.append(f"Most common hazard combination: {top_combo[0][0]} + {top_combo[0][1]} (occurred {top_combo[1]} times)")
    
    # Anomalies
    if len(anomalies) > 0:
        insights.append(f"Detected {len(anomalies)} anomalous incidents requiring investigation")
    
    return insights

# Example usage
if __name__ == "__main__":
    print("="*60)
    print("LEUCAD v3 - AI Hazard Pattern Detection Engine")
    print("="*60)
    
    incident_file = "sample_incident_report.csv"
    
    try:
        # Main analysis
        df, patterns, df_no_hazards = analyze_incident_report(incident_file)
        
        # Pattern detection
        print("\nDetecting patterns...")
        temporal_patterns = detect_temporal_patterns(df)
        sequential_patterns = detect_sequential_patterns(df)
        anomalies = detect_anomalies(df, patterns)
        
        # Generate summary
        summary = generate_summary(patterns)
        
        # Generate insights
        insights = generate_insights(df, patterns, temporal_patterns, sequential_patterns, anomalies)
        
        # Display results
        print("\n" + "="*60)
        print("KEY INSIGHTS")
        print("="*60)
        for insight in insights:
            print(f"• {insight}")
        
        print("\n" + "="*60)
        print("TOP RISK PATTERNS")
        print("="*60)
        print(summary.head(10).to_string(index=False))
        
        print("\n" + "="*60)
        print("TEMPORAL PATTERNS - By Day of Week")
        print("="*60)
        print(temporal_patterns['by_day'].head())
        
        if sequential_patterns:
            print("\n" + "="*60)
            print("SEQUENTIAL PATTERNS - Hazard Combinations")
            print("="*60)
            for pair, count in sequential_patterns[:5]:
                print(f"{pair[0]} + {pair[1]}: {count} occurrences")
        
        if len(anomalies) > 0:
            print("\n" + "="*60)
            print("ANOMALIES DETECTED")
            print("="*60)
            print(anomalies[['Location', 'Hazard', 'Date', 'Reason']].to_string(index=False))
        
    except FileNotFoundError:
        print(f"\nError: Could not find {incident_file}")
        print("Please provide a sample CSV file with columns: Description, Severity, Likelihood, Location, Date")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
