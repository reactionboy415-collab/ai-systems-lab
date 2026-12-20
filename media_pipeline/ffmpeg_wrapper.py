import subprocess

def run_batch_pipeline(input_path: str, output_path: str, batch_step: int = 5):
    """Wraps FFmpeg to apply loudnorm filters and frame batching."""
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-vf", f"select='not(mod(n,{batch_step}))',setpts=N/FRAME_RATE/TB",
        "-c:v", "libx264", "-crf", "23",
        "-y", output_path
    ]
    try:
        process = subprocess.run(cmd, check=True, capture_output=True)
        return process.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg Error: {e.stderr.decode()}")
        return False
