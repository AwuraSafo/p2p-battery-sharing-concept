# Peer-to-Peer Mobile Battery Sharing (Concept Prototype v0.1)

> **Author's Note:** In rapidly growing cities facing unstable grid power and long daily commutes, people routinely get stranded with dead phones while commuters sitting meters away carry 80% to 90% surplus battery, or millions buy short-lived backup power banks that end up as toxic electronic waste. Because no safe, community-driven software network connects nearby strangers to share surplus mobile power, that existing capacity goes unused.
>
> This repository is an **early, exploratory Python sandbox** where I am testing the basic matching logic and sustainability math behind that idea. Turning a concept like this into reality requires far more than code: it calls for collaborating with interdisciplinary researchers and practitioners to master **spatial network modeling**, **data-privacy and algorithmic governance**, and **circular-economy policy and behavioral adoption**.

## What This Exploratory Prototype Tests

Using synthetic parameters modeled around three high-foot-traffic urban hotspots (**Madina Zongo Junction**, **Kwame Nkrumah Circle**, and **University of Ghana Balme Library**), `concept_simulation.py` explores three foundational questions:

1. **Spatial Proximity Matching (`100m` Radius):** How often can a stranded user (`<= 15%` battery) be paired with a willing donor (`>= 75%` battery) within a 100-meter walking radius who shares at least 20 minutes of overlapping dwell time?
2. **Privacy and Safety Guardrails:** How does coarse spatial zone-bucketing (avoiding continuous raw GPS tracking) combined with a strict **donor battery floor (`>= 50%`)** affect match success rates?
3. **E-Waste and Micro-Resilience Potential:** Across a simulated cohort of 600 daily commuters, how many redundant backup power banks (and kilograms of lithium-ion e-waste) could peer-to-peer sharing offset, particularly during peak evening commutes and grid outages?

## Open Questions for Future Research

Because this script uses synthetic assumptions rather than live field data, several real-world questions remain open for formal empirical investigation:
- **Urban Spatial Routing:** How do street layouts, pedestrian barriers, and multi-floor indoor environments affect real-world donor-recipient meetup times compared to straight-line radius estimates?
- **Data Governance and User Trust:** What legal liability standards, data-minimization rules, and automated cut-off protocols are required so strangers feel safe connecting devices without exposing personal data?
- **Behavioral Incentives and Circular Policy:** What micro-incentives (such as campus green credits or telecom loyalty points) encourage sustained sharing, and how can municipal e-waste frameworks support decentralized energy sharing?

## Running the Simulation

```bash
git clone https://github.com/AwuraSafo/p2p-battery-sharing-concept.git
cd p2p-battery-sharing-concept
pip install numpy matplotlib
python concept_simulation.py
```

## Author

**Awura Ama Safo**
