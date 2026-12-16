import subprocess

def process_audio_batch(segments, target_db=-16.0):
    """Applies loudnorm normalization to a batch of audio files via FFmpeg."""
    for segment in segments:
        output_file = f"normalized_{segment}"
        cmd = [
            "ffmpeg", "-y", "-i", segment,
            "-af", f"loudnorm=I={target_db}:TP=-1.5:LRA=11",
            "-c:a", "pcm_s16le", output_file
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"Success: {segment} normalized to {output_file}")

if __name__ == "__main__":
    # Example: Batching local segment files for volume correction
    process_audio_batch(["chunk_001.wav", "chunk_002.wav"])
