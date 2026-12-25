import subprocess

def process_media(input_path, output_path, batch_size=32):
    """Standardize audio levels and yield frame batch indices."""
    filter_chain = "loudnorm=I=-16:TP=-1.5:LRA=11"
    cmd = ["ffmpeg", "-i", input_path, "-af", filter_chain, "-y", output_path]
    subprocess.run(cmd, check=True, capture_output=True)

    # Yielding batches for downstream vision tasks
    total_frames = 960
    for i in range(0, total_frames, batch_size):
        yield list(range(i, min(i + batch_size, total_frames)))

if __name__ == "__main__":
    gen = process_media("src.mp4", "out.mp4")
    print(f"First batch: {next(gen)}")
