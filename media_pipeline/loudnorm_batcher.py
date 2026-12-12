import subprocess

def process_media(input_path, output_path, batch_size=32):
    """Wraps FFmpeg for loudnorm filtering and simulates frame batching."""
    # Execute FFmpeg subprocess for R128 normalization
    cmd = [
        'ffmpeg', '-i', input_path, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
        '-c:v', 'copy', output_path, '-y'
    ]
    subprocess.run(cmd, check=True, capture_output=True)

    # Batch frame generator for pipeline efficiency
    def frame_batches(total_frames):
        for i in range(0, total_frames, batch_size):
            yield list(range(i, min(i + batch_size, total_frames)))

    return frame_batches(1000)  # Simulated frame count
