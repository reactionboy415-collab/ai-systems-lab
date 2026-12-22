import subprocess

def process_audio_batch(input_path, frame_size=1024):
    # FFmpeg command for EBU R128 loudness normalization via stdout
    cmd = [
        'ffmpeg', '-i', input_path, '-vn',
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11',
        '-f', 's16le', '-acodec', 'pcm_s16le', '-'
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, bufsize=10**6)

    def frame_generator(batch_size):
        while chunk := proc.stdout.read(batch_size * 2):
            yield chunk
        proc.stdout.close()
        proc.wait()

    return frame_generator(frame_size)
