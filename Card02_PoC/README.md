# NearMissLens — Proof of Concept (Card 02)

> Proactive road blackspot discovery from near-miss trajectories using **Time-to-Collision (TTC)** and **Post-Encroachment Time (PET)** — before the first fatal crash.

---

## 1. Theme and Problem
**Theme:** Data-Driven Road Safety / Smart Infrastructure & Vulnerable Road User Protection *(match exact label on portal)*.

**Problem:** Road agencies identify "blackspots" reactively—only after multiple fatal crashes occur over a 3-year window. Pedestrians and two-wheeler riders bear the brunt of fatalities at uncontrolled urban intersections and highway-village crossings long before those junctions qualify for engineering fixes.

## 2. Solution Overview
**NearMissLens** analyzes timestamped trajectories extracted from short CCTV or smartphone tripod clips to:
1. Detect **near-miss conflicts** using established surrogate safety physics (**TTC** and **PET**).
2. Assign every junction a **Risk Score (0–100)** prioritizing Vulnerable Road User (VRU) conflicts.
3. Recommend **low-cost engineering interventions** (sightline clearing, rumble strips, zebra crossing + solar beacon, refuge island) ranked by **risk reduction per ₹ lakh**.

**Users:** Municipal road engineers, Smart City ICCCs, traffic police, and road-safety audit teams.

## 3. How It Works
```
[CCTV / Phone Video] ──► [Object Detection + Tracking (prod: YOLOv8 + ByteTrack)]
                                       │
                                       ▼ (x, y, vx, vy, t)
                         [nearmiss_analyzer.py (PoC Core)]
                           ├─ Constant-velocity TTC projection
                           ├─ Path-intersection PET estimation
                           ├─ VRU-weighted severity & Risk Score (0–100)
                           └─ ROI-ranked intervention recommender
                                       │
                     ┌─────────────────┴─────────────────┐
                     ▼                                   ▼
           [sample_results.json]                 [dashboard.html]
     (Auditable metrics for engineers)     (Live interactive visual demo)
```

- **TTC (Time-to-Collision):** Projected time until two converging road users collide if velocities stay constant. `TTC < 1.5 s` = **CRITICAL**, `< 2.5 s` = **HIGH**, `< 3.5 s` = **MODERATE**.
- **PET (Post-Encroachment Time):** Time gap between the first user leaving a shared conflict zone and the second entering it. `PET < 1.0 s` = **CRITICAL**, `< 2.0 s` = **HIGH**, `< 3.0 s` = **MODERATE**.
- **Pure-Python Core:** Zero heavy dependencies for full reproducibility during evaluation.

## 4. Setup and Run

### Requirements
- **Python 3.9+** (standard library only — no `pip install` needed)
- Any modern web browser (for `dashboard.html`)

### Steps
```bash
# 1. Generate deterministic benchmark trajectory data (already included)
python sample_data/generate_data.py

# 2. Run the NearMissLens analyzer
python nearmiss_analyzer.py --input sample_data/junction_trajectories.csv --out sample_results.json

# 3. Run automated unit tests
python -m unittest test_nearmiss.py -v

# 4. Open the interactive visual simulator for live demos
# Double-click dashboard.html (works fully offline, no server required)
```

## 5. Data or Components

| Component | Description | Cost |
|---|---|---|
| `nearmiss_analyzer.py` | Pure-Python TTC/PET conflict engine + intervention ROI ranker | ₹0 (open source) |
| `dashboard.html` | Self-contained interactive junction simulator & risk heatmap | ₹0 (open source) |
| `sample_data/junction_trajectories.csv` | Deterministic synthetic benchmark across 3 Indian road scenarios (`J01_School_Crossing`, `J02_Highway_Merge`, `J03_Signal_Junction`) at 5 Hz | ₹0 |
| `sample_data/generate_data.py` | Reproducible dataset generator (`seed=42`) | ₹0 |
| `test_nearmiss.py` | 7 unit & end-to-end tests covering math, edge cases, and ranking | ₹0 |
| *Field hardware (for deployment)* | Existing municipal CCTV **or** optional smartphone tripod | ₹0 – ₹1,200 one-time |

> **Transparency note:** Benchmark data is synthetically calibrated to realistic urban/highway dimensions and speeds so reviewers can verify every calculation offline with zero privacy/GDPR issues from raw CCTV faces or license plates.

## 6. Results
Executed on `junction_trajectories.csv` (3 junctions, 34 tracked road users, 5 Hz sampling):

- **All 7 automated tests pass** (`python -m unittest test_nearmiss.py -v`).
- **Clear separation between high-risk and safe junctions:**
  - `J01_School_Crossing` (uncontrolled) → **`100/100 [CRITICAL]`** (`Crit: 5, High: 4, Mod: 0, VRU: 9`)
  - `J02_Highway_Merge` (high-speed uncontrolled) → **`100/100 [CRITICAL]`** (`Crit: 5, High: 0, Mod: 0, VRU: 4`)
  - `J03_Signal_Junction` (signalized baseline) → **`0/100 [LOW]`** (`Crit: 0, High: 0, Mod: 0, VRU: 0`)
- *Exact printed output is reproducible in < 0.2 seconds by running `nearmiss_analyzer.py` and inspected in `sample_results.json`.*

### Where It Fails (Known Limitations)
1. **Constant-velocity TTC assumption:** Vehicles executing sudden emergency braking or sharp swerves right before impact can cause brief TTC over- or under-estimation (mitigated partially by pairing TTC with PET).
2. **Camera occlusion & angle distortion:** In production video ingestion, heavy buses blocking a child crossing or uncalibrated camera homography can drop tracks or distort meter distances (requires one-time 4-point ground-plane calibration per camera).
3. **Low-light / monsoon visibility:** Standard RGB CCTV degrades in heavy rain/glare; requires flagging low-confidence frames instead of silently scoring missed pedestrians.
4. **Synthetic PoC input:** This PoC validates the physics, ranking, and ROI engine on calibrated synthetic tracks; Phase 2 plugs in live YOLOv8 + ByteTrack on real municipal CCTV clips.

## 7. Demo and Pitch Links
- **Demo Video (≤ 2 min):** `[PASTE_PUBLIC_GOOGLE_DRIVE_LINK_HERE]`
- **Pitch Deck (PDF/PPT, ≤ 10 slides):** `[PASTE_PUBLIC_GOOGLE_DRIVE_LINK_HERE]`

*(Before submitting, verify both links open in an Incognito/Private browser window without signing in.)*

## 8. Team
| Member | Role & What They Built |
|---|---|
| `[Member 1 Name]` | Road safety research, problem evidence, TTC/PET algorithm & `nearmiss_analyzer.py` |
| `[Member 2 Name]` | Interactive simulator (`dashboard.html`), unit testing & demo video recording |
| `[Member 3 Name]` | Pitch deck design, intervention cost/ROI research & submission packaging |
