import subprocess

def process_audio_batch(input_paths, target_lufs=-16.0):
    """Normalizes audio batches using FFmpeg loudnorm filters."""
    batch_size = 4
    for i in range(0, len(input_paths), batch_size):
        batch = input_paths[i:i + batch_size]
        for file_path in batch:
            args = [
                "ffmpeg", "-y", "-i", file_path,
                "-af", f"loudnorm=I={target_lufs}:LRA=11:TP=-1.5",
                "-ar", "44100", f"out_{file_path}"
            ]
            subprocess.run(args, check=True, capture_output=True)

if __name__ == "__main__":
    process_audio_batch(["clip1.wav", "clip2.wav"])
