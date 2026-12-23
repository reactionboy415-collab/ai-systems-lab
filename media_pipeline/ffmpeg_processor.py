import subprocess

def run_normalization(input_path, output_path):
    """Applies EBU R128 normalization via loudnorm filter."""
    cmd = [
        'ffmpeg', '-i', input_path, 
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', 
        '-f', 'mp3', output_path, '-y'
    ]
    return subprocess.run(cmd, check=True, capture_output=True)

def frame_batcher(frames, batch_size=32):
    """Yields batches of frames for optimized stream processing."""
    for i in range(0, len(frames), batch_size):
        yield frames[i : i + batch_size]

# Example: list(frame_batcher(video_frames, 64))
