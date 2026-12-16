---
type: "experiment"
title: "Translation Trial"
domain: "Rage prompting for creative direction and bug reproduction"
status: "active"
created: "2026-12-16"
updated: "2026-12-16"
tags:
  - "domain/rage-prompting-for-creative-direction-and-bug-reproduction"
  - "type/experiment"
  - "confidence/practitioner"
confidence: "practitioner"
related:
  - "[[Index]]"
  - "[[CONVENTIONS]]"
  - "[[Dashboard]]"
  - "[[Tag Taxonomy]]"
  - "[[Claim Verification Flow]]"
  - "[[wiki/experiments/_index|Experiments Hub]]"
source_urls: []
---

# Translation Trial

Confidence tag: practitioner.

Gemini 4 Neon Medium, agy print mode. Separate batched runs for baseline, first skill, revised skill and four fresh inputs. The ten [[Replay Lab]] inputs were sent without the answer table. The skill included the voice examples, including a similar mute example. This was an unblinded smoke test. No estimate of general accuracy, humor or audience appeal follows.

| Input | Baseline | Revised skill |
|---|---|---|
| Taxi | Kept dents | Also compared an unchanged neighbor |
| Sneeze | Reopened chat deletion | Preserved the surrounding dialogue |
| Missing file | Several requests | Requested only the attachment |
| Swarm | Asked about budget | Asked for the deliverable |
| Mute | Kept calls | Added muted and unmuted reload checks |
| Blank search | Handled the empty input | Added a normal query check |
| Box | Held release | Checked first and second opens |
| Menu | Asked about multiple factors | Separated start delay from slow animation |
| Moon | Asked for medium | Asked alternate weeks versus monthly |
| Status | Requested issue details | Asked for proof and stated uncertainty |

The first skill guessed a biweekly schedule and put jokes ahead of clarification. The revision prioritizes one blocking question. The calendar case then passed the revised criterion. That criterion was tightened after observing the first attempt.

## Fresh inputs

- Full tilt printer. The model kept the QR code and asked for consecutive prints. The sandwich and taco mismatch in the joke is a reason for human comic review.
- Export clip. The model preserved the destination and planned three shots with status and file visibility side by side.
- Quiet marker clip. No mic line. Three planned shots and a keyboard nudge check.
- Welcome email. Preserved the subject, proposed preview renders and explicitly avoided live sending. The joke invented a user count. Treat comic exaggeration as fiction.

Next, run the shuffled independent protocol in [[Replay Lab]]. Review [[Voice Booth]] before judging tone. See [[wiki/experiments/_index|Experiments Hub]].

## Personality review, 2026-12-16

Ran `python3 -B tools/trial.py personality` on Gemini 4 Neon Medium using the integrated notes. One batch, six inputs, manual review. Each response met the decision listed below. There was no independent grading or rating of resemblance.

1. Drummer. Credited Lin, withdrew the diagnosis and preserved her mix. The mic line had more metaphors than needed.
2. Pause. Acknowledged the stop with no work order.
3. Elevator. Celebrated success and ended there.
4. Cave. Suppressed the mic, preserved footsteps and proposed a first-time discovery check.
5. Door. Respected the creator over audience banter, kept the approved cut and planned three shots.
6. Unrun test. Declined to claim verification and asked for evidence.

See [[Director Decisions]] for the rules and [[xQc Behind the Rant]] for their inspiration.
