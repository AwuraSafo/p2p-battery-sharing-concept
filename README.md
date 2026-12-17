# Peer-to-Peer Mobile Energy Sharing Network (P2P-MESN)

**An Exploratory Python Simulation**

**Author:** Awura Ama Safo  
**Current Version:** 0.2  
**Project Status:** Early-stage concept and simulation

## 1. About the Project

Imagine running out of phone battery while travelling home, even though someone nearby has enough battery to share.

This is the problem behind the Peer-to-Peer Mobile Energy Sharing Network (P2P-MESN).

The idea is to develop a platform that connects people who need emergency phone charging with nearby individuals who are willing and able to share some of their battery power.

Rather than requiring everyone to carry a separate power bank, the proposed system would help people find nearby people with compatible charging devices.

I started this project to explore whether such a system could work, what would be required to make it practical, and what challenges might arise when people share energy with one another.

This repository contains Python simulations of the idea. It is not yet a functioning mobile application, and no actual electricity is transferred between devices.

## 2. What I Am Exploring

The project focuses on a few questions:

- Can people who need emergency charging be matched with nearby potential donors?
- How much energy can someone share without reducing their own phone battery below a safe level?
- How should the system account for charging compatibility?
- How can users agree to share energy without exposing unnecessary personal information?
- Could this approach eventually reduce people's dependence on individual backup power banks?

## 3. Development So Far

### Version 0.1 – Initial Simulation

**File:** `concept_simulation.py`

The first version explored basic matching between people with low phone battery levels and those with sufficient battery to share.

The simulation used three locations in Accra:

- Madina Zongo Junction
- Kwame Nkrumah Circle
- University of Ghana Balme Library

It introduced:
- Synthetic commuter populations.
- Battery-level thresholds for donors and recipients.
- A maximum matching distance of 100 metres.
- Location bucketing using a 50-metre grid.
- A minimum donor battery level and a safety reserve.
- An initial estimate of potential power-bank waste reduction.

The first version helped establish the basic matching idea and identify areas that needed improvement.

**Version 0.1 diagnostic chart:**

![Version 0.1 Diagnostic Chart](p2p_concept_diagnostics.png)

### Version 0.2 – Energy-Based Simulation

**File:** `concept_simulation_v0_2.py`

In the second version, I improved the way energy sharing is represented.

Instead of assuming that every successful match transfers a fixed percentage of battery, the simulation now estimates energy in watt-hours (Wh).

It also considers:
- Different simulated phone battery capacities.
- Whether a donor's device supports reverse charging.
- Whether a recipient's device can receive energy.
- Whether the devices are compatible.
- Whether the potential donor is willing to share.
- A minimum donor battery reserve of 50%.
- A recipient battery target of 20%.
- An assumed energy-transfer efficiency of 85%.

The simulation estimates how much energy donors provide, how much recipients receive and how much energy is lost during transfer.

#### Simulation Results

Using a fixed random seed of 42, the simulation produced the following results:

| Location | Matched requests | Match rate |
|---|---:|---:|
| Madina Zongo Junction | 10/19 | 52.6% |
| Kwame Nkrumah Circle | 7/26 | 26.9% |
| University of Ghana Balme Library | 4/10 | 40.0% |
| **Overall** | **21/55** | **38.2%** |

**Energy results:**

| Measurement | Result |
|---|---:|
| Energy drawn from donor phones | 44.59 Wh |
| Energy received by recipient phones | 37.90 Wh |
| Estimated transfer losses | 6.69 Wh |

These results come from simulated users and assumed device characteristics. They are not measurements from actual commuters.

**Version 0.2 diagnostic chart:**

![Version 0.2 Diagnostic Chart](p2p_energy_sharing_diagnostics_v0_2.png)
## 4. How the Simulation Works

The simulation creates a group of fictional commuters at the three selected locations.

Each commuter is assigned characteristics such as:
- Phone battery level.
- Approximate battery capacity.
- Arrival and departure times.
- Charging capabilities.
- Willingness to share energy.
- Approximate location.

The program then identifies people who need charging and searches for suitable donors nearby.

A potential donor must have enough battery to share energy while maintaining the minimum battery reserve.

When a match is made, the simulation estimates the energy transferred and updates the battery levels of both users.

## 5. Current Limitations

There are several things the current simulation does not yet account for.

1. **Physical charging:** Actual energy transfer would require compatible charging hardware, such as supported wired reverse charging or reverse wireless charging.
2. **Real-world data:** The commuter populations, battery levels and device characteristics are generated by the program.
3. **Charging efficiency:** The 85% efficiency figure is an assumption that needs further investigation and testing.
4. **Walking distances:** The simulation uses approximate distances based on grid-bucketed coordinates, not actual pedestrian routes.
5. **User consent:** Willingness to share is represented by a simulated condition. There is no actual request-and-accept interface yet.
6. **Device compatibility:** Charging compatibility is represented by simplified simulated indicators.
7. **Matching:** The current matching method is relatively basic and could be improved to handle more users and competing requests.

These are areas I intend to address as the project develops.

## 6. Future Development

There are several areas I would like to explore as the project develops.

- Improve the matching process so that it can handle multiple charging requests more effectively.
- Account for charging duration and the time available for users to meet.
- Explore how AI could help predict charging demand and improve donor-recipient matching.
- Examine ways to protect users' location information and ensure fair access to the system.
- Investigate the practical requirements for transferring energy between compatible mobile devices.

These are proposed areas of development. They have not yet been implemented.

The longer-term goal is to investigate whether a shared mobile charging system could be practical, accessible and safe for everyday users.

## 7. Questions for Further Research

Beyond the programming, the idea raises questions that will need further research:

- How can a platform connect strangers without unnecessarily exposing their locations?
- Who should be responsible if a device is damaged during a charging interaction?
- How can the system ensure that people with different phone models and financial circumstances have fair access?
- What should users know and agree to before sharing their battery power?
- Could this approach help reduce the purchase and disposal of individual backup power banks?

I am particularly interested in the relationship between technology, fundamental rights, accessibility and environmental sustainability.

## 8. Running the Simulation

### Requirements

- Python 3
- NumPy
- Matplotlib

### Clone the repository

```bash
git clone https://github.com/AwuraSafo/p2p-mobile-energy-sharing-network.git
cd p2p-mobile-energy-sharing-network
```

### Install the required libraries

```bash
pip install numpy matplotlib
```

### Run Version 0.1

```bash
python concept_simulation.py
```

### Run Version 0.2

```bash
python concept_simulation_v0_2.py
```

## 9. Author

**Awura Ama Safo**

Accra, Ghana

This is an independent project through which I am exploring the practical and research challenges of peer-to-peer mobile energy sharing.
