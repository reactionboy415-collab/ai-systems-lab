import subprocess

def process_media(input_path: str, output_path: str, batch_size: int = 5):
    """Run loudnorm audio filter and batch extract video frames."""
    filter_complex = "loudnorm=I=-16:TP=-1.5:LRA=11"
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", filter_complex,
        "-vf", f"fps=1/{batch_size}",
        "-f", "image2", "batch_%03d.jpg",
        "-y", output_path
    ]
    try:
        process = subprocess.run(cmd, check=True, capture_output=True, text=True)
        return process.stdout
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"FFmpeg pipeline error: {e.stderr}")
