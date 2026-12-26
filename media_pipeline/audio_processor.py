import subprocess

def process_audio_batch(files, target_lufs=-16):
    """Normalizes audio batch via FFmpeg loudnorm filter."""
    batch_results = []
    for input_path in files:
        args = [
            "ffmpeg", "-i", input_path,
            "-af", f"loudnorm=I={target_lufs}:TP=-1.5",
            "-f", "wav", "-"
        ]
        result = subprocess.run(
            args, capture_output=True, check=True
        )
        batch_results.append(result.stdout)
    return batch_results
