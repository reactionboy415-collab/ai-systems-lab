import subprocess

def process_media(src, dst, stream, n=32):
    # Apply EBU R128 loudnorm filter via subprocess wrapper
    cmd = ['ffmpeg', '-i', src, '-af', 'loudnorm=I=-16', '-y', dst]
    subprocess.run(cmd, check=True, capture_output=True)

    def batcher(data):
        batch = []
        for item in data:
            batch.append(item)
            if len(batch) == n:
                yield batch
                batch = []
        if batch: yield batch
    return batcher(stream)
