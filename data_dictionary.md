# Data Dictionary: Consolidated Soundscape Restoration Study Data

## Overview

This file describes the data structure for the CHR27 pilot study on soundscape restoration, combining:
- **PRSS-SF** (Perceived Restorativeness Soundscape Scale - Short Form) ratings from LimeSurvey
- **ROS** (Restorative Outcomes Scale) ratings from LimeSurvey
- **PAQ** (Perceptual Analysis of Soundscape Quality) ratings from SoundAQ Net
- **Demographics** and session metadata from SoundAQ Net

**Current dataset:** `prss_ros_combined_v8.csv` (21 records = 7 participants × 3 soundscapes)

**Data sources:**
- June 2026: LimeSurvey (P1-P4, Response IDs 1,2,4,5)
- November 2026: PAQ web tool (P1-P7, with P5-P7 as new participants)

---

## Column Descriptions

### Participant Identifiers

| Column | Type | Description |
|--------|------|-------------|
| `participant_num` | Integer (1-7) | Sequential participant number |
| `source` | String | Data source: "june_limesurvey" or "november_webtool" |
| `soundscape_id` | Integer (1-3) | Soundscape identifier (1=Natural, 2=Mixed, 3=Urban) |

### LimeSurvey Response ID Mapping (June 2026)

| Response ID | Participant | Notes |
|-------------|-------------|-------|
| 1 | P1 | First response (2026-06-02) |
| 2 | P2 | Second response (2026-06-03) |
| 4 | P3 | Fourth response (2026-06-25); no Response 3 |
| 5 | P4 | Fifth response (2026-06-26) |

**Note:** LimeSurvey does not store external_id. Response IDs reflect submission order.

### PAQ Web Tool Participant Mapping (November 2026)

| external_id | Participant | Group | Started |
|-------------|-------------|-------|---------|
| 01 | P1 | Pilot_paqOnly | 2026-11-10/16 |
| 02 | P2 | Pilot | 2026-11-11 |
| 03 | P3 | Pilot_paqOnly | 2026-11-13 |
| 04 | P4 | Pilot_paqOnly | 2026-11-13 |
| 05 | P5 | Pilot | 2026-11-10 |
| 06 | P6 | Pilot | 2026-11-16 |
| 03 (second) | P7 | Pilot | 2026-11-18 |

---

### PAQ Ratings (8 perceptual dimensions)

All PAQ ratings are on a 5-point scale (1-5).

| Column | Type | Description |
|--------|------|-------------|
| `pleasant` | Float | Pleasantness rating |
| `vibrant` | Float | Vibrancy rating |
| `eventful` | Float | Eventfulness rating |
| `chaotic` | Float | Chaoticness rating |
| `annoying` | Float | Annoyance rating |
| `monotonous` | Float | Monotony rating |
| `uneventful` | Float | Uneventfulness rating |
| `calm` | Float | Calmness rating |
| `iso_pleasant` | Float | ISO-standardized pleasantness coordinate |
| `iso_eventful` | Float | ISO-standardized eventfulness coordinate |

---

### PRSS-SF Subscales

PRSS-SF items use a 7-point Likert scale converted to numeric values (-3 to +3):
- -3 = Strongly Disagree
- -2 = Disagree  
- -1 = Somewhat Disagree
- 0 = Neutral
- +1 = Somewhat Agree
- +2 = Agree
- +3 = Strongly Agree

| Column | Type | Description | Items |
|--------|------|-------------|-------|
| `prss_fascination` | Float (-3 to +3) | Fascination subscale | 1 item: "The sounds in this recording have fascinating qualities" |
| `prss_being_away` | Float (-3 to +3) | Being Away subscale | 1 item: "The sounds in this recording give me a good break from my day-to-day routine" |
| `prss_compatibility` | Float (-3 to +3) | Compatibility subscale | 2 items (averaged): "fit together quite well" + "relate to activities I like to do" |
| `prss_extent` | Float (-3 to +3) | Extent subscale | 1 item: "The sounds in this recording suggest there is much to explore and discover" |
| `prss_total` | Float (-3 to +3) | PRSS total score | Mean of the 5 items (as in Uebel et al., 2021) |

---

### ROS Subscales

ROS items use the same 7-point Likert scale (-3 to +3).

| Column | Type | Description | Items |
|--------|------|-------------|-------|
| `ros_relaxation_calmness` | Float (-3 to +3) | Relaxation/Calmness subscale | 3 items (averaged): "I feel relaxed", "I feel less stressed", + 1 more |
| `ros_attention_restoration` | Float (-3 to +3) | Attention Restoration subscale | 1 item: "My attention is restored" |
| `ros_clearing_thoughts` | Float (-3 to +3) | Clearing Thoughts subscale | 2 items (averaged) |
| `ros_total` | Float (-3 to +3) | ROS total score | Mean of the 6 items (as in Uebel et al., 2021) |

---

### Demographics

| Column | Type | Description |
|--------|------|-------------|
| `age_group` | String | Age range (e.g., "18-24", "25-34", "35-44", "45-54") |
| `gender` | String | Self-reported gender |
| `listening_device` | String | Device used for listening ("headphones" or "speakers") |
| `listening_environment` | String | Environment during listening ("quiet" or "some_noise") |
| `residence` | String | Type of residence ("city", "town", or "rural") |
| `sound_expertise` | String | Level of sound/audio expertise ("none", "hobby", or "professional") |
| `headphones_model` | String | Specific headphone model used (if applicable) |
| `group` | String | Experimental group assignment ("Pilot", "Pilot_paqOnly", etc.) |

---

### Session Data

| Column | Type | Description |
|--------|------|-------------|
| `listen_s` | Float | Listening duration in seconds |
| `interview_s` | Float | Interview duration in seconds |
| `rt_ms` | Float | Response time in milliseconds |

---

## Participant Mapping

| CHR27 Participant | external_id | Group | Has PRSS/ROS | Has PAQ |
|-------------------|-------------|-------|--------------|---------|
| 1 | 01 | Pilot_paqOnly | ✓ | ✓ |
| 2 | 02 | Pilot | ✓ | ✓ |
| 3 | 03 | Pilot_paqOnly | ✓ | ✓ |
| 4 | 04 | Pilot_paqOnly | ✓ | ✓ |
| 5 (new) | 05 | Pilot | ✗ | ✓ |

**Note:** Participant 5 is a new participant who only completed PAQ ratings (no LimeSurvey PRSS/ROS data).

---

## Data Quality Notes

### Missing Data
- **Participant 5**: No PRSS/ROS data (only completed PAQ)
- **listen_s/interview_s**: Some values are 0.0 or empty for participants in Pilot_paqOnly group (different data collection protocol)
- **rt_ms**: Some very high values (e.g., 473896 ms for Participant 4) may indicate technical issues or outliers

### Data Transformations
1. **Text-to-numeric conversion**: LimeSurvey text responses (e.g., "-2 disagree") converted to numeric values (-3 to +3)
2. **Subscale averaging**: Multi-item subscales (PRSS Compatibility, ROS Relaxation, ROS Clearing) computed as mean of constituent items
3. **Soundscape ID normalization**: Clip IDs from PAQ files mapped to consistent 01/02/03 format

### Known Issues
- Participant 2 was mistakenly assigned to 'Pilot' group instead of 'Pilot_paqOnly'
- Some session timing data may be incomplete for Pilot_paqOnly group participants

---

## File Information

- **Generated:** 2026-11-16
- **Source files:**
  - `results-survey811155.csv` (LimeSurvey PRSS/ROS data)
  - `paq_ratings_20261116_140223.csv` (SoundAQ Net PAQ ratings)
  - `paq_participants_20261116_140241.csv` (SoundAQ Net participant metadata)
- **Script:** `consolidate_data.py`
