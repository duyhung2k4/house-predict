## Lộ trình học PyTorch (CV + NLP/LLM) — RTX 3060 6GB

Mục tiêu: sau lộ trình này bạn tự viết được model/training loop, hiểu batching + GPU + checkpoint, và fine-tune được model CV/NLP (LoRA với SLM/LLM nhỏ).

### Giai đoạn 0 — Setup + tư duy shape (1–2 ngày)
- **Cài môi trường**: Python, venv/conda, `torch`, `torchvision`.
- **Check GPU**: `torch.cuda.is_available()` và tên GPU.
- **Tensor basics**:
  - tạo tensor, `dtype`, `device`
  - `reshape/view`, `permute`, `contiguous`
  - `matmul`, broadcasting
- **Bài tập**: tự tạo `X (N,3)` và chạy qua `nn.Linear` để hiểu shape.

### Giai đoạn 1 — Autograd (2–4 ngày)
- **Gradient flow**: `requires_grad`, `.backward()`, `.grad`, `zero_grad()`
- **no_grad/detach**: khi inference, khi freeze một nhánh
- **Optimizer**: SGD vs Adam (khi nào dùng cái nào)
- **Bài tập**: linear regression bằng PyTorch (không dùng sklearn).

### Giai đoạn 2 — `nn.Module` + save/load (4–7 ngày)
- Viết model bằng class `nn.Module`, định nghĩa `forward`.
- Layer thường gặp:
  - `nn.Linear`, `nn.ReLU`, `nn.Dropout`, `nn.LayerNorm`
  - CV: `nn.Conv2d`, `nn.BatchNorm2d`
  - NLP: `nn.Embedding`
- **Checkpoint**:
  - `model.state_dict()` / `load_state_dict`
  - lưu kèm optimizer/epoch nếu train tiếp
- **Bài tập**: MLP 2-layer + ReLU (giống `train/main.py`).

### Giai đoạn 3 — Data pipeline + batching “đúng chuẩn” (1 tuần)
- **Dataset/DataLoader**:
  - `TensorDataset` → custom `Dataset`
  - `batch_size`, `shuffle`, `num_workers`
  - collate (khi data không cùng shape)
- **Training loop chuẩn**:
  - `model.train()` / `model.eval()`
  - metrics, logging loss
  - train/val split
- **Debug**:
  - “overfit 1 batch” để chắc chắn code đúng
  - check NaN/inf

### Giai đoạn 4 — GPU: AMP, OOM, accumulation (3–7 ngày, học dần)
- **Device management**: `.to("cuda")`, move data/model.
- **AMP (mixed precision)**: tăng tốc + giảm VRAM.
- **Gradient accumulation**: batch nhỏ nhưng “giả lập batch lớn”.
- **Clipping**: tránh exploding gradients.
- **Quy tắc nhanh cho VRAM 6GB**:
  - ưu tiên AMP
  - batch nhỏ + accumulation
  - model nhỏ/medium, tránh full fine-tune LLM lớn

### Track A — Computer Vision (2–3 tuần)
- **Dữ liệu + augment**: `torchvision.transforms` (sau đó Albumentations nếu cần).
- **Bài 1**: CIFAR-10 classification (ResNet18).
- **Bài 2**: fine-tune model có sẵn (transfer learning).
- **Bài 3 (nâng cao)**: segmentation/detection (chọn 1).
- **Thư viện**:
  - `torchvision` (bắt buộc)
  - `timm` (model zoo)

### Track B — NLP/SLM/LLM (2–4 tuần)
- **Transformer concepts** (mức dùng được):
  - attention, residual, layernorm, positional encoding
- **Tokenization**:
  - padding/truncation, attention mask
- **Hugging Face stack**:
  - `transformers`, `datasets`, `tokenizers`, `accelerate`
- **Bài 1**: fine-tune DistilBERT cho sentiment classification.
- **Bài 2**: NER (sequence labeling).
- **Bài 3 (LLM/SLM)**:
  - SFT với model nhỏ (100M–1B)
  - dùng **LoRA/PEFT** (rất hợp 6GB VRAM)

### Track C — Fine-tune “đúng nghĩa” (1 tuần)
- Load checkpoint → train tiếp trên data mới.
- Freeze/unfreeze theo layer.
- Early stopping + chọn lr nhỏ hơn khi fine-tune.
- Lưu checkpoint theo version (để rollback).

### Đề xuất thứ tự học (tối ưu cho “tự train được”)
- Tuần 1: Giai đoạn 0–2 (Tensor → autograd → Module)
- Tuần 2: Giai đoạn 3 (DataLoader + training loop) + bắt đầu Track A (CV)
- Tuần 3: Track A tiếp + Giai đoạn 4 (AMP/OOM)
- Tuần 4+: Track B (HF) + LoRA/PEFT

### Checklist bạn “đã đủ base PyTorch”
- Tự viết được training loop có batching + eval.
- Save/load checkpoint được và train tiếp.
- Chạy được trên GPU + dùng AMP.
- Biết xử lý OOM bằng batch/accumulation/AMP.
