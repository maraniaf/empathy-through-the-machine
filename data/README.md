# Codebook: main_study.csv

One row per participant per conversation (9 participants × 2 conversations = 18 rows). Participant IDs are pseudonymous, and no real health information was collected: participants role-played fictional characters. Free-text answers to the closing questions are not included in this file.

| Column | Description |
| --- | --- |
| `participant_id` | Pseudonymous ID (P001–P009) |
| `sequence` | Counterbalanced order of character and handoff type (1–4) |
| `disclosure` | Between-subjects condition: `explicit` (assistant states it is automated and what it can and can't do) or `minimal` |
| `ati_score` | Affinity for Technology Interaction score: mean of the 9 items, with items 3, 6 and 8 reverse-scored (1–6) |
| `ati_source` | How the ATI score was entered |
| `ati_1` … `ati_9` | Raw ATI item responses (1–6, before reverse-scoring) |
| `session_order` | Whether this was the participant's first or second conversation |
| `scenario` | `psych` (Alex, leaving a psychiatric unit) or `sud` (Riley, leaving a residential substance use program) |
| `handoff_type` | Within-subjects condition: `button` or `auto` |
| `handoff_count` | Number of handoffs to the coordinator in this conversation |
| `handoff_reasons` | Reason for each handoff (`button`, `auto_silence`, `auto_confusion`), separated by `|` |
| `time_to_first_handoff_s` | Seconds from the start of the conversation to the first handoff |
| `opportunities` | Planted moments of uncertainty in the script (2 per character) |
| `opportunities_taken` | Planted moments the prototype logged as acted on |
| `confusion_flags` | Answers that matched the confusion pattern |
| `silence_flags` | Times 30 seconds passed without an answer |
| `auto_handoffs` | Handoffs started automatically |
| `false_auto_triggers` | Automatic handoffs the participant said they had not wanted |
| `fields_completed`, `fields_total` | Discharge fields completed out of the total |
| `session_minutes` | Conversation length in minutes |
| `trust_mean`, `empathy_mean`, `control_mean` | Post-conversation ratings on 7-point scales |
| `mc_disclosure` | Disclosure manipulation check (`yes`, `no`, `not_sure`), recorded once per participant |
| `mc_handoff` | How the participant reported reaching a person (`button`, `auto`, `none`) |
| `tlx_raw_mean` | Coordinator's raw NASA-TLX mean for the handoff. Values of 0 are likely missing data |
| `staff_view_enough` | Coordinator's rating of whether the staff view showed enough to act (`yes`, `partly`, `no`), one per handoff, separated by `|` |
