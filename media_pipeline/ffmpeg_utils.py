import subprocess

def process_audio(input_path, output_path, sample_rate=48000):
    """Apply loudnorm filter and convert to FLAC via FFmpeg subprocess."""
    cmd = [
        "ffmpeg", "-i", input_path, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", str(sample_rate), output_path, "-y"
    ]
    subprocess.run(cmd, check=True, capture_output=True)

def get_frame_batches(frame_list, batch_size=64):
    """Yield chunks of frames to manage memory during batch processing."""
    for i in range(0, len(frame_list), batch_size):
        yield frame_list[i : i + batch_size]

if __name__ == "__main__":
    print("FFmpeg audio pipeline tools initialized.")
