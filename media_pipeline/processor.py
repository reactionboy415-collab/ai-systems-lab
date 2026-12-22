import subprocess, itertools

def normalize_and_batch(input_file, output_file, batch_size=32):
    """Wraps FFmpeg loudnorm filter and provides frame batching helper."""
    norm_cmd = ["ffmpeg", "-i", input_file, "-af", "loudnorm=I=-23:LRA=7", output_file, "-y"]
    
    def frame_iterator(frames):
        it = iter(frames)
        while (batch := list(itertools.islice(it, batch_size))):
            yield batch

    try:
        subprocess.run(norm_cmd, check=True, capture_output=True)
        return frame_iterator
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"FFmpeg failed: {e.stderr.decode()}") from e
