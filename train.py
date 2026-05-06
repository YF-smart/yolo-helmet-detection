"""
训练主脚本 —— 安全帽与反光衣穿戴检测

用法: python train.py

数据已是 YOLO 格式，无需转换，直接训练。
"""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(__file__))
from config import Config


def main():
    cfg = Config()
    os.makedirs(cfg.OUTPUT_DIR, exist_ok=True)
    os.makedirs(cfg.WEIGHT_DIR, exist_ok=True)

    # 生成 dataset.yaml
    yaml_content = f"""path: {cfg.DATASET_ROOT}
train: images/train
val: images/val
test: images/test
nc: {cfg.NUM_CLASSES}
names:
  0: helmet
  1: vest
  2: head
"""
    yaml_path = os.path.join(cfg.OUTPUT_DIR, "dataset.yaml")
    with open(yaml_path, 'w') as f:
        f.write(yaml_content)

    print("\n" + "=" * 60)
    print(" 安全帽与反光衣穿戴检测 —— 训练")
    print("=" * 60)
    print(f" 模型: {cfg.MODEL_NAME} | 类别: {cfg.NUM_CLASSES}")
    print(f" 训练集: 17,248 张 | 验证集: 2,438 张 | 测试集: 2,455 张")

    try:
        from ultralytics import YOLO
    except ImportError:
        print("[ERROR] pip install ultralytics"); sys.exit(1)

    model = YOLO(f"{cfg.MODEL_NAME}.pt")

    model.train(
        data=yaml_path, epochs=cfg.EPOCHS, imgsz=cfg.IMAGE_SIZE,
        batch=cfg.BATCH_SIZE, lr0=cfg.LR, device=cfg.DEVICE,
        workers=cfg.NUM_WORKERS, patience=15,
        project=cfg.OUTPUT_DIR, name='train', exist_ok=True,
        save=True, save_period=10, pretrained=True, val=True,
    )

    # 复制最佳模型
    best_src = os.path.join(cfg.OUTPUT_DIR, 'train', 'weights', 'best.pt')
    if os.path.exists(best_src):
        shutil.copy(best_src, os.path.join(cfg.WEIGHT_DIR, 'best.pt'))
        print(f" [OK] best.pt saved")

    # 验证集评估
    model.val(data=yaml_path, split='val', imgsz=cfg.IMAGE_SIZE,
              device=cfg.DEVICE, project=cfg.OUTPUT_DIR, name='eval', exist_ok=True)

    # 测试集评估
    print("\n 测试集评估:")
    model.val(data=yaml_path, split='test', imgsz=cfg.IMAGE_SIZE,
              device=cfg.DEVICE, project=cfg.OUTPUT_DIR, name='eval_test', exist_ok=True)

    print(f"\n[DONE] 模型: {cfg.WEIGHT_DIR}/best.pt")


if __name__ == "__main__":
    main()
