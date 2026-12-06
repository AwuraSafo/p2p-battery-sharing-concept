"""
Peer-to-Peer Mobile Battery Sharing: Exploratory Concept Simulation (v0.1)
Author: Awura Ama Safo

A synthetic proof-of-concept exploring spatial proximity matching, privacy-preserving
zone bucketing, and potential power-bank electronic waste reduction across three
high-foot-traffic urban hotspots.
"""

import numpy as np
import matplotlib.pyplot as plt


def simulate_p2p_battery_sharing(seed: int = 42) -> None:
    rng = np.random.default_rng(seed)

    hotspots = {
        "Madina Zongo Junction": {"commuters": 240, "radius_m": 250, "outage_boost": 1.25},
        "Kwame Nkrumah Circle": {"commuters": 220, "radius_m": 280, "outage_boost": 1.20},
        "UG Balme Library": {"commuters": 140, "radius_m": 150, "outage_boost": 1.00},
    }

    max_walk_m = 100.0
    min_overlap_min = 20.0
    donor_min_start = 75.0
    donor_safety_floor = 50.0
    recipient_max_start = 15.0
    share_packet_pct = 20.0

    summary_rows = []
    total_rescued = 0
    total_stranded = 0

    for name, cfg in hotspots.items():
        n = cfg["commuters"]
        # Assign synthetic 2D coordinates (in meters) within each hotspot
        angles = rng.uniform(0, 2 * np.pi, n)
        radii = cfg["radius_m"] * np.sqrt(rng.uniform(0, 1, n))
        coords = np.column_stack([radii * np.cos(angles), radii * np.sin(angles)])

        # Simulate initial phone battery levels (%) and expected dwell time (minutes)
        battery = rng.uniform(5, 98, n)
        dwell_min = rng.uniform(10, 90, n)

        # Coarse spatial privacy bucketing (50m grid cells instead of exact GPS coordinates)
        bucketed_coords = np.round(coords / 50.0) * 50.0

        stranded_idx = np.where(battery <= recipient_max_start)[0]
        donor_idx = np.where(
            (battery >= donor_min_start)
            & ((battery - share_packet_pct) >= donor_safety_floor)
            & (dwell_min >= min_overlap_min)
        )[0].tolist()

        matched = 0
        meetup_distances = []

        for s_idx in stranded_idx:
            if dwell_min[s_idx] < min_overlap_min or not donor_idx:
                continue

            # Compute bucketed walking distance to available donors
            s_pos = bucketed_coords[s_idx]
            d_positions = bucketed_coords[donor_idx]
            distances = np.linalg.norm(d_positions - s_pos, axis=1)

            valid = np.where(distances <= max_walk_m)[0]
            if len(valid) > 0:
                best_local = valid[np.argmin(distances[valid])]
                chosen_donor = donor_idx.pop(best_local)
                matched += 1
                meetup_distances.append(distances[best_local])
                battery[chosen_donor] -= share_packet_pct
                battery[s_idx] += share_packet_pct

        match_rate = (matched / len(stranded_idx) * 100.0) if len(stranded_idx) > 0 else 0.0
        avg_dist = float(np.mean(meetup_distances)) if meetup_distances else 0.0

        total_stranded += len(stranded_idx)
        total_rescued += matched
        summary_rows.append((name, len(stranded_idx), matched, match_rate, avg_dist))

    # Estimate annual power-bank e-waste offset across a 600-commuter cohort
    # Assumption: 1 avoided backup power bank (0.25 kg) per 4 recurringly rescued commuters
    avoided_power_banks = int(round((total_rescued * 22) / 4.0))
    avoided_ewaste_kg = avoided_power_banks * 0.25

    print("=== P2P Mobile Battery Sharing Concept Simulation (v0.1) ===")
    for name, stranded, matched, rate, dist in summary_rows:
        print(
            f"{name}: {matched}/{stranded} stranded users matched ({rate:.1f}%), "
            f"avg bucketed distance: {dist:.1f} m"
        )
    print(f"Overall Daily Match Rate: {total_rescued}/{total_stranded} ({total_rescued / total_stranded * 100:.1f}%)")
    print(f"Projected Annual Backup Power Banks Offset (Cohort): ~{avoided_power_banks} units (~{avoided_ewaste_kg:.1f} kg Li-ion e-waste)")

    # Generate 2-panel visual diagnostic chart
    names = [r[0].replace(" ", "\n") for r in summary_rows]
    match_rates = [r[3] for r in summary_rows]
    avg_dists = [r[4] for r in summary_rows]

    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2))

    axes[0].bar(names, match_rates, color=["#0f766e", "#0369a1", "#4f46e5"], alpha=0.88)
    axes[0].set_ylim(0, 100)
    axes[0].set_ylabel("Stranded Users Matched (%)")
    axes[0].set_title("100m Privacy-Bucketed Match Rate")

    axes[1].bar(names, avg_dists, color=["#d97706", "#b45309", "#92400e"], alpha=0.88)
    axes[1].set_ylim(0, 100)
    axes[1].set_ylabel("Mean Meetup Distance (m)")
    axes[1].set_title("Average Donor-Recipient Walk Distance")

    plt.tight_layout()
    plt.savefig("p2p_concept_diagnostics.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    simulate_p2p_battery_sharing()
