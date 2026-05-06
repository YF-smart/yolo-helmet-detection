"""模型评估脚本"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from config import Config

def main():
    cfg = Config()
    from ultralytics import YOLO

    mp = os.path.join(cfg.WEIGHT_DIR, 'best.pt')
    if not os.path.exists(mp):
        mp = os.path.join(cfg.OUTPUT_DIR, 'train', 'weights', 'best.pt')
    if not os.path.exists(mp):
        print("[ERROR] No model found"); return

    model = YOLO(mp)
    print(f"\n 模型: {mp}")

    yaml_path = os.path.join(cfg.OUTPUT_DIR, "dataset.yaml")
    if not os.path.exists(yaml_path):
        with open(yaml_path, 'w') as f:
            f.write(f"path: {cfg.DATASET_ROOT}\ntrain: images/train\nval: images/val\ntest: images/test\nnc: 3\nnames:\n  0: helmet\n  1: vest\n  2: head\n")

    for split in ['val', 'test']:
        print(f"\n--- {split} ---")
        r = model.val(data=yaml_path, split=split, imgsz=cfg.IMAGE_SIZE, device=cfg.DEVICE,
                      project=cfg.OUTPUT_DIR, name=f'eval_{split}_detail', exist_ok=True)
        if hasattr(r, 'box'):
            print(f"  mAP@50: {r.box.map50:.4f}  mAP@50-95: {r.box.map:.4f}")

if __name__ == "__main__":
    main()
