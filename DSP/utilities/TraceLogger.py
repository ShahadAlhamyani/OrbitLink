from pathlib import Path

DSP_ROOT = Path(__file__).resolve().parents[1]

class TraceLogger:

    def print_samples(self, stage_name, parameters,
                      filename=str(DSP_ROOT / "outputs" / "traced_iq_output.txt")):

        with open(filename, "a") as f:

            f.write(f"\n{'=' * 60}\n")
            f.write(f"{stage_name}\n")
            f.write(f"{'=' * 60}\n")

            for i, sample in enumerate(parameters):

                f.write(f"\nSample {i}\n")

                if isinstance(sample, dict):
                    for key, value in sample.items():
                        f.write(f"{key:<15}: {value}\n")
                else:
                    f.write(f"{sample}\n")