import subprocess

def process_media(input_path, frames, target_lufs="-16"):
    """Wraps FFmpeg for loudnorm audio and batched frame piping."""
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-s", "1920x1080", "-pix_fmt", "rgb24",
        "-i", "-", "-i", input_path, "-filter_complex", f"[1:a]loudnorm=I={target_lufs}[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "output.mp4"
    ]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        # Process frames in chunks to optimize buffer throughput
        for i in range(0, len(frames), 10):
            batch = b"".join(frames[i:i+10])
            proc.stdin.write(batch)
        proc.stdin.close()
        return proc.wait()
