import subprocess

def process_stream(input_path: str, batch_size: int = 32):
    """Runs FFmpeg with loudnorm filter and yields frame batches via stdout pipe."""
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "image2pipe", "-vcodec", "rawvideo", "-pix_fmt", "rgb24", "-"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)
    while True:
        # Assume 1080p RGB24 frame size for batch calculation
        batch = [proc.stdout.read(1920 * 1080 * 3) for _ in range(batch_size)]
        frames = [f for f in batch if f]
        if not frames:
            break
        yield frames
    proc.terminate()
