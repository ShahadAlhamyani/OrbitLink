from pathlib import Path

DSP_ROOT = Path(__file__).resolve().parents[1]

import numpy as np


_report_started = False


def print_iq_report(
    stage_name,
    samples,
    sample_rate=20000,
    filename=str(DSP_ROOT / "outputs" / "dsp_report.txt")
):

    global _report_started

    
    # -------------------------------------------------
    # Start a new report on first call
    # -------------------------------------------------

    if not _report_started:

        with open(filename, "w") as file:

            file.write("=" * 70 + "\n")
            file.write("DSP STAGE REPORT\n")
            file.write("=" * 70 + "\n")
            file.write("\n")

            file.write(
                "Length       : Number of samples in this stage\n"
            )

            file.write(
                "Data Type    : Data type of the samples\n"
            )

            file.write(
                "Signal Type  : Type of signal represented\n"
            )

            file.write("-" * 70 + "\n")

            file.write(
                "I Range      : Minimum and maximum value of I\n"
            )

            file.write(
                "Q Range      : Minimum and maximum value of Q\n"
            )

            file.write(
                "Magnitude    : Signal amplitude calculated from I and Q\n"
            )

            file.write("-" * 70 + "\n")

            file.write(
                "I Mean       : Average value of the I component\n"
            )

            file.write(
                "Q Mean       : Average value of the Q component\n"
            )

            file.write(
                "I RMS        : Effective signal level of the I component\n"
            )

            file.write(
                "Q RMS        : Effective signal level of the Q component\n"
            )

            file.write("-" * 70 + "\n")

            file.write(
                "Phase Range  : Minimum and maximum signal phase\n"
            )

            file.write(
                "Phase Mean   : Average signal phase\n"
            )

            file.write(
                "Freq Range   : Minimum and maximum instantaneous frequency\n"
            )


            file.write("\n")

        _report_started = True

    # -------------------------------------------------
    # Convert input
    # -------------------------------------------------

    if isinstance(samples, bytes):

        data = samples
        samples_array = np.frombuffer(data, dtype=np.uint8)

    else:

        samples_array = np.asarray(samples)

    # -------------------------------------------------
    # Append stage
    # -------------------------------------------------

    with open(filename, "a") as file:

        file.write("=" * 70 + "\n")
        file.write(f"STAGE : {stage_name}\n")
        file.write("=" * 70 + "\n")

        file.write(f"Length       : {len(samples_array)}\n")
        file.write(f"Data Type    : {samples_array.dtype}\n")

        # -------------------------------------------------
        # Raw Bytes
        # -------------------------------------------------

        if isinstance(samples, bytes):

            file.write("Signal Type  : Raw Bytes\n")
            file.write(f"Hex          : {data.hex(' ')}\n")

        # -------------------------------------------------
        # Numeric
        # -------------------------------------------------

        elif np.issubdtype(samples_array.dtype, np.number):

            # =================================================
            # Complex IQ
            # =================================================

            if np.iscomplexobj(samples_array):

                I = samples_array.real
                Q = samples_array.imag
                magnitude = np.abs(samples_array)

                # -------------------------------------------------
                # Phase
                # -------------------------------------------------

                phase = np.angle(samples_array)

                # Remove phase wrapping
                unwrapped_phase = np.unwrap(phase)

                # -------------------------------------------------
                # Instantaneous Frequency
                # -------------------------------------------------

                if len(samples_array) > 1:

                    phase_difference = np.diff(
                        unwrapped_phase
                    )

                    frequency = (
                        phase_difference
                        * sample_rate
                        / (2 * np.pi)
                    )

                else:

                    frequency = np.array([])

                # -------------------------------------------------
                # IQ Information
                # -------------------------------------------------

                file.write("Signal Type  : Complex IQ\n")

                file.write("-" * 70 + "\n")

                file.write(
                    f"I Range      : "
                    f"{I.min():.6f} → {I.max():.6f}\n"
                )

                file.write(
                    f"Q Range      : "
                    f"{Q.min():.6f} → {Q.max():.6f}\n"
                )

                file.write(
                    f"Magnitude    : "
                    f"{magnitude.min():.6f} → "
                    f"{magnitude.max():.6f}\n"
                )

                file.write("-" * 70 + "\n")

                file.write(
                    f"I Mean       : "
                    f"{I.mean():.6f}\n"
                )

                file.write(
                    f"Q Mean       : "
                    f"{Q.mean():.6f}\n"
                )

                file.write(
                    f"I RMS        : "
                    f"{np.sqrt(np.mean(I ** 2)):.6f}\n"
                )

                file.write(
                    f"Q RMS        : "
                    f"{np.sqrt(np.mean(Q ** 2)):.6f}\n"
                )

                # -------------------------------------------------
                # Phase Information
                # -------------------------------------------------

                file.write("-" * 70 + "\n")

                file.write(
                    f"Phase Range  : "
                    f"{unwrapped_phase.min():.6f} → "
                    f"{unwrapped_phase.max():.6f} rad\n"
                )

                file.write(
                    f"Phase Mean   : "
                    f"{unwrapped_phase.mean():.6f} rad\n"
                )

                # -------------------------------------------------
                # Frequency Information
                # -------------------------------------------------

                if len(frequency) > 0:

                    file.write(
                        f"Freq Range   : "
                        f"{frequency.min():.6f} → "
                        f"{frequency.max():.6f} Hz\n"
                    )

                else:

                    file.write(
                        "Freq Range   : N/A\n"
                    )


            # =================================================
            # Real Data
            # =================================================

            else:

                file.write("Signal Type  : Real\n")

                file.write("-" * 70 + "\n")

                file.write(
                    f"Range        : "
                    f"{samples_array.min():.6f} → "
                    f"{samples_array.max():.6f}\n"
                )

                file.write(
                    f"Mean         : "
                    f"{samples_array.mean():.6f}\n"
                )

                file.write(
                    f"RMS          : "
                    f"{np.sqrt(np.mean(samples_array ** 2)):.6f}\n"
                )

        # =================================================
        # Demodulated Bits
        # =================================================

        elif samples_array.dtype.kind == "U":

            file.write(
                "Signal Type  : Demodulated Bits\n"
            )

            bit_string = "".join(
                samples_array.tolist()
            )

            if all(bit in "01" for bit in bit_string):

                file.write(
                    f"Bits         : {bit_string}\n"
                )

                # -------------------------------------------------
                # Convert bits to bytes
                # -------------------------------------------------

                if len(bit_string) % 8 == 0:

                    byte_values = [
                        int(
                            bit_string[i:i + 8],
                            2
                        )
                        for i in range(
                            0,
                            len(bit_string),
                            8
                        )
                    ]

                    hex_string = " ".join(
                        f"{value:02x}"
                        for value in byte_values
                    )

                    file.write(
                        f"Hex          : {hex_string}\n"
                    )

                else:

                    file.write(
                        "Hex          : Cannot convert - "
                        "bit length is not multiple of 8\n"
                    )

            else:

                file.write(
                    f"Values       : "
                    f"{samples_array[:20]}\n"
                )

        # =================================================
        # Unsupported
        # =================================================

        else:

            file.write(
                "Signal Type  : Unsupported\n"
            )

            file.write(
                f"First Values : "
                f"{samples_array[:10]}\n"
            )

        file.write("\n")