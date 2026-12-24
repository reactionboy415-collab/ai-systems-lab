import subprocess

def stream_normalized_batches(src: str, batch_size: int = 4096):
    """Applies loudnorm filter and yields batched audio frames."""
    cmd = [
        "ffmpeg", "-i", src, "-af", "loudnorm=I=-24:TP=-2:LRA=7",
        "-f", "s16le", "-ac", "1", "-ar", "48000", "pipe:1"
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as proc:
        while True:
            chunk = proc.stdout.read(batch_size)
            if not chunk:
                break
            yield chunk

if __name__ == "__main__":
    # Example: Consume 4KB normalized frames from source
    for frame in stream_normalized_batches("input.wav"):
        print(f"Processing batch: {len(frame)} bytes")
        break
