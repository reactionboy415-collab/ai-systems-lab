import subprocess

def process_audio_batch(input_file, output_file, frames=1000):
    """Applies loudnorm filter to audio frames via subprocess."""
    command = [
        "ffmpeg", "-i", input_file,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-frames:a", str(frames),
        "-y", output_file
    ]
    try:
        subprocess.run(command, check=True, capture_output=True)
        return {"status": "success", "output": output_file}
    except subprocess.CalledProcessError as e:
        return {"status": "error", "message": e.stderr.decode()}
