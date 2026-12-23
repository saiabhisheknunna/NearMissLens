# NearMissLens — Pitch Deck Content (Card 04)

> **10-Slide Deck Blueprint** — Save as PDF or PPT (≤ 50 MB).  
> **Strictly follows the PDF rule:** **Novelty FIRST, then the solution**, covering all 8 required topics.

---

### Slide 1 — Title Slide
- **Title:** **NearMissLens**
- **Subtitle:** *Finding Deadly Road Blackspots 6–18 Months Before the First Fatal Crash*
- **Footer:** Theme: `[Exact Hackathon Theme]` · Team: `[Your Team Name]`

### Slide 2 — **1. Novelty: Why Today's Approach Fails (Lead With This!)**
- **Headline:** *Today, we count deaths. Tomorrow, we measure near-misses.*
- **Comparison Table:**
  | Today (Reactive) | NearMissLens (Proactive) |
  |---|---|
  | Waits for 3 years of fatal crashes | Measures daily near-misses (**TTC & PET**) |
  | Stops at crash heatmaps | Outputs **ROI-ranked** low-cost fixes |
  | Needs new sensors / LiDAR pilots | Uses **existing CCTV** or a ₹1,200 tripod |
- **Why it matters:** Every month a dangerous junction waits to qualify as a "blackspot," preventable lives are lost.

### Slide 3 — The Evidence Behind the Problem
- **WHO (2023):** **1.19M** global road deaths/year; **53%** are Vulnerable Road Users (pedestrians 23%, 2/3-wheelers 21%, cyclists 6%).
- **India (MoRTH):** **~1.72 lakh** fatalities/year; **66%** are ages 18–45; highways are **5%** of roads yet **>59%** of deaths; overspeeding drives **~68%**.
- **Visual cue:** Simple bar chart highlighting VRUs vs. other road users.

### Slide 4 — **2. The Solution: How NearMissLens Works**
- **3-Step Flow Diagram:**
  1. **Capture:** 30-min peak-hour clip from existing CCTV or phone tripod.
  2. **Compute (Physics, not black-box):** Track road users → compute **Time-to-Collision (TTC < 1.5 s)** & **Post-Encroachment Time (PET < 1.0 s)**.
  3. **Act:** Auto-rank junctions (0–100 Risk Score) + recommend low-cost fixes by **Risk Reduction per ₹ Lakh**.
- **Primary users:** Municipal road engineers, Smart City ICCCs, traffic police, road-safety audit teams.

### Slide 5 — **3. Current Stage: Working Software PoC**
- **Stage:** **Working Proof of Concept** (reproducible offline, zero hardware dependency)
- **What's built right now:**
  - Pure-Python analyzer (`nearmiss_analyzer.py`) — TTC, PET, Risk Score, ROI recommender
  - Deterministic 3-junction benchmark dataset (`J01_School_Crossing`, `J02_Highway_Merge`, `J03_Signal_Junction`)
  - **7/7 automated unit tests passing**
  - Interactive browser simulator (`dashboard.html`) with live *Before vs. After* fix toggle
- **Honest limitations:** Constant-velocity TTC edge cases, camera occlusion/calibration, and low-light RGB CCTV limits.

### Slide 6 — **4. Road Safety Impact & How We Measure It**
- **Target outcome:** Detect hazardous junctions **6–18 months earlier** and cut severe VRU near-misses by **30–50%** at treated sites.
- **Measurement Plan:**
  - **Leading metric:** Critical near-misses (TTC < 1.5 s / PET < 1.0 s) per 1,000 crossings — before vs. 30 days after fix.
  - **Behavior metric:** 85th-percentile approach speed into conflict zone.
  - **Lagging metric:** Fatal & grievous injury crashes over 6–12 months (with traffic police).

### Slide 7 — **5. Feasibility, Cost & Pilot Readiness**
- **Software cost:** ₹0 licensing (open-source core); optional ~₹150–₹500/month cloud batch compute per junction.
- **Data capture cost:** ₹0 (existing CCTV) or ~₹1,200 one-time smartphone tripod.
- **Typical low-cost fixes recommended:**
  - Sightline clearing: **₹5k–₹15k**
  - Zebra crossing + solar beacon: **₹18k–₹35k**
  - Transverse rumble strips: **₹15k–₹40k**
  - Raised pedestrian refuge island: **₹1.2–₹2.5 lakh**
- **30-Day Pilot:** Survey 3 high-risk junctions → deploy top ROI fix on 1 → re-measure after 30 days.

### Slide 8 — **6. Scalability**
- **1 junction → 1 ward → 1 city → state/national highway corridors.**
- Because it runs on standard video and needs **zero proprietary roadside hardware**, any Smart City ICCC or district engineering cell can batch-audit **dozens of junctions per week**.
- Works globally on any urban or rural road mix (cars, 2-wheelers, auto-rickshaws, trucks, pedestrians).

### Slide 9 — **7. Team**
- `[Member 1]` — Problem Research, TTC/PET Safety Physics & Python Core
- `[Member 2]` — Interactive Simulator (`dashboard.html`), Testing & Demo Video
- `[Member 3]` — Engineering Countermeasure Costs, Pitch Deck & Field Audit Plan

### Slide 10 — **8. Roadmap & Support Needed**
- **Phase 1 (Done):** Working TTC/PET PoC, benchmark tests, interactive simulator.
- **Phase 2 (Month 1–2):** Plug in YOLOv8 + ByteTrack + 4-point ground-plane homography calibration on real anonymized CCTV clips.
- **Phase 3 (Month 3–6):** Live pilot with 1 municipality / traffic police division (3–10 junctions).
- **Support needed:** Access to anonymized sample CCTV clips from 2–3 junctions + mentor guidance from traffic engineers for local IRC countermeasure validation.
