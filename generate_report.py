"""生成项目知识讲解 PDF"""
import os, sys

try:
    from fpdf import FPDF
except ImportError:
    print("[ERROR] pip install fpdf2"); sys.exit(1)

def find_chinese_font():
    for d in ["C:/Windows/Fonts/", "/usr/share/fonts/"]:
        for f in ["msyh.ttc", "msyh.ttf", "simhei.ttf", "simsun.ttc"]:
            p = os.path.join(d, f)
            if os.path.exists(p): return p
    return None

class PDF(FPDF):
    def __init__(self, fp):
        super().__init__()
        self.add_font('CJK', '', fp)
        self.add_font('CJK', 'B', fp)
    def header(self):
        if self.page_no() == 1: return
        self.set_font('CJK', '', 9); self.set_text_color(128,128,128)
        self.cell(0, 8, '安全帽与反光衣穿戴检测 — 知识详解', align='C'); self.ln(12)
    def footer(self):
        if self.page_no() == 1: return
        self.set_y(-15); self.set_font('CJK', '', 8); self.set_text_color(128,128,128)
        self.cell(0, 10, f'- {self.page_no()} -', align='C')
    def title_page(self):
        self.add_page(); self.ln(50)
        self.set_font('CJK', 'B', 28); self.set_text_color(255, 152, 0)
        self.multi_cell(0, 15, '安全帽与反光衣\n穿戴检测系统', align='C'); self.ln(10)
        self.set_font('CJK', '', 16); self.set_text_color(100,100,100)
        self.cell(0, 12, '项目知识详解与面试指南', align='C'); self.ln(30)
        self.set_font('CJK', '', 12); self.set_text_color(80,80,80)
        self.cell(0, 10, '技术栈: YOLOv8 + PyTorch + OpenCV', align='C'); self.ln(10)
        self.cell(0, 10, '任务类型: 目标检测 / 工地安全监控', align='C'); self.ln(10)
        self.cell(0, 10, '数据集: Safety-Helmet-Wearing (22,141张/3类)', align='C'); self.ln(40)
        self.set_font('CJK', '', 10); self.set_text_color(150,150,150)
        self.cell(0, 10, '2026年5月', align='C')
    def s1(self, t):
        self.ln(5); self.set_font('CJK', 'B', 16); self.set_text_color(255,152,0)
        self.cell(0, 12, t); self.ln(14)
        self.set_draw_color(255,152,0); self.set_line_width(0.5)
        self.line(self.l_margin, self.get_y(), self.w-self.r_margin, self.get_y()); self.ln(5)
    def s2(self, t):
        self.ln(3); self.set_font('CJK', 'B', 13); self.set_text_color(60,60,60)
        self.cell(0, 10, t); self.ln(12)
    def body(self, t):
        self.set_font('CJK', '', 10); self.set_text_color(50,50,50)
        self.multi_cell(0, 6.5, t); self.ln(1)
    def bullet(self, t):
        self.set_font('CJK', '', 10); self.set_text_color(50,50,50)
        self.set_x(self.l_margin+5); self.cell(5, 6, '-')
        self.multi_cell(self.w-self.r_margin-self.l_margin-10, 6.5, t); self.ln(0.5)
    def hl(self, t):
        self.ln(2); self.set_fill_color(255,243,224); self.set_draw_color(255,152,0)
        self.set_font('CJK', 'B', 10); self.set_text_color(180,100,0)
        self.set_x(self.l_margin+3)
        self.multi_cell(self.w-self.r_margin-self.l_margin-6, 6.5, f'> {t}', fill=True); self.ln(3)
    def table(self, headers, rows):
        cw = self.w / len(headers)
        self.set_font('CJK', 'B', 9); self.set_fill_color(255,152,0); self.set_text_color(255,255,255)
        for h in headers: self.cell(cw, 8, h, border=1, fill=True, align='C')
        self.ln()
        self.set_font('CJK', '', 9)
        for ri, r in enumerate(rows):
            self.set_fill_color(255,248,240) if ri%2==0 else self.set_fill_color(255,255,255)
            self.set_text_color(50,50,50)
            for c in r: self.cell(cw, 7, str(c), border=1, fill=True, align='C')
            self.ln()
        self.ln(3)

def generate():
    fp = find_chinese_font()
    if not fp: print("[ERROR] No Chinese font"); return
    print(f"[OK] Font: {fp}")

    out = os.path.join(os.path.dirname(__file__), 'outputs', '安全帽穿戴检测系统_知识详解.pdf')
    os.makedirs(os.path.dirname(out), exist_ok=True)

    pdf = PDF(fp); pdf.set_auto_page_break(auto=True, margin=15)
    pdf.title_page()

    pdf.s1('一、项目概述')
    pdf.body('基于 YOLOv8 的工地/工厂安全穿戴检测系统，检测三类目标：安全帽(helmet)、反光衣(vest)、人头(head)。通过对 head 和 helmet 的数量比较，自动判断是否有工人未佩戴安全帽并触发告警。')
    pdf.hl('面试定位：数据已是YOLO格式无需转换，重点展示业务逻辑设计、多目标检测评估、实际部署场景思考。')

    pdf.s1('二、数据集')
    pdf.s2('2.1 数据概况')
    pdf.table(['项目', '数值'],
        [['图片总数', '22,141'], ['训练集', '17,248'], ['验证集', '2,438'],
         ['测试集', '2,455'], ['类别', 'helmet/vest/head (3类)'],
         ['标注格式', 'YOLO txt (直接用)']])
    pdf.s2('2.2 类别说明')
    pdf.bullet('head (人头): 大目标，1.3万+标注框，最容易检测')
    pdf.bullet('helmet (安全帽): 小目标，6千+框，颜色形状统一，精度最高')
    pdf.bullet('vest (反光衣): 中等目标，870框，颜色/款式多样，精度偏低')
    pdf.s2('2.3 穿戴判断逻辑')
    pdf.body('推理时统计一张图中 head 和 helmet 的数量。若 head > helmet，说明有人头未被安全帽覆盖，触发告警。这是一层简单的规则判断，实际落地可结合 IoU 匹配做更精准的个体关联。')

    pdf.s1('三、最终结果')
    pdf.table(['指标', '验证集', '测试集'],
        [['mAP@50', '0.884', '0.892'],
         ['mAP@50-95', '0.546', '0.551'],
         ['helmet AP@50', '0.922', '0.917'],
         ['head AP@50', '0.905', '0.909'],
         ['vest AP@50', '0.824', '0.850']])
    pdf.body('安全帽 AP 最高(0.92+)说明模型对安全帽的检测非常可靠，这对安全场景至关重要。反光衣 AP 偏低(0.82-0.85)主要是训练数据中 vest 标注量较少(870 vs head的1.3万)，且反光衣款式颜色差异大。')

    pdf.s1('四、面试话术')
    pdf.s2('自我介绍')
    pdf.hl('"我做了个安全帽与反光衣穿戴检测系统，基于YOLOv8，检测 helmet/vest/head 三类目标，mAP@50 达到 0.89。项目还包括穿戴状态的简单判断逻辑——通过对比人头和安全帽数量判断是否有人未戴安全帽。"')
    pdf.s2('被问"和项目二有什么区别"')
    pdf.body('项目二是工业缺陷检测(6类，1800张，需要格式转换)，项目三是工地安全监控(3类，2.2万张，数据直接可用)。两者用的都是 YOLOv8n，但场景不同：缺陷检测难点是小目标和特征模糊，安全穿戴检测难点是多目标密集场景和反光衣的多样性。')
    pdf.s2('被问"反光衣为什么精度偏低"')
    pdf.body('三个原因：1) 训练集中 vest 标注仅 870 个(helmet有6586个)，数据不均衡；2) 反光衣颜色/款式多样(黄/橙/绿色)，模型需要更多样本学习；3) 反光衣有时被遮挡(工人弯腰)。改进方向：收集更多反光衣样本、增加反光衣的颜色增强。')
    pdf.s2('被问"实际部署要考虑什么"')
    pdf.bullet('实时性: YOLOv8n 推理仅 2.6ms/张，单GPU可处理多路摄像头')
    pdf.bullet('个体关联: head和helmet做IoU匹配，精确判断每个人的穿戴状态')
    pdf.bullet('时序滤波: 单帧可能误检，连续3帧都检测到才报警，减少误报')
    pdf.bullet('边缘部署: 模型仅6.3MB，可部署到 Jetson/RK3588')

    pdf.output(out)
    print(f"[DONE] PDF: {out}  ({pdf.page_no()} pages)")

if __name__ == "__main__":
    generate()
