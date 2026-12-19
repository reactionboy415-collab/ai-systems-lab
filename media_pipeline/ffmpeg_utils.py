import subprocess

def batch_process_loudnorm(tasks):
    """Processes a list of (input, output) audio frames/segments."""
    for input_file, output_file in tasks:
        cmd = [
            "ffmpeg", "-i", input_file, "-y",
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-f", "flac", output_file
        ]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            print(f"Error processing {input_file}: {e.stderr}")
            continue

# Usage: batch_process_loudnorm([('f1.wav', 'f1_norm.wav')])
