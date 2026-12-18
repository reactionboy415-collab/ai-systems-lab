import subprocess

def batch_normalize_audio(file_paths: list[str], target_loudness: float = -16.0):
    """Applies the EBU R128 loudnorm filter to a batch of files via FFmpeg."""
    processed_buffers = []
    filter_cfg = f"loudnorm=I={target_loudness}:LRA=11:TP=-1.5"

    for path in file_paths:
        cmd = [
            "ffmpeg", "-y", "-i", path,
            "-af", filter_cfg,
            "-ar", "48000", "-f", "wav", "-"
        ]
        # Execute subprocess and capture the normalized PCM stream
        with subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as proc:
            audio_data = proc.stdout.read()
            processed_buffers.append(audio_data)

    return processed_buffers
