# src/utils.py
import os, json
import subprocess

from moviepy import VideoFileClip

def save_timestamps(timestamps, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(timestamps, f, indent=2)

def load_timestamps(path):
    with open(path, "r") as f:
        return json.load(f)

def merge_intervals(timestamps, pre, post, merge_window):
    """
    timestamps: [30, 35, 70, 120]
    return: [(20, 40), (60, 75), (110, 125)]
    """
    timestamps.sort()
    highlights = []
    start = timestamps[0] - pre
    end = timestamps[0] + post

    for i in range(1, len(timestamps)):
        if timestamps[i] - timestamps[i-1] <= merge_window:
            end = timestamps[i] + post
        else:
            highlights.append((max(0, start), end))
            start = timestamps[i] - pre
            end = timestamps[i] + post

    highlights.append((max(0, start), end))
    return highlights

def cut_highlights(video_path, intervals, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    for idx, (start, end) in enumerate(intervals, 1):
        out_path = os.path.join(output_dir, f"highlight_{idx}.mp4")

        cmd = [
            "ffmpeg",
            "-y",
            "-ss", str(start),
            "-to", str(end),
            "-i", video_path,
            "-c", "copy",
            out_path
        ]

        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)

    print(f"[OK] Đã cắt {len(intervals)} highlight vào folder {output_dir}")
