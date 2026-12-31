import subprocess

def apply_loudnorm_in_batches(src: str, dst: str, batch_count: int = 4):
    """Processes audio through loudnorm filter using frame-based batching."""
    filter_str = "loudnorm=I=-16:TP=-1.5:LRA=11"
    for i in range(batch_count):
        cmd = [
            "ffmpeg", "-hide_banner", "-i", src,
            "-af", filter_str, "-ss", str(i * 10),
            "-t", "10", "-y", f"{dst}_part_{i}.wav"
        ]
        subprocess.run(cmd, check=True, capture_output=True)

if __name__ == "__main__":
    apply_loudnorm_in_batches("input.mp4", "output")
