<div align="center">

# Deep Learning with Accelerated Computing

### Practical Skills & Laboratory Experiments

**Computer Vision · Deep Learning · GPU Computing · Model Deployment**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![CUDA](https://img.shields.io/badge/CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white)
![ONNX](https://img.shields.io/badge/ONNX-005CED?style=flat-square&logo=onnx&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Colab](https://img.shields.io/badge/Google_Colab-F9AB00?style=flat-square&logo=googlecolab&logoColor=white)

![Status](https://img.shields.io/badge/Practical_Learning-In_Progress-blue?style=flat-square)

**B.Tech — Computer Science and Information Technology**  
**Trimester 5 | Academic Year 2026–2027**

[Course Home](../README.md) · [Practical Index](#practical-index) · [Learning Workflow](#technical-learning-workflow) · [Project](../Project/README.md)

</div>

---

## Overview

This directory documents my hands-on learning in Deep Learning with Accelerated Computing (DLAC).

The practicals explore how deep learning systems are developed, evaluated, optimized and prepared for deployment. Starting with computer vision and object detection, the experiments gradually progress towards dataset engineering, model training, inference benchmarking and portable model representations.

Each experiment includes implementation notebooks, recorded execution outputs, technical observations and supporting evidence wherever available.

This is an ongoing academic learning portfolio. Practical work has progressed through Skill 10, and additional experiments will be documented as the course progresses.

## Practical Index

| Skill / Week | Practical | Implementation & Evidence |
| --- | --- | --- |
| Skill 1 | VisionPort — Object Detection | [Notebook](Skill-1/VISIONPORT%20EXPERIMENT-1.ipynb) · [Output](Skill-1/VisionPort_Detection_Output.jpg) |
| Skill 2 | VisionPort — End-to-End System Architecture | [Notebook](Skill-2/VISIONPORT%20EXPERIMENT%202.ipynb) · [Documentation](Skill-2/Outputs%20Documentation.docx) · [Images](Skill-2/Traffic%20Images/) |
| Skill 3 | Advanced Lifecycle Benchmark | [Notebook](Skill-3%20Task%20Advanced%20Lifecycle%20Benchmark.ipynb) |
| Skill 4 | VisionPort Git, PyTorch and CUDA Setup | [Notebook](Skill-4%20VisionPort%20Git%20PyTorch%20CUDA%20Setup.ipynb) |
| Week 5 | COCO Traffic Dataset Analysis | [Notebook](Week-5/Week-5%20COCO%20Traffic%20Analysis.ipynb) · [Dataset](Week-5/coco128.zip) |
| Skill 6 | Traffic Dataset Analysis and Annotation Validation | [Notebook](Skill-6%20Traffic%20Dataset%20Analysis%20and%20Annotation%20Validation.ipynb) |
| Skill 7 | Model Artefacts and Model Deployment Lifecycle | [Notebook](Skill%207%20Model%20Artefacts%20and%20Model%20Deployment%20Lifecycle.ipynb) |
| Skill 8 | Documentation not yet available | — |
| Skill 9 | Inference Benchmark | [Notebook](Skill%209%20Inference%20Benchmark.ipynb) |
| Skill 10 | Model Inference Wrapper and Output Tensor Shape Verification | [Notebook](Skill-10%20Inference%20Wrapper.ipynb) |
| Upcoming | Additional laboratory experiments | To be updated |

> Original skill and week numbering is retained. Results are based on saved notebook execution records.

## Technical Learning Workflow

```mermaid
flowchart TD
    A["Computer Vision & Object Detection"]
    B["API Integration & System Architecture"]
    C["Lifecycle Performance Analysis"]
    D["Git, PyTorch & CUDA Environment"]
    E["Dataset Exploration"]
    F["Annotation Quality Validation"]
    G["Model Training & Artefacts"]
    H["ONNX Export & Runtime"]
    I["Inference Benchmarking"]
    J["Inference Wrapper & Tensor Verification"]
    K["Upcoming Practical Experiments"]

    A --> B --> C --> D
    D --> E --> F --> G
    G --> H --> I --> J
    J -.-> K

    classDef vision fill:#164e63,stroke:#22d3ee,color:#ffffff
    classDef data fill:#365314,stroke:#84cc16,color:#ffffff
    classDef model fill:#1e3a8a,stroke:#60a5fa,color:#ffffff
    classDef deploy fill:#581c87,stroke:#c084fc,color:#ffffff
    classDef upcoming fill:#374151,stroke:#9ca3af,color:#ffffff

    class A,B,C,D vision
    class E,F data
    class G,H model
    class I,J deploy
    class K upcoming
```

## Practical Experiments

### Skill 1 — VisionPort Experiment 1

**Objective:** Understand the computer vision pipeline using a pretrained YOLOv8 object detection model.

**Implementation**

- Image acquisition and preprocessing.
- Pretrained YOLOv8 model loading.
- Object detection and classification.
- Confidence score and bounding box extraction.
- Detection result visualization.

**Recorded Results**

| Parameter | Result |
| --- | --- |
| Model | YOLOv8 |
| Objects detected | 31 |
| Bounding box generation | Successful |
| Output visualization | Successful |

<div align="center">

<img src="Skill-1/VisionPort_Detection_Output.jpg" alt="VisionPort object detection results" width="850">

*VisionPort — Recorded object detection output*

</div>

**Learning Outcome:** Understanding how an object detection model transforms an input image into class labels, confidence scores and spatial predictions.

[Explore Notebook](Skill-1/VISIONPORT%20EXPERIMENT-1.ipynb)

---

### Skill 2 — VisionPort Experiment 2

**Objective:** Explore the integration of a deep learning model into an end-to-end HTTP inference service.

```mermaid
flowchart LR
    A["Traffic Image"] --> B["HTTP POST"]
    B --> C["FastAPI"]
    C --> D["YOLOv8"]
    D --> E["JSON Response"]
    E --> F["Detection Results"]
```

**Implementation**

- Configure the model execution environment.
- Load a pretrained YOLOv8 model.
- Work with FastAPI health and prediction endpoints.
- Submit traffic images using HTTP requests.
- Process JSON responses and visualize detections.

**Recorded Results**

| Parameter | Result |
| --- | --- |
| Execution device | CPU |
| Objects detected | 9 |
| Reported inference time | 189.59 ms |
| HTTP prediction response | Successful |
| TensorRT | Not installed |
| Triton Server | Not running |

**Observation:** Port 8000 was already occupied during execution. A successful API response was recorded, although a fresh server startup was not established.

**Learning Outcome:** Understanding the relationship between model inference, API communication and application-level prediction results.

[Explore Notebook](Skill-2/VISIONPORT%20EXPERIMENT%202.ipynb) · [Output Documentation](Skill-2/Outputs%20Documentation.docx)

---

### Skill 3 — Advanced Lifecycle Benchmark

**Objective:** Explore component-level performance analysis within the VisionPort lifecycle.

**Implementation**

- Lifecycle component breakdown benchmarking.
- Performance visualization.
- Generation of a component-level benchmark graph.

**Recorded Results**

The saved notebook output reports successful generation of:

`visionport_lifecycle_breakdown.png`

The graphical output is available within the notebook. The execution count is not recorded.

**Learning Outcome:** Understanding the importance of measuring individual system components when analysing overall performance.

[Explore Notebook](Skill-3%20Task%20Advanced%20Lifecycle%20Benchmark.ipynb)

---

### Skill 4 — VisionPort Git, PyTorch and CUDA Setup

**Objective:** Establish a structured deep learning development environment and understand hardware-aware model execution.

**Implementation**

- VisionPort project initialization.
- Git commits, feature branching and merging.
- PyTorch installation and environment verification.
- CUDA availability detection and device selection.
- CNN implementation and execution.
- Model weight generation and performance measurement.

**Recorded Results**

| Parameter | Result |
| --- | --- |
| Model | VisionPortCNN |
| Input tensor | `(8, 3, 64, 64)` |
| Output tensor | `(8, 10)` |
| Model parameters | 5,418 |
| CPU average execution time | 21.2604 ms |
| CUDA availability | False |
| Model saving | Successful |

**Observation:** GPU benchmarking was skipped because CUDA was unavailable in the recorded environment.

**Learning Outcome:** Understanding reproducible development environments, version control, CNN execution and CPU/GPU device management.

[Explore Notebook](Skill-4%20VisionPort%20Git%20PyTorch%20CUDA%20Setup.ipynb)

---

### Week 5 — COCO Traffic Dataset Analysis

**Objective:** Understand dataset organization, object categories and bounding box annotations using COCO128.

**Implementation**

- Dataset extraction and exploration.
- Identification of traffic-related photographs.
- Object category frequency analysis.
- Normalized bounding box visualization.
- Annotation statistics and graphical analysis.

**Recorded Results**

| Metric | Value |
| --- | ---: |
| Total dataset images | 128 |
| Traffic images identified | 22 |
| Traffic categories | 7 |
| Traffic annotations | 90 |
| Average objects per traffic image | 4.09 |

**Traffic Object Distribution**

| Category | Count |
| --- | ---: |
| Car | 46 |
| Traffic light | 13 |
| Truck | 12 |
| Bus | 7 |
| Bicycle | 6 |
| Motorcycle | 5 |
| Stop sign | 1 |
| **Total** | **90** |

**Learning Outcome:** Understanding dataset composition, class distributions and normalized object detection annotations.

[Explore Notebook](Week-5/Week-5%20COCO%20Traffic%20Analysis.ipynb) · [Dataset](Week-5/coco128.zip)

---

### Skill 6 — Traffic Dataset Analysis and Annotation Validation

**Objective:** Evaluate dataset quality before using image annotations for deep learning workflows.

**Implementation**

- Image and annotation file inspection.
- Class frequency analysis.
- Image dimension analysis.
- Missing image-label pair detection.
- Bounding box boundary validation.
- Invalid annotation report generation.

**Recorded Results**

| Validation Metric | Result |
| --- | ---: |
| Images analysed | 128 |
| Label files | 128 |
| Annotated objects | 941 |
| Observed classes | 71 |
| Valid bounding boxes | 899 |
| Invalid bounding boxes | 42 |
| Images without corresponding labels | 2 |
| Labels without corresponding images | 2 |
| Malformed annotation lines | 0 |
| Empty annotation files | 0 |

Approximately **95.54%** of bounding boxes passed the implemented validation checks.

The notebook also generated an `invalid_annotations.csv` report identifying bounding boxes that exceeded image boundaries.

**Learning Outcome:** Understanding why dataset integrity, annotation consistency and data validation are essential before model training.

[Explore Notebook](Skill-6%20Traffic%20Dataset%20Analysis%20and%20Annotation%20Validation.ipynb)

---

### Skill 7 — Model Artefacts and Model Deployment Lifecycle

**Objective:** Understand how trained neural networks are saved, inspected and exported for inference.

```mermaid
flowchart LR
    A["Model Configuration"] --> B["PyTorch Training"]
    B --> C["Model Weights"]
    B --> D["Training Checkpoint"]
    C --> E["ONNX Export"]
    E --> F["Graph Validation"]
    F --> G["ONNX Runtime"]
```

**Implementation**

- Define and train a fully connected neural network.
- Save model configuration and state dictionary.
- Generate a training checkpoint.
- Export the trained model to ONNX.
- Inspect the ONNX computational graph.
- Validate the model and execute inference using ONNX Runtime.

**Model Configuration**

| Parameter | Value |
| --- | --- |
| Input features | 10 |
| Hidden neurons | 16 |
| Output features | 2 |
| Activation | ReLU |
| Learning rate | 0.01 |
| Training epochs | 5 |
| Execution device | CPU |

**Training Results**

| Epoch | Loss |
| --- | ---: |
| 1 | 0.6932 |
| 2 | 0.6738 |
| 3 | 0.6552 |
| 4 | 0.6369 |
| 5 | 0.6189 |

**Generated Model Artefacts**

| Artefact | Purpose | Recorded Status |
| --- | --- | --- |
| `model_config.json` | Model configuration | Generated |
| `model_weights.pth` | Trained parameters | Generated |
| `training_checkpoint.pth` | Training state | Generated |
| `model.onnx` | Portable model representation | Generated and validated |
| `model.engine` | TensorRT engine | Not generated |

**Observation:** ONNX export and runtime inference succeeded. The notebook recorded a legacy exporter deprecation warning.

**Learning Outcome:** Understanding the distinction between model configuration, trained weights, training checkpoints and deployment-compatible model formats.

[Explore Notebook](Skill%207%20Model%20Artefacts%20and%20Model%20Deployment%20Lifecycle.ipynb)

---

### Skill 9 — Inference Benchmark

**Objective:** Evaluate model inference performance using controlled benchmarking parameters.

**Implementation**

- Load the pretrained YOLOv8n model.
- Enable evaluation mode.
- Prepare COCO8 validation images.
- Configure fixed benchmarking parameters.
- Perform warm-up and repeated inference runs.
- Measure latency, throughput and detection quality.

**Benchmark Configuration**

| Parameter | Value |
| --- | --- |
| Model | YOLOv8n |
| Dataset | COCO8 |
| Validation images | 4 |
| Image size | 640 × 640 |
| Configured batch size | 16 |
| Warm-up runs | 5 |
| Repeated runs | 10 |
| Execution device | CPU |

**Recorded Results**

| Metric | Result |
| --- | ---: |
| Average latency | 470.199 ms/image |
| Average throughput | 2.518 images/sec |
| mAP@0.5 | 90.17% |
| mAP@0.5:0.95 | 63.6% |
| Precision | 62.1% |
| Recall | 83.3% |

**Observation:** These measurements were recorded on a CPU using four COCO8 validation images. They are experimental results rather than general model performance claims.

**Learning Outcome:** Understanding inference latency, throughput, warm-up behaviour, evaluation metrics and the importance of consistent benchmarking conditions.

[Explore Notebook](Skill%209%20Inference%20Benchmark.ipynb)

---

### Skill 10 — Model Inference Wrapper and Output Tensor Shape Verification

**Objective:** Prepare an export-compatible inference wrapper and verify model input and output tensor specifications.

**Implementation**

- Load the pretrained YOLOv8n model.
- Enable evaluation mode and disable gradients during inference.
- Prepare normalized RGB float32 image tensors.
- Implement a custom inference wrapper.
- Verify raw prediction tensor dimensions and data types.
- Test inference using representative traffic photographs.
- Export and validate the model in ONNX format.

```mermaid
flowchart TD
    A["Traffic Images"]
    B["Resize & Normalize"]
    C["Input Tensor: 4 × 3 × 640 × 640"]
    D["YOLOv8n Inference Wrapper"]
    E["Prediction Tensor: 4 × 84 × 8400"]
    F["ONNX Export"]
    G["Model Validation"]

    A --> B --> C --> D --> E
    D --> F --> G
```

**Inference Verification**

| Parameter | Result |
| --- | --- |
| Dataset images discovered | 280 |
| Representative images tested | 4 |
| Input tensor shape | `(4, 3, 640, 640)` |
| Output tensor shape | `(4, 84, 8400)` |
| Input and output datatype | float32 |
| Output gradient requirement | False |
| Tensor shape verification | Passed |

**ONNX Export Verification**

| Parameter | Result |
| --- | --- |
| Export file | `yolov8n.onnx` |
| Opset | 12 |
| Reported model size | 12.2 MB |
| Input name | `images` |
| Input dimensions | `[1, 3, 640, 640]` |
| Output name | `output0` |
| Output dimensions | `[1, 84, 8400]` |
| Model validation | Passed |

**Observation:** The dataset directory already existed during cloning. Subsequent inference and export operations succeeded. The PyTorch wrapper was tested with four images, while the exported ONNX model uses a fixed batch size of one.

**Learning Outcome:** Understanding inference wrappers, tensor contracts, model portability and deployment-compatible input/output specifications.

[Explore Notebook](Skill-10%20Inference%20Wrapper.ipynb)

---

## Technical Concepts Covered

| Domain | Concepts |
| --- | --- |
| Computer Vision | Image preprocessing, object detection, confidence scores, bounding boxes |
| Deep Learning | Neural networks, CNNs, pretrained models, training and inference |
| Dataset Engineering | COCO datasets, class distributions, annotation validation |
| Model Engineering | State dictionaries, checkpoints, model configuration |
| Model Deployment | ONNX export, computational graphs, ONNX Runtime |
| Performance Engineering | Latency, throughput, warm-up runs, benchmarking |
| GPU Computing | CUDA availability, device selection, CPU/GPU execution |
| API Integration | FastAPI, HTTP requests, JSON responses |
| Development Workflow | Git initialization, commits, branching and merging |

## Related Engineering Project

### CUDA Parallel Reduction Engine

A GPU-accelerated aggregation engine developed using CUDA, Numba, FastAPI and React.

The project explores parallel reduction, shared memory, CPU/GPU performance comparisons, dataset processing and interactive benchmark visualization.

**Recorded CUDA Notebook Results**

| Metric | Result |
| --- | --- |
| GPU | NVIDIA Tesla T4 |
| Largest tested dataset | 50 million float32 elements |
| Supported aggregation operations | Sum, Average, Minimum, Maximum |
| Combined computation speedup | 37.81× |
| Overall speedup including measured transfer | 1.68× |
| Block-count optimization improvement | 5.2% |

These results belong to the original CUDA notebook experiment, not the full-stack application's end-to-end performance.

[Explore Project](../Project/README.md) · [CUDA Implementation Notebook](../Project/cuda-aggregation-engine/colab/CUDA_Parallel_Reduction_Engine.ipynb)

## Learning References

- [PyTorch Documentation](https://docs.pytorch.org/)
- [NVIDIA CUDA Documentation](https://docs.nvidia.com/cuda/)
- [Ultralytics Documentation](https://docs.ultralytics.com/)
- [COCO Dataset](https://cocodataset.org/)
- [ONNX Documentation](https://onnx.ai/)
- [ONNX Runtime Documentation](https://onnxruntime.ai/docs/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Git Documentation](https://git-scm.com/doc)

## Learning Progress

Practical work is currently in progress, with experiments performed through Skill 10.

Additional laboratory exercises, implementations, observations and execution evidence will be added throughout the course.

The recorded results reflect the specific datasets, hardware configurations and execution environments used during each experiment.

---

<div align="center">

**Understand → Implement → Experiment → Validate → Document**

[DLAC Home](../README.md) · [Engineering Project](../Project/README.md) · [Trimester 5](../../README.md)

</div>