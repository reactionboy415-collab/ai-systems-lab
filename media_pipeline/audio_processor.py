import subprocess

def stream_normalized_audio(input_uri: str, chunk_size: int = 8192):
    """Applies loudnorm filter and yields batched raw audio frames."""
    cmd = [
        "ffmpeg", "-i", input_uri, "-vn",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "f32le", "-acodec", "pcm_f32le", "-"
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as proc:
        while True:
            batch = proc.stdout.read(chunk_size)
            if not batch:
                break
            yield batch
        if proc.wait() != 0:
            raise RuntimeError(f"FFmpeg failed with code {proc.returncode}")
