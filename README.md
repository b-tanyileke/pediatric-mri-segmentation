# Pediatric brain tumor segmentation with multimodal MRI

**Does adding a fourth MRI sequence improve segmentation?** I trained two 3D nnU-Net models on BraTS-PEDs and compared their predictions against expert annotations. Adding native T1 increased mean whole-tumor Dice from **0.861 to 0.870**. The average across the four regions stayed at **0.583**.

## Tumor scores

Dice measures overlap between predicted and annotated voxels. A score of 1 means perfect overlap. Each row averages only subjects whose expert annotation contains that region.

| Region | Positive subjects | Four sequences | Three sequences |
|---|---:|---:|---:|
| Whole tumor (WT) | 52 | **0.870** | 0.861 |
| Tumor core (TC) | 52 | **0.850** | 0.841 |
| Enhancing tumor (ET) | 35 | **0.696** | 0.669 |
| Non-enhancing tumor (NET) | 52 | 0.777 | 0.776 |
| Cystic component (CC) | 18 | 0.427 | 0.427 |
| Edema (ED) | 9 | 0.433 | **0.459** |

The four-sequence model achieved higher mean whole-tumor overlap, but it missed edema entirely in two of nine positive cases. It also predicted edema in **14 of 43** subjects without annotated edema, compared with **13 of 43** for the three-sequence model. Reporting absent-region errors separately makes this trade-off visible.

## Experiment design

- I used the same 205 training and 52 validation subjects for both runs.
- The dataset with three modalities used contrast-enhanced T1, T2, and T2-FLAIR. The second experiment used all 4 modalities.
- Both runs used nnUNetPlans, 3d_fullres, and nnUNetTrainer_250epochs on cloud GPUs, and I evaluated the best checkpoint from each run.
- I averaged the four regional means equally for the macro score. WT and TC are composite masks and do not enter that average.
- The training environment used Python 3.12.3, PyTorch 2.8.0 with CUDA 12.8, nnU-Net 2.8.1, NumPy 2.1.2 and NiBabel 5.4.2.

## Check the comparison

Run `python compare.py` with Python 3.10+ to recompute the macro scores and absent-region counts from [aggregate results](results.csv). The script needs only the standard library. The underlying scans, predictions, and training workspace are currently private.

## Scope

These are development results from a single validation split. The small number of edema cases makes that estimate particularly uncertain. External validation would be needed to assess generalization.

