import subprocess

def process_audio_batch(input_paths, target_db=-16.0):
    """Wraps FFmpeg subprocess to apply loudnorm filters to batches."""
    processed_buffers = []
    for path in input_paths:
        args = [
            "ffmpeg", "-i", path,
            "-af", f"loudnorm=I={target_db}:TP=-1.5:LRA=11",
            "-f", "wav", "pipe:1"
        ]
        result = subprocess.run(args, capture_output=True, check=True)
        processed_buffers.append(result.stdout)

    return processed_buffers
