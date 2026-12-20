import subprocess

def process_media_stream(input_file: str, batch_size: int = 8):
    """Normalizes audio and yields batches of raw RGB frames via FFmpeg pipe."""
    cmd = [
        "ffmpeg", "-i", input_file,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)
    frame_bytes = 1920 * 1080 * 3
    while True:
        batch = [proc.stdout.read(frame_bytes) for _ in range(batch_size)]
        batch = [f for f in batch if f and len(f) == frame_bytes]
        if not batch:
            break
        yield batch
    proc.wait()
