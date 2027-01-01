import subprocess

def apply_loudnorm(input_path: str, output_path: str):
    """Apply EBU R128 normalization via FFmpeg subprocess."""
    cmd = ["ffmpeg", "-i", input_path, "-af", "loudnorm=I=-16:TP=-1.5", output_path]
    subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(stream, batch_size: int = 16):
    """Yield batches of frames from an input generator."""
    batch = []
    for frame in stream:
        batch.append(frame)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch
