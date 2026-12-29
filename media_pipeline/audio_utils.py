import subprocess

def process_audio_batch(segments: list[str], target_db: int = -16):
    """Wrapper to apply loudnorm filter to a batch of files."""
    for path in segments:
        cmd = [
            "ffmpeg", "-i", path, "-y",
            "-af", f"loudnorm=I={target_db}:TP=-1.5",
            f"norm_{path}"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"FFmpeg failed: {result.stderr}")

if __name__ == "__main__":
    process_audio_batch(["audio1.wav", "audio2.wav"])
