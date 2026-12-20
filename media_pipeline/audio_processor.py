import subprocess

def batch_normalize(input_paths: list[str], lufs: int = -16):
    """Process audio files in batches using FFmpeg loudnorm filter."""
    results = []
    for path in input_paths:
        cmd = [
            "ffmpeg", "-i", path,
            "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11",
            "-f", "wav", "pipe:1"
        ]
        proc = subprocess.run(cmd, capture_output=True, check=True)
        results.append(proc.stdout)
        if len(results) >= 5:  # Define batch size threshold
            yield results
            results = []
    if results:
        yield results
