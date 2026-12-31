import subprocess

def get_normalized_frames(input_url: str, batch_size: int = 2048):
    """Yields batched audio frames normalized via EBU R128."""
    command = [
        'ffmpeg', '-i', input_url, '-vn',
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
        '-f', 'f32le', '-ac', '1', '-'
    ]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, bufsize=10**6)
    try:
        while True:
            buffer = process.stdout.read(batch_size)
            if not buffer:
                break
            yield buffer
    finally:
        process.kill()
