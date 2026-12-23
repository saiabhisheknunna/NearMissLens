# NearMissLens — Proactive Road Blackspot Discovery

> **Road Safety Hackathon 2027**  
> Finding deadly road blackspots **6–18 months before the first fatal crash** using physics-based near-miss analytics (**TTC** & **PET**) on existing CCTV or smartphone tripod video — with **₹0 new roadside hardware**.

---

## Submission Package Overview

| Card | File | Purpose |
|---|---|---|
| **01 — Idea Submission** *(Required)* | [`Card01_Idea_Submission.pdf`](Card01_Idea_Submission.pdf) ([source](Card01_Idea_Submission.md)) | 2-page PDF covering all 8 required Card 01 points |
| **02 — Proof of Concept** *(20% weight)* | [`NearMissLens_PoC.zip`](NearMissLens_PoC.zip) / [`Card02_PoC/`](Card02_PoC/) | Complete runnable Python PoC, unit tests, interactive simulator & [PoC README](Card02_PoC/README.md) |
| **03 — Demo Video** *(10% weight)* | [`Card03_Demo_Video_Script.md`](Card03_Demo_Video_Script.md) | Frame-by-frame **1:50** script (≤ 2:00 max) for screen-recording `dashboard.html` & CLI |
| **04 — Pitch Deck** *(Required on portal)* | [`Card04_Pitch_Deck.pdf`](Card04_Pitch_Deck.pdf) ([source](Card04_Pitch_Deck.md)) | 10-slide widescreen PDF starting with **Novelty first** |
| **Checklist** | [`SUBMISSION_CHECKLIST.md`](SUBMISSION_CHECKLIST.md) | Final verification matching Page 5 of the guidelines |

---

## Quick Start (Run the PoC)

No `pip install` required — pure **Python 3.9+** standard library + any modern web browser.

```bash
cd Card02_PoC

# 1. Regenerate deterministic 3-junction benchmark data (already included)
python sample_data/generate_data.py

# 2. Run the TTC / PET near-miss analyzer
python nearmiss_analyzer.py --input sample_data/junction_trajectories.csv --out sample_results.json

# 3. Run automated unit tests (7/7 passing)
python -m unittest test_nearmiss.py -v
```

For the live visual demo, double-click **`Card02_PoC/dashboard.html`** (runs completely offline) and toggle **Apply Low-Cost Fix** to see approach speeds and junction risk drop in real time.

---

## Verified Benchmark Results

| Junction Scenario | Risk Score | Tier | Critical | High | VRU Conflicts | Top ROI Fix |
|---|---:|---|---:|---:|---:|---|
| `J01_School_Crossing` | **100/100** | `CRITICAL` | 5 | 4 | 9 | Sightline Clearing (~₹0.12L, −18% risk) |
| `J02_Highway_Merge` | **100/100** | `CRITICAL` | 5 | 0 | 4 | Sightline Clearing (~₹0.12L, −18% risk) |
| `J03_Signal_Junction` | **0/100** | `LOW` | 0 | 0 | 0 | Routine Re-Audit (~₹0.05L) |

Unit test suite: **`Ran 7 tests in 0.034s — OK`**.

---

## Full Technical Documentation & Limitations

See **[`Card02_PoC/README.md`](Card02_PoC/README.md)** for all 8 required PoC README sections:
1. Theme and problem
2. Solution overview
3. How it works
4. Setup and run
5. Data or components (with cost)
6. Results & where it fails (known limitations)
7. Demo and pitch links
8. Team
