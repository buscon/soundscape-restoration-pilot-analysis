# Soundscape Survey Analysis

Processes a Limesurvey CSV export of PRSS-SF and ROS ratings, computes per-participant subscale scores, generates violin plots, and prints a Mean(SD) summary table.

## Requirements

```bash
pip install -r requirements.txt
```

## Usage

Place `results-survey811155.csv` in the script's directory, then:

```bash
python survey_analsysis_with_plot.py
```

## What it does

- Converts Limesurvey's text responses (`-3 strongly disagree` … `3 strongly agree`) to numeric scores.
- Maps the 5 PRSS-SF items and 6 ROS items to their subscales (ROS follows Korpela et al., 2008: Attention Restoration = 1 item, Clearing One's Thoughts = 2 items, Relaxation and Calmness = 3 items).
- Averages multi-item subscales per participant per audiofile *before* aggregating across participants, so item-level variance doesn't inflate the reported SD.
- Outputs `prss_subscale_violin.png`, `ros_subscale_violin.png`, `subscale_summary.csv`, plus a console table and LaTeX-ready table rows (Mean, SD with `ddof=1`, N).