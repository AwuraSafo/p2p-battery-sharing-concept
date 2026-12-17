"""
Peer-to-Peer Mobile Energy Sharing Network: Exploratory Simulation (v0.2)
Author: Awura Ama Safo

Synthetic proof-of-concept for privacy-conscious matching between people
requesting emergency phone charging and willing donors with compatible
reverse-charging capability.

Important:
- This is a software simulation, not a physical energy-transfer implementation.
- Energy is modelled in watt-hours (Wh), not by directly transferring battery %.
- Location, consent, device capability and availability are synthetic inputs.
- Environmental benefits are not estimated in this version.
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple

import numpy as np
import matplotlib.pyplot as plt


@dataclass
class Commuter:
    commuter_id: int
    x_m: float
    y_m: float
    battery_capacity_wh: float
    battery_level_pct: float
    arrival_min: float
    departure_min: float
    supports_reverse_charging: bool
    supports_receiving_charge: bool
    compatible_connection: bool
    willing_to_share: bool

    @property
    def battery_energy_wh(self) -> float:
        return self.battery_capacity_wh * self.battery_level_pct / 100.0


def make_commuters(
    rng: np.random.Generator,
    count: int,
    radius_m: float,
    arrival_window_min: float = 30.0,
) -> List[Commuter]:
    """Create synthetic commuters and device/availability attributes."""
    angles = rng.uniform(0, 2 * np.pi, count)
    radii = radius_m * np.sqrt(rng.uniform(0, 1, count))
    x_values = radii * np.cos(angles)
    y_values = radii * np.sin(angles)

    commuters = []
    for idx in range(count):
        arrival = float(rng.uniform(0, arrival_window_min))
        dwell = float(rng.uniform(20, 90))
        capacity = float(rng.choice([12.0, 15.4, 19.25, 22.0]))  # approximate phone battery Wh
        commuters.append(
            Commuter(
                commuter_id=idx,
                x_m=float(x_values[idx]),
                y_m=float(y_values[idx]),
                battery_capacity_wh=capacity,
                battery_level_pct=float(rng.uniform(5, 98)),
                arrival_min=arrival,
                departure_min=arrival + dwell,
                supports_reverse_charging=bool(rng.random() < 0.35),
                supports_receiving_charge=bool(rng.random() < 0.95),
                compatible_connection=bool(rng.random() < 0.85),
                willing_to_share=bool(rng.random() < 0.65),
            )
        )
    return commuters


def bucket_location(x_m: float, y_m: float, grid_size_m: float = 50.0) -> Tuple[float, float]:
    """Return a coarse grid-cell centre; this is not an exact GPS location."""
    return (
        float(np.round(x_m / grid_size_m) * grid_size_m),
        float(np.round(y_m / grid_size_m) * grid_size_m),
    )


def overlap_minutes(a: Commuter, b: Commuter) -> float:
    """Calculate how long two commuters are present at the same time."""
    return max(0.0, min(a.departure_min, b.departure_min) - max(a.arrival_min, b.arrival_min))


def energy_transfer(
    donor: Commuter,
    recipient: Commuter,
    donor_reserve_pct: float,
    recipient_target_pct: float,
    transfer_efficiency: float,
) -> Dict[str, float]:
    """
    Calculate donor energy drawn and recipient energy received.

    Efficiency represents losses in the charging path. It is a simplifying
    assumption and does not model device-specific charging curves or heat.
    """
    donor_energy_above_reserve = max(
        0.0,
        donor.battery_capacity_wh
        * (donor.battery_level_pct - donor_reserve_pct)
        / 100.0,
    )
    recipient_energy_needed = max(
        0.0,
        recipient.battery_capacity_wh
        * (recipient_target_pct - recipient.battery_level_pct)
        / 100.0,
    )

    donor_energy_drawn_wh = min(
        donor_energy_above_reserve,
        recipient_energy_needed / transfer_efficiency,
    )
    recipient_energy_received_wh = donor_energy_drawn_wh * transfer_efficiency

    return {
        "donor_energy_drawn_wh": donor_energy_drawn_wh,
        "recipient_energy_received_wh": recipient_energy_received_wh,
    }


def simulate_p2p_energy_sharing(seed: int = 42) -> None:
    rng = np.random.default_rng(seed)

    hotspots = {
        "Madina Zongo Junction": {"commuters": 240, "radius_m": 250},
        "Kwame Nkrumah Circle": {"commuters": 220, "radius_m": 280},
        "UG Balme Library": {"commuters": 140, "radius_m": 150},
    }

    # Initial model assumptions; these should be tested in sensitivity analysis.
    max_walk_m = 100.0
    privacy_grid_m = 50.0
    min_overlap_min = 20.0
    donor_min_start_pct = 75.0
    donor_reserve_pct = 50.0
    recipient_max_start_pct = 15.0
    recipient_target_pct = 20.0
    transfer_efficiency = 0.85

    summary_rows = []
    total_requests = 0
    total_matched = 0
    total_energy_received_wh = 0.0
    total_energy_drawn_wh = 0.0

    for hotspot_name, config in hotspots.items():
        commuters = make_commuters(
            rng,
            count=config["commuters"],
            radius_m=config["radius_m"],
        )

        recipients = [
            person for person in commuters
            if person.battery_level_pct <= recipient_max_start_pct
        ]
        donors = [
            person for person in commuters
            if person.battery_level_pct >= donor_min_start_pct
            and person.battery_level_pct > donor_reserve_pct
            and person.supports_reverse_charging
            and person.willing_to_share
        ]

        # Store coarse coordinates for matching; exact coordinates are not used
        # by the matching-distance calculation.
        bucketed = {
            person.commuter_id: bucket_location(
                person.x_m, person.y_m, privacy_grid_m
            )
            for person in commuters
        }

        matched = 0
        distances_m = []
        energy_received_values = []
        used_donor_ids = set()

        # Process the lowest-battery recipients first.
        recipients.sort(key=lambda person: person.battery_level_pct)

        for recipient in recipients:
            recipient_candidates = []

            for donor in donors:
                if donor.commuter_id in used_donor_ids:
                    continue
                if not donor.compatible_connection or not recipient.supports_receiving_charge:
                    continue
                if not recipient.compatible_connection:
                    continue
                if overlap_minutes(donor, recipient) < min_overlap_min:
                    continue

                donor_xy = bucketed[donor.commuter_id]
                recipient_xy = bucketed[recipient.commuter_id]
                distance = float(
                    np.linalg.norm(np.array(donor_xy) - np.array(recipient_xy))
                )
                if distance > max_walk_m:
                    continue

                transfer = energy_transfer(
                    donor=donor,
                    recipient=recipient,
                    donor_reserve_pct=donor_reserve_pct,
                    recipient_target_pct=recipient_target_pct,
                    transfer_efficiency=transfer_efficiency,
                )
                if transfer["recipient_energy_received_wh"] <= 0:
                    continue

                # Nearest suitable, consenting donor is selected.
                recipient_candidates.append((distance, donor, transfer))

            if not recipient_candidates:
                continue

            recipient_candidates.sort(key=lambda item: item[0])
            distance, chosen_donor, transfer = recipient_candidates[0]

            # Consent is represented by willing_to_share=True in the synthetic
            # data. No automatic physical connection is initiated by this model.
            donor_drawn = transfer["donor_energy_drawn_wh"]
            recipient_received = transfer["recipient_energy_received_wh"]

            chosen_donor.battery_level_pct -= (
                donor_drawn / chosen_donor.battery_capacity_wh * 100.0
            )
            recipient.battery_level_pct += (
                recipient_received / recipient.battery_capacity_wh * 100.0
            )

            used_donor_ids.add(chosen_donor.commuter_id)
            matched += 1
            distances_m.append(distance)
            energy_received_values.append(recipient_received)
            total_energy_drawn_wh += donor_drawn
            total_energy_received_wh += recipient_received

        request_count = len(recipients)
        total_requests += request_count
        total_matched += matched

        match_rate = matched / request_count * 100.0 if request_count else 0.0
        average_distance = float(np.mean(distances_m)) if distances_m else 0.0
        average_energy = float(np.mean(energy_received_values)) if energy_received_values else 0.0

        summary_rows.append(
            (hotspot_name, request_count, matched, match_rate, average_distance, average_energy)
        )

    overall_rate = total_matched / total_requests * 100.0 if total_requests else 0.0

    print("=== P2P Mobile Energy Sharing Simulation (v0.2) ===")
    print("Synthetic simulation only; no physical energy transfer is performed.")
    print(f"Assumed transfer efficiency: {transfer_efficiency:.0%}")
    print(f"Donor reserve: {donor_reserve_pct:.0f}% | Recipient target: {recipient_target_pct:.0f}%")
    print()

    for name, requests, matched, rate, distance, avg_energy in summary_rows:
        print(
            f"{name}: {matched}/{requests} requests matched ({rate:.1f}%), "
            f"average bucketed distance: {distance:.1f} m, "
            f"average energy received: {avg_energy:.2f} Wh"
        )

    print()
    print(f"Overall match rate: {total_matched}/{total_requests} ({overall_rate:.1f}%)")
    print(f"Total energy drawn from donor phones: {total_energy_drawn_wh:.2f} Wh")
    print(f"Total energy received by recipient phones: {total_energy_received_wh:.2f} Wh")
    print(
        f"Modelled transfer losses: "
        f"{total_energy_drawn_wh - total_energy_received_wh:.2f} Wh"
    )

    # Diagnostic plots
    names = [row[0].replace(" ", "\n") for row in summary_rows]
    match_rates = [row[3] for row in summary_rows]
    average_distances = [row[4] for row in summary_rows]
    average_energy = [row[5] for row in summary_rows]

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))

    axes[0].bar(names, match_rates)
    axes[0].set_ylim(0, 100)
    axes[0].set_ylabel("Requests matched (%)")
    axes[0].set_title("Match rate")

    axes[1].bar(names, average_distances)
    axes[1].set_ylabel("Distance (m)")
    axes[1].set_title("Average bucketed distance")

    axes[2].bar(names, average_energy)
    axes[2].set_ylabel("Energy received (Wh)")
    axes[2].set_title("Average energy per match")

    fig.suptitle("P2P Mobile Energy Sharing: Simulation Diagnostics (v0.2)")
    plt.tight_layout()
    plt.savefig("p2p_energy_sharing_diagnostics_v0_2.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    simulate_p2p_energy_sharing()

