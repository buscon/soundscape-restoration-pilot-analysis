# Soundscape restoration pilot: questionnaire analysis

Analysis code and results for the questionnaire part of the pilot study "Qualitative Insights into the Restorative Perception of Natural and Urban Soundscapes" (N = 7). Seven participants listened to three first-order ambisonic recordings (S1 natural, S2 mixed, S3 urban) and rated each with the PRSS short form (5 items), the ROS (6 items) and the PAQ attributes of ISO/TS 12913-2. Totals are item means; subscales follow the paper. The interview transcripts and demographic data are not part of this repository for reasons of participant privacy.

## Data

| File | Content |
|---|---|
| `results-survey811155.csv` | LimeSurvey export, P1-P4 (June 2026) |
| `paq_ratings_20261124_155813.csv` | PAQ web tool export, P5-P7 and PAQ ratings (November 2026); study sessions only |
| `consolidated_data_v5.csv` | Participant mapping and scores for the web-tool data |
| `data_dictionary.md` | Columns and participant mapping |

The web tool that collected the November data is at https://github.com/CHBamberg/PAQ/.

## Scripts (run in this order, from the repository folder)

```bash
pip install -r requirements.txt
python consolidate_data_v8_combined.py    # -> prss_ros_combined_v8.csv, summary_statistics_v8.csv/.tex
python plot_violins_v8_combined.py        # -> prss_violin_v8.png, ros_violin_v8.png, paq_violin_v8.png
python plot_paq_iso_circumplex_v9.py      # -> paq_iso_circumplex_v9.png
```

## Results included

`prss_ros_combined_v8.csv` (subscale and total scores per participant and soundscape), `summary_statistics_v8.csv` and `.tex` (means and SDs, as in the paper's tables), the violin plots and the ISO circumplex plot.

## Licence

See `LICENSE`.
