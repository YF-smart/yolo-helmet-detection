# 安全帽与反光衣穿戴检测

基于 YOLOv8 的工地/工厂安全穿戴检测系统，检测 helmet(安全帽)、vest(反光衣)、head(人头) 三类目标。

## 快速开始

```bash
pip install -r requirements.txt
python train.py
python eval.py
python inference.py path/to/image.jpg --save
```

## 数据集

Safety-Helmet-Wearing-Dataset (22,141 张)
- 训练集: 17,248 | 验证集: 2,438 | 测试集: 2,455
- 3 类: helmet(0), vest(1), head(2)
- YOLO txt 格式，直接可用

## 穿戴状态判断

通过 head 和 helmet 的数量对比判断是否佩戴安全帽:
- head > helmet → 有人未戴安全帽 → 告警
- 面试可讲: 这是简单的规则逻辑，实际产线会结合 ReID 做精确关联

## 技术栈

| 技术 | 用途 |
|------|------|
| ultralytics (YOLOv8) | 目标检测 |
| PyTorch | 底层框架 |
| OpenCV | 图像读写、结果可视化 |
