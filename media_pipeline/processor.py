import subprocess

def process_audio_batch(input_path: str, output_path: str, frames: list):
    """Wraps FFmpeg for loudnorm filtering and frame-based batching."""
    filter_cmd = "loudnorm=I=-16:TP=-1.5:LRA=11"
    cmd = [
        "ffmpeg", "-y", "-i", input_path,
        "-af", filter_cmd,
        "-f", "mp3", output_path
    ]
    # Batch processing logic: trigger only when threshold met
    if len(frames) >= 10:
        proc = subprocess.run(cmd, capture_output=True, check=True)
        return proc.returncode
    return None
