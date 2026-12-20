import subprocess

def stream_normalized_batches(input_file, frame_dim=(1920, 1080), batch_size=10):
    """Wraps FFmpeg to apply loudnorm and batch raw RGB frames."""
    args = [
        "ffmpeg", "-i", input_file,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"
    ]
    bytes_per_frame = frame_dim[0] * frame_dim[1] * 3
    with subprocess.Popen(args, stdout=subprocess.PIPE, bufsize=10**8) as proc:
        while True:
            chunk = proc.stdout.read(bytes_per_frame * batch_size)
            if not chunk:
                break
            yield chunk

# Usage: generator = stream_normalized_batches("video.mp4")
