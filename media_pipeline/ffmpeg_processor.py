import subprocess

def process_audio_loudness(input_path: str, output_path: str):
    """Apply EBU R128 normalization using FFmpeg subprocess."""
    cmd = ["ffmpeg", "-i", input_path, "-af", "loudnorm=I=-24:LRA=7:tp=-2", output_path]
    subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(frames: list, batch_size: int = 16):
    """Yield video frames in fixed-size batches for inference efficiency."""
    for i in range(0, len(frames), batch_size):
        yield frames[i : i + batch_size]

if __name__ == "__main__":
    # Demo of batching functionality
    sample_frames = list(range(100))
    for batch in batch_frames(sample_frames, batch_size=32):
        print(f"Processing batch of size: {len(batch)}")
