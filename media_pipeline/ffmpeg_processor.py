import subprocess

def apply_loudnorm(input_path: str, output_path: str):
    """Applies EBU R128 normalization via FFmpeg subprocess."""
    cmd = ["ffmpeg", "-i", input_path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", output_path]
    subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(frame_gen, size: int = 30):
    """Batches incoming frame buffers for efficient processing."""
    batch = []
    for frame in frame_gen:
        batch.append(frame)
        if len(batch) == size:
            yield batch
            batch = []
    if batch: yield batch
