import subprocess

def apply_loudnorm(input_path: str, output_path: str):
    """Normalize audio using EBU R128 standard via FFmpeg."""
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:v", "copy", output_path, "-y"
    ]
    return subprocess.run(cmd, check=True)

def get_frame_batches(frames: list, size: int = 10):
    """Yield successive n-sized batches from a frame sequence."""
    for i in range(0, len(frames), size):
        yield frames[i : i + size]
