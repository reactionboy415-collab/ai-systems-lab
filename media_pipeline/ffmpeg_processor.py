import subprocess

def stream_batches(input_uri, batch_size=32, width=224, height=224):
    """Stream normalized audio and batched frames via FFmpeg pipe."""
    filters = "loudnorm=I=-16:TP=-1.5:LRA=11"
    cmd = [
        "ffmpeg", "-i", input_uri, "-af", filters,
        "-f", "image2pipe", "-pix_fmt", "rgb24", "-vcodec", "rawvideo", "-"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**8)
    stride = batch_size * width * height * 3
    try:
        while True:
            data = proc.stdout.read(stride)
            if not data: break
            yield data
    finally:
        proc.kill()
