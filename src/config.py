

# đường dẫn
INPUT_VIDEO = "../input_videos/videos.mp4"
OUTPUT_DIR = "../output_videos/highlights"
LOG_DIR = "output_videos/logs/"

# model
MODEL_PATH = "../models/best.pt"

# detection
CONF_THRESHOLD = 0.5

# highlight cut
PRE_TIME = 10
POST_TIME = 5
MERGE_WINDOW = 7 # nếu kill tiếp theo <7s thì gộp vào highlight
