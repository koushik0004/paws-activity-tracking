## OpenCV Pet Pose Classification Pipeline

```mermaid
flowchart TB
 subgraph STAGE_1["Stage 1: Frame Ingestion & Evaluation Mode"]
    direction TB
        FLAG{"Feature Flag:<br>EVAL_MODE == True?"}
        IN_FILE["Uploaded Video File (.mp4/.avi)<br><b>Tools:</b> OpenCV (cv2.VideoCapture)"]
        IN_STREAM["Live Camera (UVC/RTSP)<br><b>Tools:</b> OpenCV / v4l2"]
        FRAME["Normalized RGB Frame (1080p@30fps)<br><b>Tools:</b> NumPy"]
  end
 subgraph STAGE_2["Stage 2: Target Detection & Framing"]
    direction TB
        DET@{ label: "Object Detector (COCO Pretrained)<br><b>Packages:</b> ultralytics (YOLOv8n) / mediapipe<br><b>Target:</b> Class 'dog' (Fallback: 'person')" }
        MARGIN_CHECK{"Framing Margin &ge; 10%?"}
        CROP["Cropped Pet Region of Interest (ROI)<br><b>Tools:</b> NumPy Slicing"]
        DISCARD["Mark Flag: OUT_OF_BOUNDS"]
  end
 subgraph STAGE_3["Stage 3: Feature Extraction (Parallel Branches)"]
    direction TB
        POSE["Anatomical Pose Estimator<br><b>Packages:</b> MMPose (RTMPose) / YOLOv8-Pose<br><b>Output:</b> 2D Nodes (x, y, conf)"]
        PARTS["Body Part Separation<br>• Torso / Hips<br>• Forelimbs &amp; Front Paws<br>• Hindlimbs &amp; Rear Paws"]
        COLOR_DOM["Coat Color &amp; Appearance Profiler<br><b>Packages:</b> scikit-learn (KMeans) / OpenCV<br><b>Output:</b> Dominant HSV/RGB &amp; Hex Code"]
  end
 subgraph STAGE_4["Stage 4: Kinematics & Temporal Classification"]
    direction TB
        BUFFER["Frame Ring Buffer (10-15 Frames)<br><b>Packages:</b> collections.deque"]
        KINEMATICS["Kinematic Vector Engine<br>• Limb velocities (dx/dt, dy/dt)<br>• Torso pitch &amp; ground plane distance"]
        CLASSIFIER["Pose Logic &amp; Rule Engine<br>• Sitting / Standing / Down<br>• Left / Right Paw Movement"]
        HOLD_GATE{"Held Pose &ge; 300 ms?"}
  end
 subgraph STAGE_5["Stage 5: Standard Response Contract"]
    direction TB
        JSON_OUT["Structured Vision Payload<br><b>Packages:</b> Pydantic"]
        RENDER["Visual Debug Overlay<br><b>Packages:</b> OpenCV Drawing APIs"]
  end
    FLAG -- Yes (Bench Testing) --> IN_FILE
    IN_FILE --> FRAME
    FLAG -- No (Live Device) --> IN_STREAM
    IN_STREAM --> FRAME
    FRAME --> DET
    DET --> MARGIN_CHECK
    MARGIN_CHECK -- Pass --> CROP
    MARGIN_CHECK -- Fail --> DISCARD
    CROP --> POSE & COLOR_DOM
    POSE --> PARTS
    PARTS --> BUFFER
    BUFFER --> KINEMATICS
    KINEMATICS --> CLASSIFIER
    CLASSIFIER --> HOLD_GATE
    HOLD_GATE -- Verified --> JSON_OUT
    HOLD_GATE -- Unstable/Blur --> JSON_OUT
    COLOR_DOM --> JSON_OUT
    JSON_OUT --> RENDER
    STAGE_1 --> STAGE_2
    STAGE_2 --> STAGE_3
    STAGE_3 --> STAGE_4
    STAGE_4 --> STAGE_5

    DET@{ shape: rect}
     FLAG:::inputStyle
     IN_FILE:::inputStyle
     IN_STREAM:::inputStyle
     FRAME:::inputStyle
     DET:::detectStyle
     MARGIN_CHECK:::detectStyle
     CROP:::detectStyle
     DISCARD:::detectStyle
     POSE:::poseStyle
     PARTS:::poseStyle
     COLOR_DOM:::colorStyle
     BUFFER:::trackStyle
     KINEMATICS:::trackStyle
     CLASSIFIER:::trackStyle
     HOLD_GATE:::trackStyle
     JSON_OUT:::outputStyle
     RENDER:::outputStyle
    classDef inputStyle fill:#EFF6FF,stroke:#2563EB,stroke-width:2px,color:#1E3A8A
    classDef detectStyle fill:#FEF3C7,stroke:#D97706,stroke-width:2px,color:#78350F
    classDef poseStyle fill:#F3E8FF,stroke:#7C3AED,stroke-width:2px,color:#4C1D95
    classDef trackStyle fill:#DCFCE7,stroke:#16A34A,stroke-width:2px,color:#14532D
    classDef colorStyle fill:#FCE7F3,stroke:#DB2777,stroke-width:2px,color:#831843
    classDef outputStyle fill:#F1F5F9,stroke:#475569,stroke-width:2px,color:#0F172A
```