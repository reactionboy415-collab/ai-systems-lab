import subprocess

def process_audio_batch(io_pairs: list[tuple[str, str]]):
    """Wraps FFmpeg to apply EBU R128 normalization across file batches."""
    for i, (input_path, output_path) in enumerate(io_pairs):
        cmd = [
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
            "-i", input_path,
            "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
            "-f", "wav", output_path
        ]
        print(f"Processing frame-aligned batch segment: {i}")
        subprocess.run(cmd, check=True)

if __name__ == "__main__":
    # Example usage for a frame/audio segment batch workflow
    process_audio_batch([("chunk_01.wav", "norm_01.wav")])
