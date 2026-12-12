import subprocess

def process_audio_batch(input_paths, output_dir, target_db=-16.0):
    """Applies loudnorm filter to a batch of files using FFmpeg subprocess."""
    results = []
    for path in input_paths:
        cmd = [
            "ffmpeg", "-y", "-i", path,
            "-af", f"loudnorm=I={target_db}:TP=-1.5:LRA=11",
            "-ar", "48000", f"{output_dir}/{path.split('/')[-1]}"
        ]
        # Execute subprocess with error handling for the batch
        proc = subprocess.run(cmd, capture_output=True, check=True)
        results.append(proc.returncode)
    return results
