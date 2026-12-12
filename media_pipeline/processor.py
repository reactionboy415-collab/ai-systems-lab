import subprocess

def normalize_audio(input_path: str, output_path: str):
    """Applies single-pass loudnorm filter via FFmpeg."""
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:a", "pcm_s16le", output_path, "-y"
    ]
    subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(frames: list, batch_size: int = 16):
    """Yields frames in chunks for optimized GPU/CPU processing."""
    for i in range(0, len(frames), batch_size):
        yield frames[i : i + batch_size]
