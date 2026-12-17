## Pet Pose Verification Control Flow

```mermaid
flowchart TD
    %% Styling and Palettes
    classDef inputStage fill:#E0F2FE,stroke:#0284C7,stroke-width:2px,color:#0369A1;
    classDef detectionStage fill:#FEF3C7,stroke:#D97706,stroke-width:2px,color:#92400E;
    classDef poseStage fill:#F3E8FF,stroke:#9333EA,stroke-width:2px,color:#6B21A8;
    classDef trackingStage fill:#DCFCE7,stroke:#16A34A,stroke-width:2px,color:#15803D;
    classDef decisionStage fill:#FFE4E6,stroke:#E11D48,stroke-width:2px,color:#9F1239;
    classDef actionStage fill:#CCFBF1,stroke:#0D9488,stroke-width:2px,color:#115E59;

    subgraph S1["1. Frame Ingestion & Vision Checks"]
        A["Arducam 1080p Stream (30 fps)"]:::inputStage --> B["Calibrate Lens & Check 10% Border Margin"]:::inputStage
        B --> C{"Pet Framed & Zone Valid?<br/>(0.8m - 1.4m)"}:::inputStage
    end

    subgraph S2["2. Global Pet Detection"]
        C -- "Yes" --> D["Global Pet Bounding Box & Flow"]:::detectionStage
        D --> E["Overall Pet Translation Vector"]:::detectionStage
    end

    subgraph S3["3. Body Part Separation"]
        E --> F["Animal Pose Model (Jetson Orin Nano)"]:::poseStage
        F --> G1["Head & Neck Node"]:::poseStage
        F --> G2["Torso & Haunches Node"]:::poseStage
        F --> G3["Forelimbs & Individual Paws"]:::poseStage
        F --> G4["Hindlimbs & Hocks"]:::poseStage
    end

    subgraph S4["4. Part-by-Part Motion Tracking"]
        G1 & G2 & G3 & G4 --> H["Kinematic Differential Engine (dx/dt, dθ/dt)"]:::trackingStage
        H --> I1["Forepaw Motion (Left vs Right Paw)"]:::trackingStage
        H --> I2["Torso Pitch & Spine Angle"]:::trackingStage
        H --> I3["Haunch Floor-Contact Stability"]:::trackingStage
    end

    subgraph S5["5. Classification & Verification Gating"]
        I1 & I2 & I3 --> J["Classify Pose: Sit, Down, Stand, Beg"]:::decisionStage
        J --> K{"Pose Stable & Held?<br/>(≥ 300 ms)"}:::decisionStage
        K -- "Yes" --> L{"Distance Interlock Clear?<br/>(ToF Array > 0.65m)"}:::decisionStage
        K -- "No / Blurring" --> M["Set State: UNKNOWN / Inhibit"]:::decisionStage
    end

    subgraph S6["6. Action & Hardware Trigger"]
        L -- "Clear" --> N["Send Valid Command via UART to ESP32"]:::actionStage
        L -- "Too Close (< 0.65m)" --> M
        N --> O["Spin Rollers & Open Staging Gate"]:::actionStage
    end

    C -- "No" --> M
```