import subprocess

def process_stream(input_uri: str, output_uri: str, batch_size: int = 30):
    """Runs FFmpeg subprocess with loudnorm and batch frame selection."""
    command = [
        "ffmpeg", "-i", input_uri,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-vf", f"select='not(mod(n,{batch_size}))'",
        "-vsync", "vfr",
        "-y", output_uri
    ]
    try:
        subprocess.run(command, check=True, capture_output=True)
        return True
    except subprocess.CalledProcessError as err:
        print(f"Pipeline Error: {err.stderr.decode()}")
        return False
