import subprocess

def normalize_audio(input_file: str, output_file: str):
    """Applies two-pass loudnorm filter via FFmpeg subprocess."""
    cmd = ["ffmpeg", "-i", input_file, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-y", output_file]
    return subprocess.run(cmd, capture_output=True, check=True)

def stream_frame_batches(iterator, batch_size: int = 16):
    """Groups raw frames into batches for vectorized processing."""
    batch = []
    for frame in iterator:
        batch.append(frame)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch
