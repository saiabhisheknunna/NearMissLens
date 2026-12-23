# NearMissLens — Demo Video Script (Card 03)

> **Target Duration:** **1:50** (strictly under the **2:00 maximum** rule)  
> **Format:** MP4 (1080p), screen recording + crisp voiceover (NO static slide deck!)  
> **Follows PDF structure:** First 20 s (Problem) → Next 70 s (Working Product) → Last 30 s (Impact & Next Steps)

---

### [0:00 – 0:20] THE PROBLEM (20 seconds)
- **Visual:** Start with a real clip/photo of a busy uncontrolled school crossing or highway-village junction (or `dashboard.html` on `J01_School_Crossing` in full view). Show subtle text overlay: *"1.72 lakh deaths/year in India · 3-year crash lag for blackspots"*.
- **Voiceover:**
  > *"Every year, 1.72 lakh people die on Indian roads — and two-thirds are pedestrians and two-wheeler riders. Worse, governments only declare a 'blackspot' after multiple fatal crashes occur over three years. That means we literally wait for deaths before fixing dangerous junctions. Meet **NearMissLens** — we find deadly junctions before the first fatal crash."*

### [0:20 – 1:30] THE WORKING SOLUTION (70 seconds)
- **0:20 – 0:50 | Live Simulator (`dashboard.html`)**
  - **Visual:** Play `J01_School_Crossing` in `dashboard.html`. Point cursor at the red TTC conflict rings flashing between `P1` and `2W1`, and the `Detected Near-Miss Feed` logging `TTC < 1.5 s`. Switch briefly to `J02_Highway_Merge`, then `J03_Signal_Junction` (`0/100 LOW RISK`).
  - **Voiceover:**
    > *"Here is our working PoC. NearMissLens takes trajectories from existing CCTV or a smartphone tripod and computes two traffic-engineering safety metrics: **Time-to-Collision** and **Post-Encroachment Time**. On this uncontrolled school crossing, red rings instantly catch critical pedestrian–two-wheeler near-misses under 1.5 seconds — scoring it **Critical Risk**. Compare that with a signalized junction: **zero** false-positive alerts."*
- **0:50 – 1:10 | ROI Fix Toggle (`dashboard.html`)**
  - **Visual:** Click **"Apply Low-Cost Fix"**. Watch the rumble strips, zebra crossing, and solar beacon appear, vehicles slow down, and the Risk Score drop dramatically.
  - **Voiceover:**
    > *"Instead of stopping at red dots, NearMissLens maps each conflict to low-cost fixes ranked by **risk reduction per lakh spent** — like sightline clearing, solar beacons, and rumble strips. Toggling those fixes shows approach speeds dropping and risk falling sharply."*
- **1:10 – 1:30 | Reproducible Python Engine & Unit Tests (Terminal)**
  - **Visual:** Switch to terminal and run:
    `python nearmiss_analyzer.py` and `python -m unittest test_nearmiss.py -v`. Show the clean ranked table and `OK (7 tests)`.
  - **Voiceover:**
    > *"Under the hood is a reproducible, pure-Python engine that runs in under a second with zero new roadside hardware — and all seven automated unit tests pass."*

### [1:30 – 2:00] SAFETY IMPACT & NEXT STEPS (30 seconds)
- **Visual:** Show side-by-side summary overlay on screen:
  - **6–18 months** earlier hazard detection
  - **30–50%** target reduction in severe VRU near-misses
  - **₹0** new camera hardware required
- **Voiceover:**
  > *"Our goal is simple: cut diagnosis time from **three years to under one week**, and reduce severe pedestrian and two-wheeler near-misses by **30 to 50%** at pilot junctions — using cameras cities already own. Next, we will plug in live YOLOv8 and ByteTrack to run a 30-day pilot on three high-risk junctions with local traffic police. Thank you."*

---

### Quick Recording Checklist
- [ ] Total video length is **≤ 2:00** (aim for 1:48–1:55).
- [ ] Screen text is crisp and readable at 1080p (increase terminal font size to 16–18 pt).
- [ ] Shows the **working PoC**, not slides.
- [ ] Uploaded to Google Drive with **"Anyone with the link → Viewer"** enabled.
- [ ] Tested in an **Incognito/Private** browser window.
