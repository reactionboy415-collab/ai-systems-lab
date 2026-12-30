import subprocess

def process_audio_batch(input_files, target_lufs=-16.0):
    """Normalizes audio batches using FFmpeg loudnorm filter."""
    results = []
    # Chunk input files into batches of 5 for throughput control
    batches = [input_files[i:i + 5] for i in range(0, len(input_files), 5)]
    for batch in batches:
        for file in batch:
            cmd = [
                "ffmpeg", "-i", file, "-af", f"loudnorm=I={target_lufs}",
                "-f", "flac", "pipe:1"
            ]
            proc = subprocess.run(cmd, capture_output=True, check=True)
            results.append(proc.stdout)
    return results

if __name__ == "__main__":
    print("Audio processing pipeline ready.")
