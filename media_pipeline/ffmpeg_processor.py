import subprocess

def normalize_audio(src, dst):
    """Applies EBU R128 normalization via FFmpeg."""
    cmd = ["ffmpeg", "-i", src, "-af", "loudnorm", "-c:v", "copy", dst, "-y"]
    return subprocess.run(cmd, check=True)

def batch_frames(iterator, n=16):
    """Yields fixed-size chunks from a frame stream."""
    chunk = []
    for item in iterator:
        chunk.append(item)
        if len(chunk) == n:
            yield chunk
            chunk = []
    if chunk:
        yield chunk
