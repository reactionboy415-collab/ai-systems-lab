import subprocess

def execute_ffmpeg_batch(src: str, dest: str, skip: int = 10):
    """Apply loudnorm audio filter and batch extract frames."""
    audio_args = [
        "ffmpeg", "-i", src, "-af", "loudnorm=I=-16:LRA=11",
        "-vn", "audio_norm.m4a", "-y"
    ]
    subprocess.run(audio_args, check=True)

    frame_args = [
        "ffmpeg", "-i", src, "-vf", f"select='not(mod(n,{skip}))'",
        "-vsync", "vfr", f"{dest}/f_%03d.png"
    ]
    return subprocess.run(frame_args, capture_output=True)
