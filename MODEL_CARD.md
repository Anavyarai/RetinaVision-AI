# Model Card — RetinaVision AI Classifier

## Overview

| | |
|---|---|
| **Task** | 5-class diabetic retinopathy severity classification |
| **Architecture** | ResNet152 (ImageNet-pretrained backbone, fine-tuned) |
| **Framework** | PyTorch / torchvision |
| **Input** | RGB retinal fundus image, resized to 224×224 |
| **Output** | Severity class (0–4) + softmax confidence + full probability vector |

## Classes

| Label | Class | Clinical meaning |
|---|---|---|
| 0 | No DR | No diabetic retinopathy detected |
| 1 | Mild | Mild non-proliferative DR |
| 2 | Moderate | Moderate non-proliferative DR |
| 3 | Severe | Severe non-proliferative DR |
| 4 | Proliferative DR | Proliferative DR — most advanced stage |

## Training Data

- **Source:** [APTOS 2019 Blindness Detection](https://www.kaggle.com/c/aptos2019-blindness-detection) (Kaggle / Asia Pacific Tele-Ophthalmology Society)
- Fundus photographs collected under varying imaging conditions (camera type, lighting), labeled by clinicians on a 0–4 severity scale.
- *(Fill in: number of training/validation images and class distribution once you have the final split — this matters a lot to reviewers since APTOS is known to be class-imbalanced toward "No DR" and "Moderate".)*

## Preprocessing

- Resize to 224×224
- Normalize using ImageNet mean/std: `mean=(0.485, 0.456, 0.406)`, `std=(0.229, 0.224, 0.225)`
- Training augmentation: random horizontal flip *(add any others you actually used, e.g. color jitter, rotation)*

## Training Setup

- Backbone: ResNet152, ImageNet-pretrained
- Classifier head: `Linear(2048→512) → ReLU → Linear(512→5) → LogSoftmax`
- Loss: Negative Log-Likelihood (`NLLLoss`)
- Optimizer: Adam
- Fine-tuning strategy: `layer2`, `layer3`, `layer4`, and `fc` unfrozen; earlier layers frozen
- LR schedule: StepLR (step_size=5, gamma=0.1)

## Evaluation

*(Fill in with your actual numbers before publishing — this section is the most-scrutinized part of the repo for a medical-ML project)*

| Metric | Value |
|---|---|
| Accuracy | To be evaluated |
| Quadratic Weighted Kappa | To be evaluated |
| Per-class precision/recall | — |

> Quadratic Weighted Kappa is the standard metric for this dataset/task (used in
> the original APTOS competition) since it accounts for the ordinal nature of
> severity grades — a "No DR → Proliferative DR" mistake is worse than
> "No DR → Mild".

## Known Limitations

- **Image quality sensitivity:** predictions may degrade on images with poor lighting, blur, or non-standard camera angles not well represented in training data.
- **Class imbalance:** APTOS skews toward "No DR" and "Moderate" — rarer classes (Severe, Proliferative) may be under-predicted or less reliable.
- **Softmax confidence is not calibrated uncertainty** — a high confidence score does not guarantee correctness. No uncertainty quantification (e.g. MC Dropout, ensembling) is currently implemented.
- **Not clinically validated** — this model has not been validated in a prospective clinical trial and is not FDA/CE cleared. It is a research/portfolio project only.
- **No explainability layer yet** — the model does not currently highlight which retinal regions drove its prediction (see Roadmap).

## Intended Use

Educational and portfolio demonstration of a medical image classification
pipeline. **Not intended for real clinical decision-making.**

## Roadmap

- [ ] Grad-CAM / saliency visualization for interpretability
- [ ] Uncertainty estimation (e.g. MC Dropout)
- [ ] Report full confusion matrix and per-class metrics
- [ ] Expand training data diversity across camera types/populations
