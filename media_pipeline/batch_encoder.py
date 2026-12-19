import subprocess

def batch_normalize_frames(frames_pattern: str, audio_path: str, out: str):
    """Combines batched image frames with normalized audio via subprocess."""
    ffmpeg_cmd = [
        "ffmpeg", "-y", "-i", frames_pattern,
        "-i", audio_path,
        "-filter_complex", "[1:a]loudnorm=I=-23:TP=-1.5:LRA=11[aout]",
        "-map", "0:v", "-map", "[aout]",
        "-c:v", "libx264", "-crf", "23", "-pix_fmt", "yuv420p", out
    ]
    try:
        process = subprocess.run(ffmpeg_cmd, check=True, capture_output=True)
        return process.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"Pipeline Error: {e.stderr.decode()}")
        return False
