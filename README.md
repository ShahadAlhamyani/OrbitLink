# Satellite Communication System Simulationy

**Digital Signal Processing (DSP) & CCSDS Protocols**

A Python-based educational simulation of satellite communication systems, focusing on communication protocols, digital signal processing, software architecture, and system-level verification.

The project consists of two independently implemented subsystems maintained within a single repository:

- **CCSDS Protocol Simulation:** Protocol-level communication between a ground station and a satellite.
- **Digital Signal Processing:** Signal generation, modulation, channel simulation, receiver processing, and digital data recovery.

## Table of Contents

- [Project Status](#project-status)
- [System Architecture](#system-architecture)
- [Repository Structure](#repository-structure)
- [CCSDS Protocol Simulation](#ccsds-protocol-simulation)
- [Digital Signal Processing](#digital-signal-processing)
- [Verification Results](#verification-results)
- [Getting Started](#getting-started)
- [Known Limitations](#known-limitations)
- [Future Development](#future-development)

## Project Status

| Component | Status |
|---|---|
| CCSDS Protocol Simulation | Verified |
| COP-1 Closed Loop | Passed |
| DSP Pipeline | Verified |
| Digital Data Recovery | Passed |
| Package Restructuring | Completed |
| CCSDS–DSP Integration | Not Implemented |
| V1.0.0 Release | In Preparation |

## System Architecture

```mermaid
flowchart TD
    A[Satellite Communication System Simulation]
    A --> B[CCSDS Protocol Simulation]
    A --> C[Digital Signal Processing]
    B --> D[Ground Station]
    B --> E[Satellite]
    D <-->|Simulated Interface| E
    C --> F[Transmitter]
    F --> G[Channel Simulator]
    G --> H[Receiver]
    H --> I[Data Recovery and Analysis]
```

The CCSDS subsystem represents protocol-level communication, while the DSP subsystem represents signal-level communication.

Both subsystems currently operate independently. A unified end-to-end communication pipeline has not yet been implemented.

## Repository Structure

```text
DSP_Pipeline/
├── CCSDS/
│   ├── integration/
│   ├── cop1/
│   │   ├── fop/
│   │   ├── farm/
│   │   ├── procedures/
│   │   └── CLCW.py
│   ├── transfer_frames/
│   ├── synchronization/
│   ├── space_packets/
│   ├── config/
│   ├── tests/
│   └── run.py
│
├── DSP/
│   ├── transmitter/
│   ├── channel/
│   ├── receiver/
│   ├── synchronization/
│   ├── equalization/
│   ├── analysis/
│   ├── utilities/
│   ├── data/
│   ├── outputs/
│   ├── tests/
│   ├── docs/
│   └── top.py
│
└── README.md
```

The repository follows a modular architecture that separates components according to their engineering responsibilities.

## CCSDS Protocol Simulation

The CCSDS subsystem simulates selected space communication protocols, including Telecommand (TC), Telemetry (TM), Space Packets, and Communications Operation Procedure-1 (COP-1).

### Implemented Components

| Component | Description |
|---|---|
| Ground Station | Ground-side communication endpoint |
| Satellite | Space-side communication endpoint |
| Communication Interface | Simulated data exchange |
| FOP-1 | Frame Operation Procedure-1 |
| FARM-1 | Frame Acceptance and Reporting Mechanism-1 |
| CLCW | Communications Link Control Word |
| Higher Procedures | FDU submission and service confirmation |
| Lower Procedures | TC frame transmission coordination |
| Management Procedures | COP-1 service management |
| TCBuffer | Temporary storage of accepted FDUs |
| TC Transfer Frames | Telecommand frame generation and processing |
| TM Transfer Frames | Telemetry frame generation and processing |
| FECF | Frame error detection |
| ASM | Attached Sync Marker detection |
| CADU | Channel Access Data Unit processing |
| Space Packets | Packet generation, parsing, and handling |
| APID Configuration | Application and mission configuration |

### COP-1 Closed-Loop Architecture

```mermaid
flowchart TD
    subgraph GS[Ground Station - Uplink]
        M[Management Procedures] --> FOP[FOP-1]
        H[Higher Procedures] --> FOP
        FOP --> L[Lower Procedures]
        L --> TC[TC Transfer Frame]
    end

    TC --> INT[Communication Interface]

    subgraph SAT[Satellite]
        RX[TC Frame Processing] --> FARM[FARM-1]
        FARM --> BUF[TCBuffer]
        BUF --> SP[Space Packet Processing]
        SP --> CMD[Telecommand Handler]
        FARM --> CLCW[CLCW Generation]
        CLCW --> TM[TM Transfer Frame]
        TM --> CADU[CADU]
    end

    INT --> RX

    subgraph DL[Ground Station - Downlink]
        ASM[ASM Detection] --> EX[CADU Extraction]
        EX --> TMP[TM Frame Processing]
        TMP --> FECF[FECF Validation]
        FECF --> CL[CLCW Extraction]
    end

    CADU --> ASM
    CL --> FOP
    FOP --> CONF[Positive Confirmation]
```

### TC Uplink

The telecommand transmission path includes:

1. AD Service initialization.
2. FDU submission through Higher Procedures.
3. FOP-1 event and state processing.
4. TC Transfer Frame generation.
5. Frame transmission through the communication interface.
6. FARM-1 frame acceptance.
7. FDU storage and release through TCBuffer.
8. Space Packet processing and telecommand handling.

### TM Downlink

The telemetry return path includes:

1. CLCW generation.
2. TM Transfer Frame generation.
3. CADU transmission.
4. ASM detection and CADU extraction.
5. TM Transfer Frame processing.
6. FECF validation.
7. CLCW extraction.
8. FOP-1 processing and positive confirmation.

Together, these paths demonstrate the verified COP-1 closed-loop AD communication scenario.

## Digital Signal Processing

The DSP subsystem simulates the digital communication chain, from input data transmission to receiver-side data recovery.

### Signal Processing Architecture

```mermaid
flowchart TD
    DATA[Digital Input Data] --> TX[Transmitter]
    TX --> MOD[Modulation and Pulse Shaping]
    MOD --> CH[Channel Simulator]
    CH --> RX[Receiver Processing]
    RX --> DEMOD[Demodulation and Data Recovery]
    DEMOD --> OUT[Recovered Digital Data]
    OUT --> CMP[Comparison and Analysis]
    DATA --> CMP
```

### Implemented Components

| Category | Available Components |
|---|---|
| Transmitter | Modulator, GMSK Modulator, TX RRC Filter |
| Channel | Channel Simulator |
| Receiver | RX RRC Filter, Demodulator, GMSK Demodulator |
| Synchronization | Carrier Recovery, Clock Recovery, Phase Recovery, Doppler Correction |
| Equalization | Adaptive Equalizer |
| Analysis | IQ Analysis, Data Comparison, DSP Reporting |
| Utilities | Stream Reader, IQ Generation, Trace Logger |

The architecture represents the available processing components. It does not imply that every component is enabled or independently verified in the current execution path.

### Signal Analysis

The project includes signal visualization and analysis artifacts.

#### Constellation Diagram

![Constellation Diagram](DSP/outputs/Constellation.png)

#### Eye Diagram

![Eye Diagram](DSP/outputs/Eye_Diagram.png)

#### Frequency Spectrum

![Frequency Spectrum](DSP/outputs/Spectrum.png)

#### Waterfall Diagram

![Waterfall Diagram](DSP/outputs/Waterfall.png)

Additional output files are available in `DSP/outputs/`, including IQ data, execution traces, and DSP reports.

These visualizations are preserved results from previous simulation runs.

## Verification Results

Both subsystems were independently tested following package restructuring.

### CCSDS — COP-1 Closed Loop

The integrated test successfully demonstrated the transmission and acknowledgment of an AD Transfer Frame.

| Verification | Result |
|---|---|
| AD Service Initialization | Passed |
| TC Frame Transmission | Passed |
| FARM-1 Frame Acceptance | Passed |
| TCBuffer Processing | Passed |
| Telecommand Processing | Passed |
| CADU Reception | Passed |
| ASM Detection | Passed |
| FECF Validation | Passed |
| CLCW Processing | Passed |
| Positive Confirmation | Passed |

Final COP-1 variables:

```text
V(S): 1
V(R): 1
NN(R): 1
Sent Queue: [None, None, None, None]
AD_Out_Flag: Ready
FOP State: S1

[TEST] COP-1 Closed Loop PASSED
```

### CCSDS — Ground Station Test

The standalone Ground Station test successfully generated and decoded an AD Transfer Frame.

```text
TC Frame: 00010009051122338f81
Total Length: 10 bytes
Frame Sequence Number: 5
Command Type: Type_AD
FECF Match: True
```

### DSP — Data Recovery

The DSP pipeline successfully recovered the original digital input without errors in the tested scenario.

```text
Original Data:
AA AA AA AA 0C 1A C0 2F 00 07

Recovered Data:
AA AA AA AA 0C 1A C0 2F 00 07
```

| Parameter | Result |
|---|---|
| Original Data Length | 10 bytes |
| Recovered Data Length | 10 bytes |
| Compared Bits | 80 |
| Bit Errors | 0 |
| Observed BER | 0% |
| Clock Recovery Input | 160 |
| Clock Recovery Output | 40 |
| Estimated Carrier Frequency (logged value) | 119.70995 |
| Data Comparison | Identical |
| DSP Report Generation | Passed |

```text
ORIGINAL DATA == RECOVERED DATA
VERSION 2 VERIFIED
```

The observed BER applies only to the executed test and does not represent a statistical evaluation of communication performance.

## Getting Started

### Requirements

- Python 3
- NumPy
- SciPy
- Matplotlib
- CommPy

The simulations were tested using the existing Python virtual environment. Exact dependency versions and clean-environment installation have not yet been verified.

### Run CCSDS Simulation

From the repository root:

```bash
cd CCSDS
python3 run.py
```

Expected final result:

```text
[TEST] COP-1 Closed Loop PASSED
```

### Run Ground Station Test

From the `CCSDS/` directory:

```bash
python3 -m tests.ground_station_test
```

Expected result:

```text
FECF Match: True
```

### Run DSP Simulation

From the repository root, with the required Python environment activated:

```bash
cd DSP
python3 top.py
```

Expected final result:

```text
ORIGINAL DATA == RECOVERED DATA
VERSION 2 VERIFIED
```

## Known Limitations

### CCSDS

- The implementation covers selected CCSDS protocol behavior and does not establish full standards compliance.
- The verified COP-1 closed-loop scenario does not establish exhaustive coverage of all state transitions, retransmission scenarios, timeouts, recovery mechanisms, and queue boundary conditions.
- The legacy standalone FOP-1 test requires adaptation to the updated Lower Procedures interface.
- APID-based packet handling requires further review where APIDs are reused across Virtual Channels.
- Communication between the ground station and satellite is simulated through software interfaces.

### DSP

- The latest regression test verifies successful recovery of a single 80-bit input sequence.
- Statistical BER performance across different channel conditions has not been established.
- Independent verification and activation of every available DSP component have not been established by the latest main pipeline test.
- Existing signal visualizations were preserved but were not regenerated during the latest regression test.
- Isolated DSP tests were not rerun during the latest package restructuring verification.

### Overall System

- CCSDS and DSP currently operate independently.
- End-to-end integration between protocol processing and signal processing has not been implemented.
- Physical RF hardware, antennas, and operational satellite communication are outside the current implementation.
- Exhaustive regression testing and clean-environment installation remain unverified.

## Future Development

Future development priorities will be defined following the architecture review and CCSDS–DSP integration feasibility assessment.

## Project Scope

This project is intended for educational and engineering simulation purposes. It is not a flight-qualified implementation or a complete operational implementation of CCSDS standards.
