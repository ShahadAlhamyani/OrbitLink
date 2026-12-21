# Satellite Communication System Simulation

### Digital Signal Processing (DSP) & CCSDS Protocols

A Python-based educational satellite communication system simulation focused on space communication protocols, digital signal processing, software architecture, and systematic engineering verification.

The project explores different layers of satellite communication through two independently developed subsystems:

- **CCSDS Protocol Simulation:** Protocol-level communication between a ground station and a satellite.
- **Digital Signal Processing (DSP):** Signal generation, modulation, channel simulation, receiver processing, and digital data recovery.

Both subsystems are organized within a single modular repository.

## Table of Contents

- [Project Objectives](#project-objectives)
- [Project Status](#project-status)
- [System Architecture](#system-architecture)
- [Repository Structure](#repository-structure)
- [Standards & Technical References](#standards--technical-references)
- [CCSDS Protocol Simulation](#ccsds-protocol-simulation)
- [Digital Signal Processing](#digital-signal-processing)
- [Verification Plan](#verification-plan)
- [Verification Results](#verification-results)
- [Getting Started](#getting-started)
- [Known Limitations](#known-limitations)
- [Future Development](#future-development)
- [Project Scope](#project-scope)

---

## Project Objectives

- Understand satellite communication system architecture.
- Study and implement selected CCSDS protocol specifications.
- Implement binary packet and transfer frame processing.
- Develop protocol state machines based on documented specifications.
- Simulate closed-loop communication between a ground station and a satellite.
- Explore digital modulation, synchronization, and signal recovery.
- Develop modular and maintainable Python software.
- Apply structured engineering verification and regression testing.

## Project Status

| Component | Status |
|---|---|
| CCSDS Space Packet Processing | Implemented |
| TC/TM Transfer Frame Processing | Implemented |
| FOP-1 and FARM-1 | Implemented |
| COP-1 Closed Loop | Verified |
| Ground Station and Satellite Integration | Verified for selected scenarios |
| CCSDS Verification Plan | 104 documented test cases |
| DSP Main Pipeline | Verified |
| Digital Data Recovery | Verified |
| CCSDS Package Restructuring | Completed |
| DSP Package Restructuring | Completed |
| CCSDS–DSP Integration | Not Implemented |
| V1.0.0 Release | In Preparation |

## System Architecture

The system is divided into two major subsystems representing different layers of satellite communication.

```mermaid
flowchart TD
    SYS[Satellite Communication System Simulation]

    SYS --> CCSDS[CCSDS Protocol Simulation]
    SYS --> DSP[Digital Signal Processing]

    CCSDS --> GS[Ground Station]
    CCSDS --> SAT[Satellite]

    GS <-->|Simulated Communication Interface| SAT

    DSP --> TX[Transmitter]
    TX --> CH[Channel Simulator]
    CH --> RX[Receiver]
    RX --> AN[Data Recovery and Analysis]
```

The CCSDS subsystem operates at the protocol level, while the DSP subsystem operates at the signal-processing level.

Both subsystems currently operate independently. A unified end-to-end protocol and signal-processing pipeline has not yet been implemented.

## Repository Structure

```text
DSP_Pipeline/
│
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
├── docs/
│   └── CCSDS_Verification_Plan.pdf
│
└── README.md
```

The repository follows a modular software architecture that separates components according to their engineering responsibilities.

---

## Standards & Technical References

The CCSDS subsystem was developed using selected specifications and procedures defined in the Consultative Committee for Space Data Systems (CCSDS) Blue Books.

These documents served as the technical foundation for binary data structures, protocol behavior, state machines, and communication procedures.

### CCSDS Blue Books

| Standard | Document | Implementation Scope |
|---|---|---|
| CCSDS 133.0-B | Space Packet Protocol | Primary Header, APID, Sequence Flags, Sequence Count, Packet Length, and selected sending-end procedures |
| CCSDS 132.0-B | TM Space Data Link Protocol | TM Transfer Frame Primary Header, VCID, First Header Pointer, and frame processing |
| CCSDS 232.0-B | TC Space Data Link Protocol | TC Transfer Frame Primary Header and CLCW structure |
| CCSDS 232.1-B | Communications Operation Procedure-1 (COP-1) | FOP-1 and FARM-1 state machines, events, actions, and communication procedures |

### Standards-Based Development

The implementation process involved:

1. Studying the relevant CCSDS specifications.
2. Identifying protocol requirements and binary field structures.
3. Translating selected requirements into Python logic.
4. Designing state machines, events, and actions.
5. Defining test procedures and expected results.
6. Verifying individual components.
7. Integrating components into communication subsystems.
8. Testing end-to-end communication scenarios.

### Additional References and Deferred Scope

| Reference | Topic | Status |
|---|---|---|
| CCSDS 132.0-B | VCA Service / VCA SDU — Section 3.3.3 | Deferred |
| CCSDS 132.0-B | Pseudo-Randomization / Unrandomization — Section 4.1.4.6 | Deferred |
| CCSDS 714.0-B | SCPS Transport Protocol (SCPS-TP) | Outside current implementation |
| RFC 5050 | Bundle Protocol Specification | Outside current implementation |

Section references are retained from the project development documentation.

### Official Publications

- [Consultative Committee for Space Data Systems — CCSDS](https://ccsds.org/)
- [RFC 5050 — Bundle Protocol Specification](https://www.rfc-editor.org/rfc/rfc5050)

The project implements selected requirements from these references. Complete standards compliance is not claimed.

---

## CCSDS Protocol Simulation

The CCSDS subsystem simulates selected communication protocols and procedures between a ground station and a satellite.

It includes Telecommand (TC), Telemetry (TM), Space Packets, and Communications Operation Procedure-1 (COP-1).

### Package Architecture

| Package | Responsibility |
|---|---|
| integration | Ground Station, Satellite, and communication interface |
| cop1/fop | FOP-1 events, actions, states, queues, alerts, and dispatching |
| cop1/farm | FARM-1 state machine and TCBuffer |
| cop1/procedures | Higher, Lower, and Management Procedures |
| transfer_frames | TC/TM frame generation, processing, and FECF |
| synchronization | ASM detection and CADU extraction |
| space_packets | Space Packet processing and command/telemetry handling |
| config | APID databases and mission configuration |
| tests | Component and integration-related tests |
| run.py | Main execution entry point |

### Implemented Components

| Component | Description |
|---|---|
| Ground Station | Ground-side communication endpoint |
| Satellite | Space-side communication endpoint |
| Communication Interface | Simulated data exchange between endpoints |
| FOP-1 | Frame Operation Procedure-1 |
| FARM-1 | Frame Acceptance and Reporting Mechanism-1 |
| CLCW | Communications Link Control Word |
| Higher Procedures | FDU submission and service confirmation |
| Lower Procedures | TC frame transmission coordination |
| Management Procedures | COP-1 service management |
| TCBuffer | Temporary storage of accepted FDUs |
| TC Transfer Frames | Telecommand frame generation and processing |
| TM Transfer Frames | Telemetry frame generation and processing |
| FECF | Frame Error Control Field |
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

    TC --> INT[Simulated Communication Interface]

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

The Telecommand uplink transfers command data from the ground station to the satellite.

The verified AD transmission path includes:

1. AD Service initialization through Management Procedures.
2. FDU submission through Higher Procedures.
3. FOP-1 event and state processing.
4. TC Transfer Frame generation through Lower Procedures.
5. Frame transmission through the communication interface.
6. TC Transfer Frame decoding at the satellite.
7. FARM-1 frame acceptance.
8. FDU storage and release through TCBuffer.
9. Space Packet processing and telecommand handling.

Additional development tests cover BD transmission and BC control commands, including UNLOCK and SET V(R).

### TM Downlink

The Telemetry downlink transfers telemetry and communication status information from the satellite to the ground station.

The verified CLCW return path includes:

1. CLCW generation.
2. TM Transfer Frame generation.
3. CADU generation and transmission.
4. ASM detection.
5. CADU extraction.
6. TM Transfer Frame processing.
7. FECF validation.
8. CLCW extraction and delivery to FOP-1.
9. Positive confirmation of the transmitted FDU.

Additional development tests cover telemetry packet delivery and idle packet handling.

### COP-1 Protocol Logic

The implementation includes selected scenarios involving:

- FOP-1 and FARM-1 state machines.
- Event detection and action execution.
- State transitions.
- AD, BD, and BC communication procedures.
- Wait Queue and Sent Queue management.
- Sliding window processing.
- Sequence number management.
- Acknowledgment and retransmission logic.
- Transmission limits and timer-related events.
- CLCW generation and processing.
- Management directives.
- Lower Layer responses.
- Wait, Lockout, and Retransmit flags.

Together, the uplink and downlink paths demonstrate a verified COP-1 closed-loop AD communication scenario.

---

## Digital Signal Processing

The DSP subsystem simulates the signal-processing stages of a digital communication system, from input data transmission to receiver-side data recovery.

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

### Package Architecture

| Package | Responsibility |
|---|---|
| transmitter | Modulation and transmit pulse shaping |
| channel | Communication channel simulation |
| receiver | Receiver filtering and demodulation |
| synchronization | Carrier, clock, phase, and Doppler processing |
| equalization | Adaptive equalization |
| analysis | Signal analysis, data comparison, and reporting |
| utilities | Data reading, IQ generation, and execution tracing |
| data | Simulation input files |
| outputs | Reports, IQ data, and signal visualizations |
| tests | Isolated component tests |
| docs | Development notes and version history |
| top.py | Main execution entry point |

### Available Processing Components

| Category | Components |
|---|---|
| Transmitter | Modulator, GMSK Modulator, TX RRC Filter |
| Channel | Channel Simulator |
| Receiver | RX RRC Filter, Demodulator, GMSK Demodulator |
| Synchronization | Carrier Recovery, Clock Recovery, Phase Recovery, Doppler Correction |
| Equalization | Adaptive Equalizer |
| Analysis | IQ Analysis, Data Comparison, DSP Reporting |
| Utilities | Stream Reader, IQ Generation, Trace Logger |

The architecture describes the available processing components. It does not imply that every component is enabled or independently verified in the current execution path.

### Signal Analysis and Visualization

The project includes signal analysis artifacts generated during previous development stages.

#### Constellation Diagram

![Constellation Diagram](DSP/outputs/Constellation.png)

#### Eye Diagram

![Eye Diagram](DSP/outputs/Eye_Diagram.png)

#### Frequency Spectrum

![Frequency Spectrum](DSP/outputs/Spectrum.png)

#### Waterfall Diagram

![Waterfall Diagram](DSP/outputs/Waterfall.png)

### Additional Output Files

| File | Description |
|---|---|
| dsp_report.txt | DSP execution report |
| iq_output_final_result.txt | IQ output data |
| traced_iq_output.txt | Recorded IQ execution trace |

These files are available in the [DSP Outputs](DSP/outputs/) directory.

The existing visualization and IQ artifacts were preserved during package restructuring. The DSP report was updated during the latest regression test.

---

## Verification Plan

A structured verification plan was maintained throughout the development of the CCSDS subsystem.

The plan documents selected protocol requirements, binary structures, state transitions, communication procedures, and system integration scenarios.

### Verification Methodology

Each test case includes:

- Test ID.
- File Name.
- Class or Method.
- Test Objective.
- Test Procedure.
- Expected Results.
- Test Status.

Testing was conducted at multiple levels, including component-level verification, protocol state machine verification, subsystem integration, and end-to-end communication testing.

### Verification Summary

| Test Category | Test IDs | Test Cases | Recorded Status |
|---|---|---:|---|
| Space Packet Protocol | 1–3 | 3 | PASSED |
| TM Transfer Frames and Packet Processing | 4–22 | 19 | PASSED |
| FARM-1 State Machine and CLCW | 23–39 | 17 | PASSED |
| Satellite, CLCW and TCBuffer Integration | 40–47 | 8 | PASSED |
| FOP-1 Events and State Machine | 48–97 | 50 | PASSED |
| End-to-End TC Uplink | 98–101 | 4 | PASSED |
| End-to-End TM Downlink | 102–103 | 2 | PASSED |
| COP-1 Closed Loop | 104 | 1 | PASSED |
| **Total** | **1–104** | **104** | **PASSED** |

### Verification Coverage

The documented test cases cover selected scenarios involving:

**Space Packet Protocol**

- Primary Header parsing.
- APID and Sequence Count extraction.
- Packet length validation.
- Invalid and incomplete packets.

**TM Transfer Frames**

- Primary Header extraction.
- FECF validation.
- Virtual Channel frame loss detection.
- Counter rollover.
- Idle frame handling.
- Packet buffering.
- Packet segmentation and reassembly.

**FARM-1**

- Expected and unexpected AD frames.
- Positive and negative acceptance windows.
- Wait and Lockout states.
- BD frame processing.
- UNLOCK and SET V(R) control commands.
- Buffer availability and release.
- CLCW generation.
- Counter rollover.

**FOP-1**

- CLCW event processing.
- Positive confirmation.
- State transitions.
- Wait Queue and Sent Queue management.
- Retransmission scenarios.
- Transmission limits.
- Timer expiration events.
- AD Service initialization, termination, suspension, and resumption.
- Management directives.
- Lower Layer responses.

**System Integration**

- AD and BD Telecommand uplink.
- BC UNLOCK and SET V(R) commands.
- TM downlink.
- CADU transmission and reception.
- Telemetry packet delivery.
- CLCW processing.
- Complete COP-1 AD transmission and acknowledgment cycle.

### Full Verification Documentation

The complete verification plan includes detailed test procedures, expected results, recorded statuses, and CCSDS technical references.

[View CCSDS Standards & Verification Plan (PDF)](docs/CCSDS_Verification_Plan.pdf)

### Verification Status

The 104 test cases represent recorded verification results accumulated throughout development.

They do not represent 104 newly executed regression tests following package restructuring.

The latest regression verification successfully reran:

- COP-1 Closed Loop.
- Ground Station standalone test.
- DSP main execution pipeline.

The legacy FOP-1 standalone test requires adaptation to the updated Lower Procedures interface.

Test case 8 also contains a documented limitation concerning APID handling across different Virtual Channels.

---

## Verification Results

Both subsystems were independently tested following package restructuring.

### CCSDS — COP-1 Closed Loop

The integrated test successfully demonstrated the transmission and acknowledgment of an AD Transfer Frame.

| Verification Parameter | Result |
|---|---|
| AD Service Initialization | PASSED |
| FDU Submission | PASSED |
| TC Frame Generation | PASSED |
| TC Frame Transmission | PASSED |
| FARM-1 Frame Acceptance | PASSED |
| TCBuffer Processing | PASSED |
| Telecommand Processing | PASSED |
| TM Frame and CADU Transmission | PASSED |
| ASM Detection | PASSED |
| FECF Validation | PASSED |
| CLCW Reception | PASSED |
| FOP-1 Positive Confirmation | PASSED |

#### Execution Trace

```text
[Management] Initiate AD Service
[FOP] Event: E23
[Higher] Transfer Request | AD
[FOP] Event: E19
[Lower] Transmit AD | N(S): 0
[Satellite] TC Frame Received
[FARM] Event: E1
[FARM] TC Frame Accepted
[TCBuffer] FDU stored successfully
[TCBuffer] FDU released
[Lower] Response | AD_Accept
[FOP] Event: E41
[FARM] Event: E11
[Satellite] Transmit TM
[GroundStation] CADU Received
[ASM] Detected
[FECF] Validation Passed
[GroundStation] CLCW Received
[FOP] Event: E2
[Higher] Positive Confirm
```

The trace above summarizes the verified execution path.

#### Final COP-1 Variables

| Variable | Final Value |
|---|---|
| V(S) | 1 |
| V(R) | 1 |
| NN(R) | 1 |
| Sent Queue | Empty |
| AD_Out_Flag | Ready |
| FOP State | S1 |
| Received CLCW | 0x01000001 |
| TM FECF | 0x1054 |

```text
[TEST] COP-1 Closed Loop PASSED
```

### CCSDS — Ground Station Standalone Test

The Ground Station test successfully generated and decoded an AD Transfer Frame.

| Parameter | Result |
|---|---|
| TC Frame | 00010009051122338f81 |
| Output Type | bytes |
| Total Length | 10 bytes |
| Frame Sequence Number | 5 |
| Spacecraft ID | 1 |
| VCID | 0 |
| Command Type | Type_AD |
| Valid Frame | True |
| FECF Match | True |

### DSP — Data Recovery

The DSP main pipeline successfully recovered the original digital input without errors in the tested scenario.

#### Original Data

```text
AA AA AA AA 0C 1A C0 2F 00 07
```

#### Recovered Data

```text
AA AA AA AA 0C 1A C0 2F 00 07
```

#### Verification Results

| Parameter | Result |
|---|---|
| Original Data Length | 10 bytes |
| Recovered Data Length | 10 bytes |
| Compared Bits | 80 |
| Matching Bits | 80 |
| Bit Errors | 0 |
| Observed BER | 0% |
| Clock Recovery Input | 160 |
| Clock Recovery Output | 40 |
| Estimated Carrier Frequency (logged value) | 119.70995 |
| Data Comparison | Identical |
| DSP Report Generation | PASSED |

```text
========== COMPARISON ==========

ORIGINAL DATA == RECOVERED DATA
VERSION 2 VERIFIED
```

The observed BER of 0% applies only to the executed 80-bit test and does not establish statistical communication performance across different channel conditions.

### Post-Restructuring Regression Summary

| Subsystem | Test | Status |
|---|---|---|
| CCSDS | COP-1 Closed Loop | PASSED |
| CCSDS | Ground Station Standalone | PASSED |
| CCSDS | Legacy FOP-1 Standalone | Deferred |
| DSP | Main Signal Processing Pipeline | PASSED |
| DSP | Original vs. Recovered Data | PASSED |
| DSP | Report Generation | PASSED |
| DSP | Isolated Component Tests | Not Rerun |
| DSP | Visualization Regeneration | Not Verified |

---

## Getting Started

### Requirements

- Python 3
- NumPy
- SciPy
- Matplotlib
- CommPy

The project was tested using an existing Python virtual environment.

Exact dependency versions and installation in a clean environment have not yet been verified.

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

DSP output files are stored in:

```text
DSP/outputs/
```

---

## Known Limitations

### CCSDS Protocol Simulation

| Limitation | Description |
|---|---|
| Standards Coverage | Selected CCSDS requirements are implemented. Full standards compliance has not been established. |
| COP-1 Coverage | The documented tests cover selected state transitions and communication scenarios, rather than exhaustive combinations of events and states. |
| Regression Coverage | All 104 historical test cases have not been rerun following package restructuring. |
| Legacy FOP-1 Test | The standalone test requires adaptation to the updated Lower Procedures interface, including the required send_tc_callback argument. |
| APID and VCID Handling | APID-based segment handling requires further review when identical APIDs occur across different Virtual Channels. |
| FARM-B Counter Verification | The historical internal counter rollover test does not independently establish correct transmitted CLCW counter behavior in every scenario. |
| VCA Service | VCA Service and VCA SDU processing remain deferred. |
| Randomization | Pseudo-randomization and unrandomization remain deferred. |
| Communication Interface | Communication is simulated through software interfaces rather than physical communication hardware. |

### Digital Signal Processing

| Limitation | Description |
|---|---|
| Performance Evaluation | The latest regression verifies successful recovery of a single 80-bit input sequence. |
| BER Evaluation | Statistical BER performance across different channel conditions has not been established. |
| Component Activation | The presence of DSP modules does not establish that every component is enabled in the current execution path. |
| Component Verification | Independent verification of every available processing component has not been established by the latest regression. |
| Isolated Tests | Isolated component tests were preserved but not rerun during the latest regression. |
| Signal Visualizations | Existing visualizations were preserved but not regenerated during the latest regression. |
| Physical Communication | The DSP subsystem is a software simulation rather than a verified physical RF communication link. |

### Overall System

- CCSDS and DSP currently operate independently.
- End-to-end integration between protocol processing and signal processing has not been implemented.
- Physical RF hardware, antennas, and operational satellite communication are outside the current implementation.
- Complete regression testing remains unverified.
- Clean-environment installation and reproducible dependency management require further verification.

---

## Future Development

Future development priorities will be finalized following the architecture review and CCSDS–DSP integration feasibility assessment.

Potential development areas include:

- CCSDS and DSP end-to-end integration.
- Extended protocol verification.
- Automated regression testing.
- Additional CCSDS protocol requirements.
- Statistical DSP performance evaluation.
- Reproducible dependency management.
- Further software architecture improvements.

These areas represent potential development directions rather than completed features or committed release requirements.

---

## Project Scope

This project is intended for educational and engineering simulation purposes.

Its primary focus is understanding satellite communication protocols, digital signal processing, software architecture, standards-based development, and systematic verification.

The implementation is not flight-qualified and is not intended to communicate with an operational satellite.

Successful verification of selected scenarios does not establish complete CCSDS standards compliance or operational communication system performance.
