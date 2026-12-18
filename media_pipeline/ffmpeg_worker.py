import subprocess

def stream_normalized_audio(input_file: str, chunk_size: int = 4096):
    """Wraps FFmpeg to apply loudnorm and yield batched audio frames."""
    cmd = [
        "ffmpeg", "-i", input_file, "-vn",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "s16le", "-ac", "1", "-ar", "16000", "pipe:1"
    ]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        while True:
            batch = process.stdout.read(chunk_size)
            if not batch: break
            yield batch
    finally:
        process.terminate()
        process.wait()
