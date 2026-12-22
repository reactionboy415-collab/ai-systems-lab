import subprocess

def process_media(input_path, output_path, batch_size=10):
    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-vf", f"scale=1280:-1,fps=30,tile={batch_size}x1",
        "-f", "mp4", output_path, "-y"
    ]
    try:
        with subprocess.Popen(cmd, stderr=subprocess.PIPE) as proc:
            _, stderr = proc.communicate()
            if proc.returncode != 0:
                raise RuntimeError(f"FFmpeg error: {stderr.decode()}")
        return True
    except Exception:
        return False
