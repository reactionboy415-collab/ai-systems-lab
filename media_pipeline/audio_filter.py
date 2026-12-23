import subprocess

def stream_normalized_audio(src, batch_size=4096):
    """Wraps FFmpeg loudnorm filter for streamed audio batching."""
    cmd = [
        "ffmpeg", "-i", src, "-vn",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "s16le", "-ac", "1", "pipe:1"
    ]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        while True:
            batch = process.stdout.read(batch_size)
            if not batch: break
            yield batch
    finally:
        process.terminate()
        process.wait()
