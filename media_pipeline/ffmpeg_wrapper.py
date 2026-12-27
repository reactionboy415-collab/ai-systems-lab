import subprocess

def process_media(input_path, output_path, batch_size=32):
    """Applies loudnorm filter and handles frame batching via FFmpeg wrapper."""
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "mp4", "-movflags", "+faststart",
        "-frames:v", str(batch_size),
        output_path, "-y"
    ]
    return subprocess.run(cmd, capture_output=True, check=True)

if __name__ == "__main__":
    # Example: normalize audio and limit frame extraction for batching
    process_media("input.mp4", "output_norm.mp4")
