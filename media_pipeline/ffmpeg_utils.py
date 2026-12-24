import subprocess

def apply_loudnorm(input_path: str, output_path: str):
    """Executes FFmpeg loudnorm filter via subprocess for audio standardization."""
    cmd = ["ffmpeg", "-i", input_path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-y", output_path]
    return subprocess.run(cmd, check=True, capture_output=True)

def get_frame_batches(frames: list, size: int):
    """Yields list of frames in discrete batches for parallel or sequential tasks."""
    for i in range(0, len(frames), size):
        yield frames[i:i + size]

if __name__ == "__main__":
    sample_frames = [f"frame_{i:04d}.jpg" for i in range(50)]
    for batch in get_frame_batches(sample_frames, 10):
        print(f"Ready to process batch of {len(batch)} frames")
