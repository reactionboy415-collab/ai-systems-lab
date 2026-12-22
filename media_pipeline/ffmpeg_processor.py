import subprocess

def process_media(input_path: str, output_path: str, batch_size: int = 16):
    # Normalize audio levels and extract batched frames
    audio_filter = "loudnorm=I=-23:LRA=7:tp=-2"
    video_filter = f"select='not(mod(n,{batch_size}))'"

    cmd = [
        "ffmpeg", "-i", input_path,
        "-af", audio_filter,
        "-vf", video_filter,
        "-vsync", "vfr",
        output_path, "-y"
    ]
    return subprocess.run(cmd, check=True, capture_output=True)

# Usage: result = process_media("input.mp4", "output.mp4")
