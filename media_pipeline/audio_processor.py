import subprocess

def process_media_batch(files: list[str], target_db: int = -16):
    """Applies EBU R128 normalization to a batch of media assets via FFmpeg."""
    filter_str = f"loudnorm=I={target_db}:TP=-1.5:LRA=11"
    for entry in files:
        args = [
            "ffmpeg", "-y", "-i", entry, "-af", filter_str,
            "-max_muxing_queue_size", "1024", "norm_" + entry
        ]
        try:
            subprocess.run(args, check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            print(f"Failed processing {entry}: {e.stderr.decode()}")

if __name__ == "__main__":
    process_media_batch(["input1.wav", "input2.mp4"])
