import subprocess

def apply_loudnorm_filter(input_file: str, output_file: str):
    """Wrapper for FFmpeg loudnorm filter and batch processing."""
    command = [
        "ffmpeg", "-i", input_file,
        "-filter:a", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "48000", "-y", output_file
    ]
    try:
        process = subprocess.run(command, capture_output=True, check=True)
        return process.returncode == 0
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg error: {e.stderr.decode()}")
        return False

if __name__ == "__main__":
    apply_loudnorm_filter("segment_001.wav", "norm_001.wav")
