import subprocess

def process_audio_batch(files, output_path, batch_size=5):
    """Normalize audio frames in batches using EBU R128 loudnorm filter."""
    for i in range(0, len(files), batch_size):
        batch = files[i : i + batch_size]
        for file_path in batch:
            cmd = [
                "ffmpeg", "-i", file_path, "-y",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                f"{output_path}/norm_{file_path}"
            ]
            subprocess.run(cmd, check=True, capture_output=True)

if __name__ == "__main__":
    frames = [f"frame_{i}.wav" for i in range(10)]
    process_audio_batch(frames, "./processed")
