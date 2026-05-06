"""推理脚本 —— 输入工地照片，输出穿戴检测结果"""
import os, sys, argparse
sys.path.insert(0, os.path.dirname(__file__))
from config import Config
import cv2

def main():
    parser = argparse.ArgumentParser(description='安全帽与反光衣穿戴检测')
    parser.add_argument('image', nargs='?', default=None, help='图片路径')
    parser.add_argument('--save', action='store_true', help='保存检测结果图')
    parser.add_argument('--conf', type=float, default=0.25, help='置信度阈值')
    args = parser.parse_args()
    cfg = Config()

    from ultralytics import YOLO
    mp = os.path.join(cfg.WEIGHT_DIR, 'best.pt')
    if not os.path.exists(mp):
        mp = os.path.join(cfg.OUTPUT_DIR, 'train', 'weights', 'best.pt')
    if not os.path.exists(mp):
        print("[ERROR] No model found"); return

    model = YOLO(mp)
    if args.image:
        paths = [args.image]
    else:
        p = input("图片路径: ").strip().strip('"')
        if not p: return
        paths = [p]

    for img_path in paths:
        if not os.path.exists(img_path):
            print(f"[ERROR] {img_path}"); continue
        print(f"\n 检测: {img_path}")
        results = model.predict(source=img_path, conf=args.conf, device=cfg.DEVICE, verbose=False)
        r = results[0]
        if r.boxes is None or len(r.boxes) == 0:
            print("  未检测到目标"); continue

        # 统计
        counts = {"helmet": 0, "vest": 0, "head": 0}
        for b in r.boxes:
            cid = int(b.cls[0])
            cn = cfg.CLASS_NAMES.get(cid, f'cls_{cid}')
            if cn in counts: counts[cn] += 1

        print(f"  安全帽: {counts['helmet']} | 反光衣: {counts['vest']} | 人头: {counts['head']}")
        # 穿戴状态判断
        if counts['head'] > counts['helmet']:
            print(f"  [警告] 有 {counts['head'] - counts['helmet']} 人未佩戴安全帽!")

        if args.save:
            od = os.path.join(cfg.OUTPUT_DIR, 'inference')
            os.makedirs(od, exist_ok=True)
            sp = os.path.join(od, f"{os.path.splitext(os.path.basename(img_path))[0]}_detected.jpg")
            cv2.imwrite(sp, r.plot())
            print(f"  结果已保存: {sp}")

if __name__ == "__main__":
    main()
