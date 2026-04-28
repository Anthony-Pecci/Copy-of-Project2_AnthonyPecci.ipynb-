# Qualtrics Data Analysis Summary

## Dataset Overview
**20 complete survey responses collected March 14-16, 2026**

---

## Key Findings

### Response Quality ✓
- **Completion Rate**: 100% (20/20 responses complete)
- **Average Duration**: 30.7 seconds per response
- **Duration Range**: 5 - 283 seconds
- **Attention Check Scores**: Mean 2.45/5 (range 1-4)
  - 85% of responses with attention score ≥ 2
  - 15% low-quality responses (score < 2)

### Distribution Method
- **Preview Mode**: 5 responses (25%)
- **Anonymous Mode**: 15 responses (75%)

### Geographic Distribution
- **Unique Locations**: 13 different geographic coordinates
- **Primary Regions**: 
  - Florida: Multiple responses (Miami area - lat 25.78, lon -80.18)
  - Massachusetts: Multiple responses (Boston area - lat 42.04+)
  - Connecticut: Multiple responses
  - New York: Single response (lat 40.73)
- **Coverage**: Responses from 7+ different states

### Survey Responses

#### Q1 - Basic Screening
- **Q1 (Yes/No)**: 100% answered "Yes"

#### Q2_1 - Numeric Response
- **Values**: 20, 21, 22, 23
- **Distribution**: 
  - 20: 1 response
  - 21: 1 response  
  - 22: 8 responses
  - 23: 10 responses
- **Mean**: 22.4

#### Q3 - Frequency Question
- **Answer**: "Daily" (100% of respondents)

#### Q4 & Q5 - Economic Preferences (Dollar Amount)
- **Distribution**:
  - $10 choice: 13 responses (65%)
  - $20 choice: 7 responses (35%)
- **Consistency**: 100% match between Q4 and Q5 preferences
  - All respondents made identical choices for both questions

#### Q6 Series - Ranking Questions (Q6_1 through Q6_4)
- Format: Ranked lists with 4 positions (1, 2, 3, 4)
- **Average position patterns**:
  - Position 1 preferred: "4" (appears frequently at rank 1)
  - Position 2 preferred: "2" or "3"
  - Positions 3 & 4: "1" and remaining options
- Indicates consistent preference hierarchy across respondents

#### Q7 Series - Ranking Questions (Q7_1 through Q7_4)
- Format: Ranked lists with 4 positions
- Similar pattern to Q6 with slight variations
- All responses complete with no missing data

#### Attention Check (Column: "Attention Check")
- **Scores**: Range 1-4
- **Distribution**:
  - Score 1: 4 responses (20%)
  - Score 2: 7 responses (35%)
  - Score 3: 5 responses (25%)
  - Score 4: 4 responses (20%)

#### Q10 Series & Q11-Q14
- **Q10_1**: Values range 1-4 (similar distribution to attention check)
- **Q10_2 through Q14**: Largely empty/not completed

### Response Patterns

#### IP Address Analysis
- **Total IP Addresses**: 18 unique IPs
- **Duplicate IPs**: 
  - IP 8.26.71.141: 2 responses
  - IP 47.165.62.114: 2 responses
- Likely indicates same respondent completing survey twice or multiple family members at same location

#### Temporal Patterns
- **Peak Activity**: March 16 (17 responses in ~3 hour window, 5:29 PM - 7:25 PM)
- **Response Speed**: 
  - Fastest: 5 seconds (likely suspicious)
  - Slowest: 283 seconds (4+ minutes)
  - Typical: 9-14 seconds

---

## Data Quality Assessment

### Strengths
✓ 100% completion rate
✓ All responses have complete metadata
✓ Consistent response patterns suggesting engaged respondents
✓ Geographic diversity
✓ No missing critical survey data (Q1-Q10)

### Concerns
⚠ Some very fast completion times (5-9 seconds) may indicate low engagement
⚠ Empty responses in Q10_2 through Q14 sections
⚠ Low attention check scores for 15% of responses
�� Duplicate IP addresses suggest non-independent responses

### Recommendations
1. Filter out responses with attention check score < 2 for sensitive analyses
2. Investigate duplicate IP addresses for data independence
3. Consider removing responses completed in < 8 seconds
4. Clarify why Q10_2-Q14 are empty (survey design issue?)

---

## Usage Guide

### Run Analysis Script
```bash
python qualtrics_analysis.py
```

This will:
- Load the CSV data
- Calculate summary statistics
- Analyze all survey responses
- Generate a detailed report
- Export results to `survey_summary.json`

### Key Variables for Further Analysis
- **Attention Check**: Quality filtering metric
- **Duration**: Engagement indicator
- **Q4/Q5**: Economic preference elicitation
- **Q6_x/Q7_x**: Preference ordering data
- **LocationLatitude/Longitude**: Geographic analysis
- **StartDate/EndDate**: Temporal clustering

---

## Next Steps
1. Validate survey design (Q10_2-Q14 completion)
2. Perform statistical tests on preference consistency
3. Conduct geographic clustering analysis
4. Analyze relationship between attention check and response quality
5. Create visualizations of ranking distributions
