import subprocess

def stream_normalized_audio(input_file: str, chunk_size: int = 4096):
    """Streams audio chunks processed via FFmpeg loudnorm filter."""
    cmd = [
        'ffmpeg', '-i', input_file,
        '-af', 'loudnorm=I=-24:TP=-2:LRA=7',
        '-f', 's16le', '-acodec', 'pcm_s16le', 'pipe:1'
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        while True:
            batch = proc.stdout.read(chunk_size)
            if not batch:
                break
            yield batch
        if proc.wait() != 0:
            raise RuntimeError("FFmpeg processing failed")
