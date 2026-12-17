import subprocess

def normalize_audio_stream(input_file: str, output_file: str):
    """Applies loudnorm filter (I=-16, TP=-1.5) via FFmpeg subprocess."""
    command = [
        "ffmpeg", "-y", "-hide_banner", "-i", input_file,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-c:a", "pcm_s16le", "-f", "wav", output_file
    ]
    try:
        process = subprocess.run(command, check=True, capture_output=True, text=True)
        return process.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg normalization failed: {e.stderr}")
        return False

# Batching logic should iterate over input lists using this primitive.
