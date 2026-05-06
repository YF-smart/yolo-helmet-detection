"""可视化工具"""
import os, cv2, numpy as np
import matplotlib
import matplotlib.font_manager
matplotlib.font_manager.fontManager.addfont('C:/Windows/Fonts/msyh.ttc')
matplotlib.rcParams['font.sans-serif'] = ['Microsoft YaHei']
matplotlib.rcParams['axes.unicode_minus'] = False
import matplotlib.pyplot as plt
import matplotlib.patches as patches


def plot_detection_result(img_path, detections, class_names, save_path):
    """在图片上绘制检测框和类别标签"""
    img = cv2.imread(img_path)
    if img is None: return
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    h, w = img.shape[:2]

    fig, ax = plt.subplots(figsize=(12, 9))
    ax.imshow(img)
    colors = {'helmet': '#4CAF50', 'vest': '#FF9800', 'head': '#2196F3',
              'person': '#9C27B0'}

    for det in detections:
        x1, y1, x2, y2, conf, cls_id = det
        cn = class_names.get(int(cls_id), f'cls_{int(cls_id)}')
        color = colors.get(cn, '#E53935')
        rect = patches.Rectangle((x1, y1), x2-x1, y2-y1, linewidth=2,
                                 edgecolor=color, facecolor='none')
        ax.add_patch(rect)
        ax.text(x1, y1-5, f'{cn} {conf:.2f}', fontsize=8,
                bbox=dict(boxstyle='round', facecolor=color, alpha=0.8), color='white')

    ax.axis('off')
    ax.set_title('安全穿戴检测结果', fontsize=14)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
