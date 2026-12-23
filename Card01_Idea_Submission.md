# NearMissLens — Idea Submission (Card 01)

> **Proactive Road Blackspot Discovery from Near-Misses — Before the First Fatal Crash**

---

### 1. Theme
**Data-Driven Road Safety / Smart Infrastructure & Vulnerable Road User Protection**  
*(Replace this label with the exact matching option from the three hackathon themes on your submission portal.)*

### 2. Problem Definition
India identifies road "blackspots" **reactively**—only after a 500 m stretch accumulates multiple fatal crashes or severe injuries over a rolling 3-year window. By the time a junction qualifies for funding and engineering fixes, dozens of preventable deaths have already occurred. Meanwhile, existing traffic CCTV cameras and low-cost dashcams record hundreds of daily **near-misses** at uncontrolled urban junctions and highway-village crossings that go completely unmeasured.

### 3. Road Users and Place
- **Who gets hurt:** Vulnerable Road Users (VRUs)—specifically **pedestrians** (elderly, school children, commuters) and **two-wheeler riders**.
- **Where:** Uncontrolled urban intersections, T-junctions near schools/markets, and highway-adjacent settlements where high-speed traffic mixes with local foot and two-wheeler crossings.
- **When:** Peak commute hours (08:00–10:30, 17:30–20:30) and low-visibility evening/night periods when driver speed and crossing demand collide.

### 4. Proposed Solution
**NearMissLens** is a lightweight, software-only analytics platform that converts short video clips (from existing municipal CCTV or a smartphone on a tripod) into **actionable road-safety risk maps**. Using standard traffic-engineering **Surrogate Safety Measures**—specifically **Time-to-Collision (TTC)** and **Post-Encroachment Time (PET)**—it automatically detects, scores, and clusters dangerous near-miss conflicts between vehicles and pedestrians. For every high-risk spot, it generates an **ROI-ranked intervention brief** (e.g., daylighting sightlines, zebra crossings with refuge islands, rumble strips, solar blinkers) ranked by *estimated crashes prevented per ₹1 lakh spent*, enabling authorities to fix deadly junctions **6–18 months before** a fatality happens.

### 5. Novelty
- **Shifts from lagging to leading indicators:** Current systems (MoRTH blackspot audits, FIR crash maps) wait for deaths to count risk. NearMissLens measures **pre-crash conflict physics (TTC/PET)** so cities act *before* fatalities accumulate.
- **Zero new roadside hardware:** Unlike expensive LiDAR, V2X units, or smart-pole pilots, NearMissLens runs on existing CCTV footage or 30-minute smartphone tripod surveys.
- **Engineering-actionable ROI, not just a heatmap:** Existing dashboards stop at plotting red dots. NearMissLens directly maps conflict *types* (e.g., right-turn vs. pedestrian, high-speed merge) to specific, low-cost engineering countermeasures with cost-effectiveness rankings.

### 6. Road Safety Impact
- **Target outcome:** Identify high-risk uncontrolled junctions **6–18 months earlier** than the 3-year crash-count cycle and reduce severe VRU conflict rates by **30–50%** at treated pilot junctions.
- **How we measure it:**
  1. **Conflict rate reduction:** Critical near-misses (TTC < 1.5 s or PET < 1.0 s) per 1,000 crossing events — before vs. 30 days after low-cost intervention.
  2. **Mean approach speed:** 85th-percentile vehicle speed entering conflict zones.
  3. **Time-to-diagnosis:** Weeks to identify a hazardous junction (target: **< 1 week** vs. 3-year historical crash lag).
  4. **Downstream lag metric:** Fatal/grievous injury crashes tracked over 6–12 months with local traffic police.

### 7. Evidence
- **Global benchmark (WHO Global Status Report on Road Safety 2023):** **1.19 million** people die on roads globally every year; **53%** are Vulnerable Road Users (pedestrians: **23%**, powered 2/3-wheelers: **21%**, cyclists: **6%**, micro-mobility: **3%**). Road trauma is the leading cause of death for ages **5–29**.
- **India context (MoRTH *Road Accidents in India* reports):** India records **~1.72 lakh (~172,000)** road fatalities annually; working-age adults (**18–45**) account for roughly **two-thirds (~66%)** of victims. Two-wheelers (~45%) and pedestrians (~20%) bear the heaviest burden. National and State Highways represent only **~5%** of road length yet account for **>59%** of all fatalities; **overspeeding** is implicated in **~68%** of deaths.
- **Structural gap:** Official blackspot remediation relies on a rolling 3-year crash history at 500 m segments—guaranteeing years of inaction at newly hazardous junctions (e.g., after a new school, metro station, or highway bypass opens).

### 8. Feasibility
- **Who deploys it:** Municipal road engineering cells, Smart City Integrated Command & Control Centres (ICCC), traffic police units, and NGOs/university road-safety audit teams.
- **Rough cost (per junction survey):**
  - **Software:** Open-source core (Python + browser dashboard) — **₹0 licensing cost**; optional cloud batch compute **~₹150–₹500 / month per junction** if automated continuously.
  - **Field data capture:** **₹0** (using existing CCTV) or **~₹1,200 one-time** phone tripod for manual 30-minute peak-hour audits.
  - **Typical recommended low-cost fixes:** Paint/markings & rumble strips (**₹15,000–₹40,000**), solar flashing beacon (**₹18,000–₹35,000**), sightline clearing/daylighting (**₹5,000–₹15,000**), pedestrian refuge island (**₹1.2–₹2.5 lakh**).
- **Pilot readiness:** Working PoC included (Card 02) with deterministic trajectory analyzer, unit tests, sample multi-junction benchmark data, and interactive browser simulator for live demonstrations.
