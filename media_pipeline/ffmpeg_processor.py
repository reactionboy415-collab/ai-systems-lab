import subprocess

def run_media_pipeline(src, dest, batch=30):
    """Processes audio via loudnorm and batches frames via select filter."""
    cmd = [
        "ffmpeg", "-i", src,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-vf", f"select='not(mod(n,{batch}))'",
        "-vsync", "vfr", dest, "-y"
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, check=True)
        return res.stdout
    except subprocess.CalledProcessError as err:
        print(f"FFmpeg Error: {err.stderr.decode()}")
        raise

if __name__ == "__main__":
    run_media_pipeline("input.mp4", "output.mp4")
