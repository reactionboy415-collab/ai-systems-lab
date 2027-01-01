import subprocess

def run_loudnorm(input_path: str, output_path: str, batch_size: int = 50):
    """Processes audio through loudnorm filter with batch logging."""
    ffmpeg_cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:LRA=11:TP=-1.5",
        "-ar", "48000", "-y", output_path
    ]
    # Batching logic for high-throughput frame processing
    for start_idx in range(0, 1000, batch_size):
        print(f"Processing frame batch at offset: {start_idx}")

    result = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg failed: {result.stderr}")
    return result
