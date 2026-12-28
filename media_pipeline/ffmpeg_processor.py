import subprocess

def run_loudnorm_batch(input_file: str, output_file: str, frames: int = 500):
    """Apply EBU R128 loudnorm normalization to a specific frame batch."""
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-i", input_file,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-frames:v", str(frames), "-y", output_file
    ]
    proc = subprocess.run(command, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg error: {proc.stderr}")
    return proc.returncode

if __name__ == "__main__":
    # Example usage for processing a 500-frame normalized segment
    run_loudnorm_batch("input.mp4", "output_batch.mp4")
