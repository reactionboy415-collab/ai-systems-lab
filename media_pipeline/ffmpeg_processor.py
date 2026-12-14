import subprocess

def apply_loudnorm(src: str, dst: str):
    """Normalize audio to EBU R128 standard via FFmpeg."""
    cmd = ["ffmpeg", "-i", src, "-af", "loudnorm=I=-16", dst, "-y"]
    subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(gen, size=10):
    """Batches incoming frames to optimize GPU/inference ingestion."""
    batch = []
    for item in gen:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch: yield batch
