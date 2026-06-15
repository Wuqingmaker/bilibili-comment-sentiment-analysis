import matplotlib.pyplot as plt
from wordcloud import WordCloud
import os
from collections import Counter

# 锁定目录
gen_mu = r"D:\AAAxiangmu\xiangmu-pinglun"
static_lu = os.path.join(gen_mu, "static")
zi_ti_lu = os.path.join(gen_mu, "simhei.ttf")

plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

print("项目根目录：", gen_mu)
print("static文件夹路径：", static_lu)
print("字体文件路径：", zi_ti_lu)

# 创建文件夹
if not os.path.exists(static_lu):
    os.mkdir(static_lu)
    print("已新建static文件夹")
else:
    print("static文件夹已存在")

def hua_tong_ji(yu_ce_lie):
    print("=====开始生成统计图=====")
    if len(yu_ce_lie) == 0:
        print("错误：情感列表为空，无法绘图")
        return ""
    shu_tong = Counter(yu_ce_lie)
    biao_qian = ["正面","中性","负面"]
    shu_zi = [shu_tong.get("zheng_mian",0),shu_tong.get("zhong_xing",0),shu_tong.get("fu_mian",0)]
    plt.figure(figsize=(6,4))
    plt.bar(biao_qian,shu_zi,color=["#ff8fb8","#cccccc","#5588dd"])
    plt.title("评论情感数量统计")
    tu_wen_jian = os.path.join(static_lu, "tongji_tu.png")
    plt.savefig(tu_wen_jian, dpi=100, bbox_inches="tight")
    plt.close()
    print("统计图保存成功：", tu_wen_jian)
    return tu_wen_jian

def hua_ci_yun(quan_bu_fenci):
    print("=====开始生成词云=====")
    suo_you_ci = ""
    for lie in quan_bu_fenci:
        suo_you_ci += " ".join(lie)+" "
    if suo_you_ci.strip() == "":
        print("错误：没有分词文本，无法生成词云")
        return ""
    if not os.path.exists(zi_ti_lu):
        print("严重错误：根目录缺少 simhei.ttf 字体文件，词云直接跳过")
        return ""
    try:
        ci_yun = WordCloud(font_path=zi_ti_lu, width=600, height=300, background_color="white")
        ci_yun.generate(suo_you_ci)
        tu_wen_jian = os.path.join(static_lu, "ciyun_tu.png")
        ci_yun.to_file(tu_wen_jian)
        print("词云图保存成功：", tu_wen_jian)
        return tu_wen_jian
    except Exception as e:
        print("词云生成异常：", e)
        return ""

# 测试
if __name__ == "__main__":
    test_yuce = ["zheng_mian","zheng_mian","zhong_xing","fu_mian"]
    test_fenci = [["画面","好看"],["内容","精彩"],["一般","普通"],["画质","很差"]]
    hua_tong_ji(test_yuce)
    hua_ci_yun(test_fenci)
