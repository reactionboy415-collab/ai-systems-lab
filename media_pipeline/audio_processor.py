import subprocess
import os

def normalize_audio_batch(input_paths, output_dir):
    """Applies loudnorm filter to batches of audio files via FFmpeg."""
    os.makedirs(output_dir, exist_ok=True)
    for path in input_paths:
        cmd = [
            'ffmpeg', '-y', '-i', path,
            '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
            os.path.join(output_dir, os.path.basename(path))
        ]
        try:
            subprocess.run(cmd, check=True, capture_output=True)
        except subprocess.CalledProcessError as e:
            print(f"Error processing {path}: {e.stderr.decode()}")
