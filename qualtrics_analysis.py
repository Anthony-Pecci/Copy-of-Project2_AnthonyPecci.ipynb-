"""
Qualtrics Data Analysis Script
Provides functions to load, process, and analyze Qualtrics survey data
"""

import pandas as pd
import numpy as np
from datetime import datetime
import json

class QualtricsAnalyzer:
    """Analyzer for Qualtrics survey data"""
    
    def __init__(self, filepath):
        """Initialize analyzer with CSV file path"""
        self.filepath = filepath
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load CSV data into DataFrame"""
        self.df = pd.read_csv(self.filepath)
        self.df['StartDate'] = pd.to_datetime(self.df['StartDate'])
        self.df['EndDate'] = pd.to_datetime(self.df['EndDate'])
        self.df['RecordedDate'] = pd.to_datetime(self.df['RecordedDate'])
        print(f"✓ Loaded {len(self.df)} survey responses")
        return self.df
    
    def get_summary_stats(self):
        """Generate summary statistics for the dataset"""
        summary = {
            'total_responses': len(self.df),
            'completion_rate': (self.df['Finished'].sum() / len(self.df) * 100),
            'avg_duration_seconds': self.df['Duration (in seconds)'].mean(),
            'min_duration_seconds': self.df['Duration (in seconds)'].min(),
            'max_duration_seconds': self.df['Duration (in seconds)'].max(),
            'date_range': {
                'start': self.df['StartDate'].min().strftime('%Y-%m-%d'),
                'end': self.df['StartDate'].max().strftime('%Y-%m-%d')
            },
            'distribution_channels': dict(self.df['DistributionChannel'].value_counts()),
            'attention_check_scores': {
                'mean': self.df['Attention Check'].mean(),
                'min': self.df['Attention Check'].min(),
                'max': self.df['Attention Check'].max()
            }
        }
        return summary
    
    def analyze_preferences(self):
        """Analyze preference questions (Q4, Q5 - dollar amounts)"""
        q4_counts = self.df['Q4'].value_counts()
        q5_counts = self.df['Q5'].value_counts()
        
        preferences = {
            'Q4_economic_preference': dict(q4_counts),
            'Q5_economic_preference': dict(q5_counts),
            'Q4_q5_match': (self.df['Q4'] == self.df['Q5']).sum()
        }
        return preferences
    
    def analyze_rankings(self):
        """Analyze ranking questions (Q6 and Q7)"""
        ranking_data = {}
        
        # Analyze Q6 rankings
        for i in range(1, 5):
            col = f'Q6_{i}'
            if col in self.df.columns:
                rankings = []
                for val in self.df[col].dropna():
                    if isinstance(val, str) and val != '':
                        rankings.extend([int(x) for x in val.split(',')])
                if rankings:
                    ranking_data[f'Q6_{i}_avg_position'] = np.mean(rankings)
        
        # Analyze Q7 rankings
        for i in range(1, 5):
            col = f'Q7_{i}'
            if col in self.df.columns:
                rankings = []
                for val in self.df[col].dropna():
                    if isinstance(val, str) and val != '':
                        rankings.extend([int(x) for x in val.split(',')])
                if rankings:
                    ranking_data[f'Q7_{i}_avg_position'] = np.mean(rankings)
        
        return ranking_data
    
    def analyze_attention_check(self):
        """Analyze attention check responses"""
        attention_dist = dict(self.df['Attention Check'].value_counts().sort_index())
        
        # Flag potential low-quality responses (attention check < 2)
        low_quality = self.df[self.df['Attention Check'] < 2].shape[0]
        
        return {
            'distribution': attention_dist,
            'low_quality_responses': low_quality,
            'quality_percentage': ((len(self.df) - low_quality) / len(self.df) * 100)
        }
    
    def get_geographic_distribution(self):
        """Analyze geographic distribution of responses"""
        geo_data = self.df[['LocationLatitude', 'LocationLongitude', 'IPAddress']].copy()
        geo_data = geo_data.drop_duplicates(subset=['LocationLatitude', 'LocationLongitude'])
        
        return {
            'unique_locations': len(geo_data),
            'response_locations': geo_data.to_dict('records')
        }
    
    def print_detailed_report(self):
        """Print comprehensive analysis report"""
        print("\n" + "="*60)
        print("QUALTRICS SURVEY DATA ANALYSIS REPORT")
        print("="*60)
        
        # Summary Statistics
        print("\n📊 SUMMARY STATISTICS")
        print("-" * 60)
        summary = self.get_summary_stats()
        print(f"Total Responses: {summary['total_responses']}")
        print(f"Completion Rate: {summary['completion_rate']:.1f}%")
        print(f"Avg Duration: {summary['avg_duration_seconds']:.1f}s (Range: {summary['min_duration_seconds']}-{summary['max_duration_seconds']}s)")
        print(f"Survey Period: {summary['date_range']['start']} to {summary['date_range']['end']}")
        print(f"Distribution: {summary['distribution_channels']}")
        
        # Attention Check Quality
        print("\n✓ QUALITY ASSESSMENT (Attention Check)")
        print("-" * 60)
        attention = self.analyze_attention_check()
        print(f"Quality Score Distribution: {attention['distribution']}")
        print(f"Low Quality Responses (<2): {attention['low_quality_responses']}")
        print(f"Overall Quality: {attention['quality_percentage']:.1f}%")
        
        # Preferences
        print("\n💰 ECONOMIC PREFERENCES")
        print("-" * 60)
        prefs = self.analyze_preferences()
        print(f"Q4 Preferences: {prefs['Q4_economic_preference']}")
        print(f"Q5 Preferences: {prefs['Q5_economic_preference']}")
        print(f"Consistent Preferences (Q4==Q5): {prefs['Q4_q5_match']} responses")
        
        # Geographic Distribution
        print("\n📍 GEOGRAPHIC DISTRIBUTION")
        print("-" * 60)
        geo = self.get_geographic_distribution()
        print(f"Unique Locations: {geo['unique_locations']}")
        print(f"Sample Locations:")
        for i, loc in enumerate(geo['response_locations'][:3]):
            print(f"  • Lat: {loc['LocationLatitude']}, Lon: {loc['LocationLongitude']}")
        
        print("\n" + "="*60)
    
    def export_summary_json(self, output_file='survey_summary.json'):
        """Export analysis summary to JSON"""
        summary = {
            'timestamp': datetime.now().isoformat(),
            'summary_stats': self.get_summary_stats(),
            'preferences': self.analyze_preferences(),
            'attention_check': self.analyze_attention_check(),
            'geographic_distribution': self.get_geographic_distribution()
        }
        
        # Convert non-serializable objects
        summary['summary_stats']['date_range']['start'] = str(summary['summary_stats']['date_range']['start'])
        summary['summary_stats']['date_range']['end'] = str(summary['summary_stats']['date_range']['end'])
        
        with open(output_file, 'w') as f:
            json.dump(summary, f, indent=2)
        
        print(f"\n✓ Summary exported to {output_file}")
        return summary


# Main execution
if __name__ == "__main__":
    # Initialize analyzer
    analyzer = QualtricsAnalyzer('qualtrics_data.csv')
    
    # Generate detailed report
    analyzer.print_detailed_report()
    
    # Export summary
    analyzer.export_summary_json()
    
    # Display DataFrame info
    print("\n📋 DATASET INFO")
    print("-" * 60)
    print(analyzer.df.info())
