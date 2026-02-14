# Tennis Serve Pose Analysis – AI-Based Coaching Assistant

Computer vision pipeline for analyzing tennis serves using pose estimation, temporal phase detection, and rule-based biomechanical feedback.

This system processes uploaded tennis serve videos and generates annotated feedback highlighting technical mistakes and improvement suggestions.

---

## Overview

The goal of this project is to provide automated coaching feedback for amateur tennis players without requiring constant access to a physical coach.

Users upload a video of their serve, and the system:

1. Detects human keypoints using pose estimation
2. Segments the serve into biomechanical phases
3. Evaluates posture and movement indicators
4. Generates textual feedback
5. Produces an annotated output video with highlighted corrections

The current prototype focuses specifically on tennis serve analysis.

---

## Computer Vision Pipeline

### 1) Pose Estimation

- YOLO for person detection
- AlphaPose for 2D keypoint extraction
- Frame-by-frame pose inference
- Output stored as structured JSON keypoints

---

### 2) Phase Detection

Each video frame is classified into one of the following serve phases:

- `start`
- `loading`
- `acceleration`
- `contact`
- `finish`

Temporal phase estimation enables phase-specific evaluation of biomechanical indicators.

---

### 3) Keypoint-Based Evaluation

For each phase:

- Relevant joint angles and body alignments are analyzed
- Rule-based checks determine performance correctness
- Errors are aggregated into structured feedback codes

If a performance indicator is satisfied in at least one frame within a phase, that phase is marked as successful.

---

### 4) Feedback & Annotation

The final output includes:

- Annotated video highlighting incorrect posture
- Textual coaching advice explaining:
  - What was correct
  - What can be improved
- JSON output for structured analysis

---

## Web Service & Cloud Integration

In addition to the vision pipeline, the system includes a web-based upload and processing workflow:

- Flask-based backend service
- Video upload endpoint
- AWS S3 integration for video storage
- S3 file listing and download via presigned URLs
- Local server interface for user interaction

This allows users to upload a serve video through a web interface and manage stored video files.

---

## My Contribution

This project was developed as a university team project.

My primary contributions included:

- Designing and implementing the Flask-based web service
- Integrating AWS S3 for video upload and retrieval
- Implementing cloud-based processing workflow
- Backend orchestration of the analysis pipeline
- Contributing to phase detection and keypoint evaluation logic

---

## Tech Stack

### Computer Vision
- Python
- PyTorch
- AlphaPose
- YOLO
- NumPy

### Backend & Cloud
- Flask
- AWS S3
- Python environment configuration

---

## Running the Project

1. Install dependencies:
```bash
pip install -r AlphaPose/requirements.txt
pip install -r PhaseDetection/requirements.txt
pip install flask boto3 python-dotenv requests
```

2. Download required pre-trained AlphaPose models and place them in:
```
AlphaPose/models/
```

3. Run pose estimation:
```bash
cd AlphaPose
python video_demo.py --video input/<video_name>.mp4 --outdir output --save_video --sp --vis_fast
```

4. Run phase estimation:
```bash
cd ../PhaseDetection
python main.py
```

5. Run feedback generation and annotation workflow inside `TennisCoach.ipynb`.

---

## Engineering Focus

This project demonstrates:

- Applied computer vision integration
- Temporal phase modeling
- Rule-based biomechanical analysis
- Video annotation pipelines
- Backend API development
- Cloud storage integration (AWS S3)

---

## Notes

This repository represents a cleaned portfolio version of a university team project.  
Pre-trained models and credentials are not included.
