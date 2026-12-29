import subprocess

def process_batch(input_files, output_dir):
    """Applies loudnorm filter to batches of media via subprocess."""
    base_cmd = ["ffmpeg", "-y", "-i"]
    filters = ["-af", "loudnorm=I=-16:TP=-1.5:LRA=11"]
    
    for i, path in enumerate(input_files):
        out = f"{output_dir}/norm_{i}.mp4"
        cmd = base_cmd + [path] + filters + [out]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            print(f"Failed {path}: {e.stderr.decode()}")

if __name__ == "__main__":
    process_batch(["input.mp4"], "./output")
