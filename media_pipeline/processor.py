import subprocess

def apply_loudnorm(src: str, dst: str):
    """Normalize audio levels using FFmpeg loudnorm filter."""
    cmd = [
        "ffmpeg", "-i", src, "-af", "loudnorm=I=-24:LRA=7:tp=-2",
        "-c:a", "libopus", "-b:a", "128k", dst, "-y"
    ]
    return subprocess.run(cmd, check=True, capture_output=True)

def batch_sequence(items: list, size: int):
    """Yield chunks of frames for batched processing."""
    for i in range(0, len(items), size):
        yield items[i : i + size]

if __name__ == "__main__":
    print("Pipeline utility initialized.")
