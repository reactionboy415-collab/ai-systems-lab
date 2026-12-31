import subprocess

def process_audio(input_path: str, output_path: str):
    """Apply EBU R128 loudnorm filter via FFmpeg subprocess."""
    cmd = ["ffmpeg", "-y", "-i", input_path, "-af", "loudnorm=I=-23:TP=-1:LRA=7", output_path]
    return subprocess.run(cmd, capture_output=True, check=True)

def get_frame_batches(frames: list, size: int):
    """Generator to yield fixed-size chunks of video frames."""
    for i in range(0, len(frames), size):
        yield frames[i : i + size]

if __name__ == "__main__":
    sample_frames = [f"frame_{i}.png" for i in range(100)]
    batches = list(get_frame_batches(sample_frames, 24))
    print(f"Generated {len(batches)} batches for processing.")
