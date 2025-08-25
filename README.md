_# Valorant Kill & Death Highlight Extractor

This project automatically extracts highlight clips from Valorant
gameplay videos using **YOLOv5 object detection**.\
The model used is **best.pt trained on a custom Valorant dataset**.

## Features

-   Detects **Kill** and **Death** events in gameplay footage
-   Automatically **cuts highlight clips** when kills are detected
-   Ignores kills that happen after a death (to keep highlights clean)
-   Outputs merged highlight intervals as final clips
- 
## Limitations
- Cannot run in real time.
- Only extracts highlights from multiple videos, not combined into one.



## How it works

1.  **Object Detection** → YOLOv5 with custom model (`best.pt`)
2.  **Event Filtering** → Only valid Kill events before Death are kept
3.  **Highlight Extraction** → Video segments are cut and merged

## Demo

*![Demo](Enter.gif)*

## Installation

``` bash
git clone https://github.com/PeaIsPea/Valorant-Highlight-Extractor.git
cd Valorant-Highlight-Extractor
pip install -r requirements.txt
```

## Usage

```
Put your video in input_video then run the src/main.py file. The result will be returned in output_videos/highlights
```


## Requirements

-   Python 3.10+
-   PyTorch
-   YOLOv5
-   OpenCV

## Model

This project uses **best.pt**, a YOLOv5 model trained on a **custom
Valorant dataset**.

------------------------------------------------------------------------_
