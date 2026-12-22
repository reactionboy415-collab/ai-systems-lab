import subprocess

def apply_loudnorm(src, dst):
    """Wrapper for FFmpeg loudnorm filter and output processing."""
    cmd = [
        "ffmpeg", "-i", src,
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-f", "mp4", dst
    ]
    return subprocess.run(cmd, check=True, capture_output=True)

def batch_frames(frame_list, n=30):
    """Yield successive n-sized chunks from frame_list for batching."""
    for i in range(0, len(frame_list), n):
        yield frame_list[i:i + n]

# Example: [f for f in batch_frames(raw_data, 10)]
