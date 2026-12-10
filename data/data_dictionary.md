# Data dictionary

Data of the pilot study on soundscape restoration (N = 7, three soundscapes). Demographic data, session metadata and test sessions are not part of the published files.

Soundscapes: 1 = natural (S1), 2 = mixed (S2), 3 = urban (S3).

## Files

| File | Rows | Content |
|---|---|---|
| `results-survey811155.csv` | 4 | LimeSurvey export, June 2026: PRSS-SF and ROS ratings of P1-P4, one row per participant |
| `paq_ratings_20261124_155813.csv` | 21 | PAQ web tool export, November 2026: one row per participant and soundscape |
| `consolidated_data_v5.csv` | 21 | Web tool data with participant numbers; PRSS-SF and ROS scores on the -3 to +3 scale |
| `../results/tables/prss_ros_combined_v8.csv` | 21 | Output: the PRSS-SF and ROS scores used in the analysis |

## Participants

PRSS-SF and ROS scores of P1-P4 come from LimeSurvey (June), those of P5-P7 from the web tool (November). All PAQ ratings come from the web tool.

| Participant | LimeSurvey Response ID | `external_id_mapped` | `group` | PRSS-SF / ROS used from | PAQ |
|---|---|---|---|---|---|
| P1 | 1 | 01 | Pilot_paqOnly | June | November |
| P2 | 2 | 02 | Pilot | June | November |
| P3 | 4 | 03 | Pilot_paqOnly | June | November |
| P4 | 5 | 04 | Pilot_paqOnly | June | November |
| P5 | - | 05 | Pilot | November | November |
| P6 | - | 06 | Pilot | November | November |
| P7 | - | 03b | Pilot | November | November |

`Pilot_paqOnly` sessions collected PAQ ratings only. P2 was assigned to `Pilot` by mistake, so the web tool also holds PRSS-SF and ROS ratings for P2; the analysis uses the June ratings.

## Identifiers

| Column | Description |
|---|---|
| `participant_num` | Participant number, 1-7 |
| `participant_id` | Random ID assigned by the web tool |
| `external_id_mapped` | Study code, see the table above |
| `group` | Session type, see above |
| `source` | `june_limesurvey` or `november_webtool` |
| `soundscape_id` | 1, 2 or 3 |
| `filename`, `clip_id` | Audio file played |
| `order_index` | Position of the soundscape in the session |
| `is_repeat` | 0 for a first rating |

## PAQ ratings

`pleasant`, `vibrant`, `eventful`, `chaotic`, `annoying`, `monotonous`, `uneventful`, `calm`: ratings from 1 to 5 (ISO/TS 12913-2). `iso_pleasant`, `iso_eventful`: ISO 12913 coordinates, -1 to +1.

## PRSS-SF and ROS

`prss1`-`prss5` and `ros1`-`ros6` are the items. The web tool records them from 1 to 7, and the scores in `paq_ratings_20261124_155813.csv` use that scale. LimeSurvey, `consolidated_data_v5.csv` and `prss_ros_combined_v8.csv` use -3 (strongly disagree) to +3 (strongly agree), which is the web tool value minus 4.

| Item | Wording |
|---|---|
| `prss1` | The sounds in this recording have fascinating qualities. |
| `prss2` | The sounds in this recording give me a good break from my day-to-day routine. |
| `prss3` | The sounds in this recording seem to fit together quite well. |
| `prss4` | The sounds in this recording suggest there is much to explore and discover. |
| `prss5` | The sounds in this recording relate to activities I like to do. |
| `ros1` | I feel relaxed. |
| `ros2` | My attention is restored. |
| `ros3` | I feel less stressed. |
| `ros4` | I feel mentally refreshed. |
| `ros5` | My thoughts are clearer. |
| `ros6` | I feel a sense of peace. |

| Score | Items (mean) |
|---|---|
| `prss_fascination` | `prss1` |
| `prss_being_away` | `prss2` |
| `prss_compatibility` | `prss3`, `prss5` |
| `prss_extent` | `prss4` |
| `prss_total` | all five PRSS-SF items (Uebel et al., 2021) |
| `ros_relaxation_calmness` | `ros1`, `ros3`, `ros6` |
| `ros_attention_restoration` | `ros2` |
| `ros_clearing_thoughts` | `ros4`, `ros5` |
| `ros_total` | all six ROS items (Uebel et al., 2021) |

The `prss_total` and `ros_total` columns in `consolidated_data_v5.csv` and `paq_ratings_20261124_155813.csv` are not used as they are: `scripts/consolidate_data_v8_combined.py` recomputes both totals as item means.
