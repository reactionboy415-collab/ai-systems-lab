import subprocess

def process_audio_batch(input_files, target_db=-16):
    """Applies EBU R128 loudnorm filter to a batch of media files."""
    for file_path in input_files:
        cmd = [
            "ffmpeg", "-i", file_path,
            "-af", f"loudnorm=I={target_db}:TP=-1.5:LRA=11",
            "-f", "wav", "pipe:1"
        ]
        process = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
        )
        # Process frame batch via pipe
        yield process.stdout.read()
        process.wait()
