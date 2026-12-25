import subprocess

class FFmpegProcessor:
    def batch_loudnorm(self, input_paths, target_i=-16.0):
        """Apply loudnorm filter to a list of files for consistent LUFS."""
        for path in input_paths:
            cmd = [
                "ffmpeg", "-i", path, "-af",
                f"loudnorm=I={target_i}:TP=-1.5:LRA=11",
                "-ar", "48000", f"norm_{path}", "-y"
            ]
            subprocess.run(cmd, check=True, capture_output=True)

if __name__ == "__main__":
    processor = FFmpegProcessor()
    # Example: processor.batch_loudnorm(['clip1.wav', 'clip2.wav'])
    print("FFmpeg batch normalization utility initialized.")
