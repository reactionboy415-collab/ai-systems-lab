import subprocess

def apply_loudnorm(input_path, output_path):
    """Run EBU R128 normalization via FFmpeg subprocess."""
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "wav", output_path, "-y"
    ]
    return subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(frame_iter, batch_size=10):
    """Group raw frames into batches for vectorized processing."""
    batch = []
    for frame in frame_iter:
        batch.append(frame)
        if len(batch) == batch_size:
            yield batch
            batch = []
