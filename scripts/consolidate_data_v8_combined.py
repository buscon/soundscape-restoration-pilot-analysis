"""Consolidate June (LimeSurvey) + November (PAQ web tool) data.

Participants:
- June 2026: P1, P2, P3, P4 (4 participants from LimeSurvey, Response IDs 1,2,4,5)
- November 2026: P1-P7 (7 participants from PAQ web tool)
- Combined: P1-P4 from June (first session) + P5-P7 from November = 7 participants

FIXES in this version:
1. Fascination = prss1 (not (prss1+prss5)/2)
2. Compatibility = (prss3 + prss5) / 2 (not just prss3)
3. Relaxation = (ros1 + ros3 + ros6) / 3 (Appendix A)
4. Clearing = (ros4 + ros5) / 2 (Appendix A)
5. PRSS Total = mean of the 5 items and ROS Total = mean of the 6 items, as in
   Uebel et al. (2021); the subscale scores are unchanged
6. Plot titles show actual N per measure (n=7)
7. Response ID mapping: 1=P1, 2=P2, 4=P3, 5=P4 (no external_id in LimeSurvey)

VERIFIED: Independent recomputation by Opus (2026-11-25) confirmed all values match raw files.
"""
import re
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
TABLES = ROOT / 'results' / 'tables'

print("="*80)
print("CONSOLIDATING JUNE + NOVEMBER DATA")
print("="*80)

# =============================================================================
# PART 1: Parse June LimeSurvey Data
# =============================================================================
print("\n=== Part 1: Parsing June LimeSurvey Data ===")

df_june = pd.read_csv(DATA / 'results-survey811155.csv')
print(f"Loaded LimeSurvey: {len(df_june)} rows (participants)")
print(f"Columns: {len(df_june.columns)} (should be 43: 7 header + 3×12)")

# Map Response ID to participant numbers
# CORRECTED: Response IDs 1,2,4,5 correspond to P1,P2,P3,P4 (no Response 3)
# There is NO external_id in LimeSurvey — this is the participant order
# June LimeSurvey covered P1, P2, P3, P4 (Response IDs 1, 2, 4, 5)
june_participant_map = {1: 1, 2: 2, 4: 3, 5: 4}  # Response 4=P3, Response 5=P4

def parse_likert(text):
    """Convert text like '2 agree', '-1 somewhat disagree', '3 strongly agree' to numeric."""
    if pd.isna(text):
        return np.nan
    text = str(text).strip()
    match = re.match(r'^(-?\d+)\s*(.*)$', text)
    if match:
        return int(match.group(1))
    return np.nan

# Parse each participant's 3 soundscapes
# Structure: cols 7-18 = soundscape 1, cols 19-30 = soundscape 2, cols 31-42 = soundscape 3
# Each block: col 0 = soundscape ID, cols 1-5 = PRSS items, cols 6-11 = ROS items

june_records = []

for idx, row in df_june.iterrows():
    response_id = row['Response ID']
    participant_num = june_participant_map.get(response_id)
    if participant_num is None:
        print(f"  Skipping Response ID {response_id} (not in mapping)")
        continue
    
    print(f"  Processing P{participant_num} (Response {response_id})...")
    
    # 3 blocks starting at columns 7, 19, 31
    block_starts = [7, 19, 31]
    
    for block_idx, start_col in enumerate(block_starts):
        # Get soundscape ID
        soundscape_val = row.iloc[start_col]
        soundscape_match = re.search(r'Audiofile 0(\d)', str(soundscape_val))
        if soundscape_match:
            soundscape_id = int(soundscape_match.group(1))
        else:
            print(f"    Block {block_idx}: Could not parse soundscape ID from '{soundscape_val}'")
            continue
        
        # Get PRSS items (cols 1-5 of block, indices start_col+1 to start_col+5)
        prss_values = []
        for i in range(1, 6):
            col_idx = start_col + i
            if col_idx < len(row):
                val = parse_likert(row.iloc[col_idx])
                prss_values.append(val)
        
        # Get ROS items (cols 6-11 of block, indices start_col+6 to start_col+11)
        ros_values = []
        for i in range(6, 12):
            col_idx = start_col + i
            if col_idx < len(row):
                val = parse_likert(row.iloc[col_idx])
                ros_values.append(val)
        
        # Compute PRSS subscales
        # Fascination = prss1, Being Away = prss2, Compatibility = (prss3+prss5)/2, Extent = prss4
        prss_fasc = prss_values[0] if len(prss_values) > 0 else np.nan
        prss_ba = prss_values[1] if len(prss_values) > 1 else np.nan
        prss_compat = None
        if len(prss_values) >= 5:
            p3, p5 = prss_values[2], prss_values[4]
            if pd.notna(p3) and pd.notna(p5):
                prss_compat = (p3 + p5) / 2
            elif pd.notna(p3):
                prss_compat = p3
            elif pd.notna(p5):
                prss_compat = p5
        prss_extent = prss_values[3] if len(prss_values) > 3 else np.nan
        
        # PRSS Total = mean of the 5 items (as in Uebel et al., 2021)
        prss_valid = [v for v in prss_values if pd.notna(v)]
        prss_total = np.mean(prss_valid) if prss_valid else np.nan
        
        # Compute ROS subscales (Appendix A)
        # Relaxation = (ros1+ros3+ros6)/3, Attention = ros2, Clearing = (ros4+ros5)/2
        ros_relax = None
        if len(ros_values) >= 6:
            r1, r3, r6 = ros_values[0], ros_values[2], ros_values[5]
            valid = [v for v in [r1, r3, r6] if pd.notna(v)]
            ros_relax = np.mean(valid) if valid else np.nan
        
        ros_attn = ros_values[1] if len(ros_values) > 1 else np.nan
        
        ros_clear = None
        if len(ros_values) >= 5:
            r4, r5 = ros_values[3], ros_values[4]
            valid = [v for v in [r4, r5] if pd.notna(v)]
            ros_clear = np.mean(valid) if valid else np.nan
        
        # ROS Total = mean of the 6 items (as in Uebel et al., 2021)
        ros_valid = [v for v in ros_values if pd.notna(v)]
        ros_total = np.mean(ros_valid) if ros_valid else np.nan
        
        # NOTE: LimeSurvey already stores values on -3 to +3 scale ("2 agree", "-3strongly disagree")
        # Do NOT subtract 4 — values are already scaled!
        # record = {
        #     'source': 'june_limesurvey',
        #     'participant_num': participant_num,
        #     'soundscape_id': soundscape_id,
        #     'prss_fascination': prss_fasc,  # Already -3 to +3
        #     ...
        # }
        
        record = {
            'source': 'june_limesurvey',
            'participant_num': participant_num,
            'soundscape_id': soundscape_id,
            'prss_fascination': prss_fasc,  # Already -3 to +3
            'prss_being_away': prss_ba,
            'prss_compatibility': prss_compat,
            'prss_extent': prss_extent,
            'prss_total': prss_total,
            'ros_relaxation_calmness': ros_relax,
            'ros_attention_restoration': ros_attn,
            'ros_clearing_thoughts': ros_clear,
            'ros_total': ros_total,
        }
        june_records.append(record)
        print(f"    S{soundscape_id}: PRSS={prss_total:.2f} (fasc={prss_fasc}, compat={prss_compat}), ROS={ros_total:.2f}")

df_june_long = pd.DataFrame(june_records)
print(f"\nJune data: {len(df_june_long)} rows (should be 12 = 4 participants × 3 soundscapes)")
print(f"Participants: {sorted(df_june_long['participant_num'].unique())}")
print(f"Soundscapes per participant:")
print(df_june_long.groupby('participant_num').size())

# =============================================================================
# PART 2: Load November PAQ Web Tool Data
# =============================================================================
print("\n=== Part 2: Loading November PAQ Web Tool Data ===")

V5_PATH = DATA / 'consolidated_data_v5.csv'
df_nov = pd.read_csv(V5_PATH)
print(f"Loaded November data: {len(df_nov)} rows ({V5_PATH.name})")

# The totals in the v5 file are means of the subscales. Recompute them as the
# mean of the 5 PRSS-SF items and the 6 ROS items from the raw web-tool export.
# The web tool records 1-7; subtracting 4 gives the -3 to +3 scale of LimeSurvey.
df_paq_raw = pd.read_csv(DATA / 'paq_ratings_20261124_155813.csv', encoding='utf-8-sig')
df_paq_raw = df_paq_raw[df_paq_raw['is_repeat'] == 0].copy()
df_paq_raw['soundscape_id'] = df_paq_raw['filename'].str[:2].astype(int)
df_paq_raw['prss_total_items'] = (df_paq_raw[[f'prss{i}' for i in range(1, 6)]] - 4).mean(axis=1)
df_paq_raw['ros_total_items'] = (df_paq_raw[[f'ros{i}' for i in range(1, 7)]] - 4).mean(axis=1)
df_nov = df_nov.merge(df_paq_raw[['participant_id', 'soundscape_id', 'prss_total_items', 'ros_total_items']],
                      on=['participant_id', 'soundscape_id'], how='left', validate='one_to_one')
has_scores = df_nov['prss_total'].notna()
assert df_nov.loc[has_scores, ['prss_total_items', 'ros_total_items']].notna().all().all(), "Missing item totals"
df_nov.loc[has_scores, 'prss_total'] = df_nov.loc[has_scores, 'prss_total_items']
df_nov.loc[has_scores, 'ros_total'] = df_nov.loc[has_scores, 'ros_total_items']

# Select only PRSS/ROS columns and participant info
nov_records = []
for idx, row in df_nov.iterrows():
    participant_num = row['participant_num']
    if pd.isna(row['prss_total']):
        continue
    
    record = {
        'source': 'november_webtool',
        'participant_num': int(participant_num),
        'soundscape_id': int(row['soundscape_id']),
        'prss_fascination': row['prss_fascination'],
        'prss_being_away': row['prss_being_away'],
        'prss_compatibility': row['prss_compatibility'],
        'prss_extent': row['prss_extent'],
        'prss_total': row['prss_total'],
        'ros_relaxation_calmness': row['ros_relaxation_calmness'],
        'ros_attention_restoration': row['ros_attention_restoration'],
        'ros_clearing_thoughts': row['ros_clearing_thoughts'],
        'ros_total': row['ros_total'],
    }
    nov_records.append(record)

df_nov_prss = pd.DataFrame(nov_records)
print(f"November data with PRSS/ROS: {len(df_nov_prss)} rows")
print(f"Participants: {sorted(df_nov_prss['participant_num'].unique())}")

# =============================================================================
# PART 3: Combine June + November
# =============================================================================
print("\n=== Part 3: Combining June + November Data ===")

june_participants = set(df_june_long['participant_num'].unique())
nov_participants = set(df_nov_prss['participant_num'].unique())
overlap = june_participants & nov_participants
print(f"June participants: {sorted(june_participants)}")
print(f"November participants: {sorted(nov_participants)}")
print(f"Overlap (both sources): {sorted(overlap)}")

# P2 Comparison
print("\n=== P2 Comparison (June vs November) ===")
p2_june = df_june_long[df_june_long['participant_num'] == 2]
p2_nov = df_nov_prss[df_nov_prss['participant_num'] == 2]
print(f"June P2: {len(p2_june)} rows, November P2: {len(p2_nov)} rows")

if len(p2_june) == 3 and len(p2_nov) == 3:
    for col in ['prss_total', 'prss_fascination', 'prss_compatibility', 'ros_total']:
        for sid in [1, 2, 3]:
            june_val = p2_june[p2_june['soundscape_id'] == sid][col].values
            nov_val = p2_nov[p2_nov['soundscape_id'] == sid][col].values
            if len(june_val) > 0 and len(nov_val) > 0:
                diff = abs(june_val[0] - nov_val[0])
                print(f"  S{sid} {col}: June={june_val[0]:.2f}, Nov={nov_val[0]:.2f}, diff={diff:.2f}")

# Decision: Use June for P1, P2, P3, P4; Use November for P5, P6, P7
# This gives us 7 participants total
combined_records = []

# Add June data for P1, P2, P3, P4 (Response IDs 1,2,4,5)
for participant in [1, 2, 3, 4]:
    p_data = df_june_long[df_june_long['participant_num'] == participant]
    for idx, row in p_data.iterrows():
        combined_records.append(row.to_dict())
    print(f"  Added P{participant} from June ({len(p_data)} rows)")

# Add November data for P5, P6, P7 (new participants, started November)
for participant in [5, 6, 7]:
    p_data = df_nov_prss[df_nov_prss['participant_num'] == participant]
    for idx, row in p_data.iterrows():
        combined_records.append(row.to_dict())
    print(f"  Added P{participant} from November ({len(p_data)} rows)")

df_combined = pd.DataFrame(combined_records)
print(f"\n=== Combined Dataset ===")
print(f"Total rows: {len(df_combined)} (should be 21 = 7 participants × 3 soundscapes)")
print(f"Participants: {sorted(df_combined['participant_num'].unique())}")
print(f"Rows per participant:")
print(df_combined.groupby('participant_num').size())

# Save combined PRSS/ROS data
df_combined.to_csv(TABLES / 'prss_ros_combined_v8.csv', index=False)
print(f"\nSaved: prss_ros_combined_v8.csv")

# =============================================================================
# PART 4: Compute Summary Statistics
# =============================================================================
print("\n=== Part 4: Computing Summary Statistics v8 ===")

measures = {
    'PRSS': ['prss_fascination', 'prss_being_away', 'prss_compatibility', 'prss_extent', 'prss_total'],
    'ROS': ['ros_relaxation_calmness', 'ros_attention_restoration', 'ros_clearing_thoughts', 'ros_total']
}
labels = {
    'prss_fascination': 'Fascination',
    'prss_being_away': 'Being Away',
    'prss_compatibility': 'Compatibility',
    'prss_extent': 'Extent',
    'prss_total': 'PRSS Total',
    'ros_relaxation_calmness': 'Relaxation & Calmness',
    'ros_attention_restoration': 'Attention Restoration',
    'ros_clearing_thoughts': "Clearing One's Thoughts",
    'ros_total': 'ROS Total'
}

rows = []
for cat, cols in measures.items():
    for col in cols:
        row = {'category': cat, 'measure': labels[col]}
        for sid in [1, 2, 3]:
            vals = df_combined[df_combined['soundscape_id'] == sid][col].dropna()
            row[f'S{sid}_mean'] = round(vals.mean(), 3)
            row[f'S{sid}_sd'] = round(vals.std(ddof=1), 3) if len(vals) > 1 else 0
            row[f'S{sid}_n'] = len(vals)
        rows.append(row)

summary_v8 = pd.DataFrame(rows)
summary_v8.to_csv(TABLES / 'summary_statistics_v8.csv', index=False)

# LaTeX output
tex_lines = []
tex_lines.append('% Summary statistics v8: Mean (SD) by soundscape')
tex_lines.append('% COMBINED: June (P1,P2,P3,P4) + November (P5,P6,P7) = 7 participants')
tex_lines.append('% FIXES: Fascination=prss1, Compatibility=(prss3+prss5)/2, Relaxation=(ros1+ros3+ros6)/3, Clearing=(ros4+ros5)/2')
tex_lines.append('% PRSS Total = mean of the 5 items, ROS Total = mean of the 6 items (Uebel et al., 2021)')
tex_lines.append(r'\begin{tabular}{lccc}')
tex_lines.append(r'\toprule')
tex_lines.append(r'\textbf{Measure} & \textbf{S1 (Natural)} & \textbf{S2 (Mixed)} & \textbf{S3 (Urban)} \\')
tex_lines.append(r'\midrule')
for cat, cols in measures.items():
    for col in cols:
        vals_s = []
        for sid in [1, 2, 3]:
            v = df_combined[df_combined['soundscape_id'] == sid][col].dropna()
            n = len(v)
            vals_s.append(f"{v.mean():.2f} ({v.std(ddof=1):.2f}, n={n})" if len(v) > 1 else f"{v.mean():.2f} (n={n})")
        tex_lines.append(f"\\textit{{{labels[col]}}} & {vals_s[0]} & {vals_s[1]} & {vals_s[2]} \\\\")
    if cat != 'ROS':
        tex_lines.append(r'\addlinespace')
tex_lines.append(r'\bottomrule')
tex_lines.append(r'\end{tabular}')

with open(TABLES / 'summary_statistics_v8.tex', 'w') as f:
    f.write('\n'.join(tex_lines))

print("\n=== SUMMARY STATISTICS v8 (COMBINED JUNE + NOVEMBER, N=7) ===")
print(summary_v8.to_string())
print("\n=== LATEX TABLE ===")
print('\n'.join(tex_lines))
print("\nSaved: summary_statistics_v8.csv, summary_statistics_v8.tex")

print("\n" + "="*80)
print("CONSOLIDATION COMPLETE")
print("="*80)
