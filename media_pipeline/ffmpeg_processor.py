import subprocess

def process_audio_batch(segments: list[str], target_i: float = -24.0):
    """Applies loudnorm filter to a batch of audio segments via FFmpeg."""
    processed_outputs = []
    for segment in segments:
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error",
            "-i", segment, "-af", f"loudnorm=I={target_i}:LRA=7",
            "-f", "wav", "pipe:1"
        ]
        result = subprocess.run(cmd, capture_output=True, check=False)
        if result.returncode == 0:
            processed_outputs.append(result.stdout)
    return processed_outputs
