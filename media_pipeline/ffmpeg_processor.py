import subprocess

def process_batch(input_path, output_path, batch_size=32):
    """Wraps FFmpeg to normalize audio levels and batch video frames."""
    cmd = [
        'ffmpeg', '-i', input_path,
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
        '-vf', f'select=not(mod(n,{batch_size}))',
        '-vsync', 'vfr',
        '-y', output_path
    ]
    return subprocess.run(cmd, check=True, capture_output=True)

if __name__ == "__main__":
    # Example usage: extract frames every 32 frames with loudnorm
    process_batch("input.mp4", "output_normalized.mp4")
