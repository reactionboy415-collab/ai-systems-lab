import subprocess

def run_loudnorm_pipeline(input_file: str, output_pattern: str, batch_size: int = 50):
    """Executes R128 normalization and extracts batched frames via FFmpeg."""
    cmd = [
        "ffmpeg", "-y", "-i", input_file,
        "-af", "loudnorm=I=-24:LRA=7:TP=-2.0",
        "-vf", f"select='not(mod(n,{batch_size}))'",
        "-vsync", "vfr", output_pattern
    ]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    _, stderr = process.communicate()
    if process.returncode != 0:
        raise RuntimeError(f"FFmpeg failed: {stderr.decode()}")
    return True

if __name__ == "__main__":
    run_loudnorm_pipeline("input.mkv", "frames/out_%04d.jpg")
