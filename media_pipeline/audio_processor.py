import subprocess

def run_loudnorm(input_file: str, output_file: str):
    """Wraps FFmpeg subprocess for EBU R128 audio normalization."""
    cmd = [
        "ffmpeg", "-i", input_file, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "flac", output_file, "-y", "-loglevel", "error"
    ]
    return subprocess.run(cmd, check=True)

def batch_process_audio(file_paths: list[str], batch_size: int = 5):
    """Processes audio segments in defined batches to manage system load."""
    for i in range(0, len(file_paths), batch_size):
        batch = file_paths[i:i + batch_size]
        for file in batch:
            run_loudnorm(file, f"normalized_{file}")
