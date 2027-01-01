import subprocess

class MediaProcessor:
    def apply_loudnorm(self, src: str, dst: str):
        """Applies EBU R128 normalization via FFmpeg subprocess."""
        cmd = [
            "ffmpeg", "-i", src, "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11", "-y", dst
        ]
        return subprocess.run(cmd, capture_output=True, check=True)

    def run_batch(self, tasks: list[dict]):
        """Executes a batch of normalization tasks sequentially."""
        results = []
        for task in tasks:
            proc = self.apply_loudnorm(task['in'], task['out'])
            results.append(proc.returncode)
        return results
