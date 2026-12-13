import subprocess

def process_batch(frames, input_sr=44100):
    cmd = [
        'ffmpeg', '-f', 'f32le', '-ar', str(input_sr), '-ac', '1', '-i', 'pipe:0',
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-f', 'f32le', 'pipe:1'
    ]
    process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    out, _ = process.communicate(input=frames)
    return out

def batch_frames(stream, batch_size=1024):
    batch = b""
    for frame in stream:
        batch += frame
        if len(batch) >= batch_size:
            yield process_batch(batch)
            batch = b""
