"""
全局配置 —— 安全帽与反光衣穿戴检测
数据集: Safety-Helmet-Wearing-Dataset (22,141张)
任务: 目标检测 (person/head/helmet/vest)
"""
import os

class Config:
    PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATASET_ROOT = r"E:\project_data\Safety-Helmet-Wearing-Dataset"

    OUTPUT_DIR = os.path.join(PROJECT_DIR, "outputs")
    WEIGHT_DIR = os.path.join(PROJECT_DIR, "weights")

    MODEL_NAME = "yolov8n"
    IMAGE_SIZE = 640
    NUM_CLASSES = 3  # helmet(0), vest(1), head(2)
    EPOCHS = 50
    BATCH_SIZE = 16
    LR = 0.01
    DEVICE = "cuda"
    NUM_WORKERS = 2

    CLASS_NAMES = {
        0: "helmet",   # 安全帽
        1: "vest",     # 反光衣
        2: "head",     # 人头 (用于判断是否佩戴安全帽)
    }

    CLASS_CN = {
        "helmet": "安全帽",
        "vest": "反光衣",
        "head": "人头",
    }

    CONF_THRESHOLD = 0.25
    IOU_THRESHOLD = 0.45


def get_config():
    return Config()
