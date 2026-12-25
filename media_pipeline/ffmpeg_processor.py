import subprocess

def process_media(input_path, output_path, batch_size=32):
    """Wraps FFmpeg for audio normalization and frame extraction."""
    # Loudnorm filter: integrated loudness -24.0, true peak -2.0
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-24:TP=-2.0:LRA=7",
        "-f", "image2", "-vf", f"fps=1,scale=224:-1,tile={batch_size}x1",
        output_path
    ]
    proc = subprocess.Popen(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE)
    out, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"FFmpeg error: {err.decode()}")
    return f"Processed {input_path}"
