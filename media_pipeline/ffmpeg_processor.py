import subprocess
from itertools import islice

def process_media(input_path, batch_size=30):
    """Wraps FFmpeg for EBU R128 normalization and frame batching."""
    f_str = "loudnorm=I=-16:TP=-1.5:LRA=11"
    cmd = ["ffmpeg", "-i", input_path, "-af", f_str, "-f", "rawvideo", "-"]

    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        while True:
            # Batch reads for optimized IO/inference throughput
            chunk = list(islice(proc.stdout, batch_size))
            if not chunk:
                break
            yield chunk

# Example usage: frames = list(process_media("input.mp4"))
