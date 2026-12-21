import subprocess

class FFmpegProcessor:
    def normalize_audio(self, input_file: str, output_file: str):
        """Apply EBU R128 loudnorm filter via subprocess."""
        cmd = ["ffmpeg", "-i", input_file, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", output_file]
        return subprocess.run(cmd, check=True, capture_output=True)

    def extract_batch_frames(self, input_file: str, output_pattern: str, interval: int = 10):
        """Extract every Nth frame using the select filter for efficiency."""
        cmd = [
            "ffmpeg", "-i", input_file, "-vf", f"select='not(mod(n,{interval}))'",
            "-vsync", "vfr", "-q:v", "2", output_pattern
        ]
        return subprocess.run(cmd, check=True, capture_output=True)
