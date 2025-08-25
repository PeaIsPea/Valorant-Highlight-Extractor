
import os
from src import config
from src.utils import save_timestamps, merge_intervals, cut_highlights
from src.inference.detect_kill import detect_kills

def main():
    print("🚀 Start detect killfeed...")
    timestamps = detect_kills(
        config.INPUT_VIDEO,
        config.MODEL_PATH,
        config.CONF_THRESHOLD
    )

    log_path = os.path.join(config.LOG_DIR, "timestamps.json")
    save_timestamps(timestamps, log_path)
    print(f"✅ Saved timestamps to {log_path}")

    print("🔄 Merge highlight intervals...")
    intervals = merge_intervals(
        timestamps,
        config.PRE_TIME,
        config.POST_TIME,
        config.MERGE_WINDOW
    )
    print("Intervals:", intervals)

    print("✂️ Cut video highlight...")
    cut_highlights(config.INPUT_VIDEO, intervals, config.OUTPUT_DIR)
    print(f"🎉 Success! Highlight saved in {config.OUTPUT_DIR}")

if __name__ == "__main__":
    main()
