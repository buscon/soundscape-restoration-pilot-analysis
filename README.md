# Soundscape restoration pilot: questionnaire analysis

Analysis code and results for the questionnaire part of the pilot study "Qualitative Insights into the Restorative Perception of Natural and Urban Soundscapes" (N = 7). Seven participants listened to three first-order ambisonic recordings (S1 natural, S2 mixed, S3 urban) and rated each with the PRSS short form (5 items), the ROS (6 items) and the PAQ attributes of ISO/TS 12913-2. Totals are item means; subscales follow the paper. The interview transcripts and demographic data are not part of this repository for reasons of participant privacy.

## Structure

```
data/              input data and data dictionary
scripts/           analysis scripts
results/tables/    scores and summary statistics
results/figures/   plots
```

## Data

| File | Content |
|---|---|
| `data/results-survey811155.csv` | LimeSurvey export, P1-P4 (June 2026) |
| `data/paq_ratings_20261124_155813.csv` | PAQ web tool export, P5-P7 and PAQ ratings (November 2026); study sessions only |
| `data/consolidated_data_v5.csv` | Participant mapping and scores for the web-tool data |
| `data/data_dictionary.md` | Columns and participant mapping |

The web tool that collected the November data is at https://github.com/CHBamberg/PAQ/.

## Scripts (run in this order)

```bash
pip install -r requirements.txt
python scripts/consolidate_data_v8_combined.py    # -> results/tables/
python scripts/plot_violins_v8_combined.py        # -> results/figures/ (violin plots)
python scripts/plot_paq_iso_circumplex_v9.py      # -> results/figures/ (ISO circumplex)
python scripts/plot_prss_ros_points.py            # -> results/figures/ (Figure 1 of the paper, reads Table S1)
```

## Results included

| File | Content |
|---|---|
| `results/tables/prss_ros_combined_v8.csv` | Subscale and total scores per participant and soundscape |
| `results/tables/summary_statistics_v8.csv`, `.tex` | Means and SDs, as in the paper's tables |
| `results/tables/Table_S1_questionnaire_results.csv` | Table S1 of the paper: PRSS-SF, ROS and PAQ ratings per participant and soundscape (no demographics) |
| `results/figures/prss_ros_points.png` | Figure 1 of the paper: totals with individual participants (600 dpi) |
| `results/figures/prss_violin_v8.png`, `ros_violin_v8.png`, `paq_violin_v8.png` | Violin plots |
| `results/figures/paq_iso_circumplex_v9.png` | ISO circumplex plot |

## Licence

See `LICENSE`.
