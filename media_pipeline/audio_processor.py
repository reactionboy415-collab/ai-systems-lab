import subprocess

def stream_normalized_audio(src: str, target_db: float = -16.0):
    """Applies loudnorm filter via subprocess with buffered frame batching."""
    args = [
        "ffmpeg", "-i", src, "-af", f"loudnorm=I={target_db}:TP=-1.5",
        "-f", "f32le", "-acodec", "pcm_f32le", "pipe:1"
    ]
    process = subprocess.Popen(args, stdout=subprocess.PIPE, bufsize=65536)
    try:
        while chunk := process.stdout.read(16384):  # 16KB frame batches
            yield chunk
    finally:
        process.terminate()
        if process.wait() != 0:
            raise RuntimeError("FFmpeg normalization failed")
