from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import TfidfVectorizer
import re
import jieba

# 分词清洗函数
def qing_xi_wen(wen_zi):
    gui_ze = re.compile(r'[^\u4e00-\u9fa5]')
    return gui_ze.sub("",wen_zi)

def fen_ci(wen_zi):
    gan_jing = qing_xi_wen(wen_zi)
    ci_lie = jieba.lcut(gan_jing)
    ting_ci = ["的","了","是","我","你","他","都","在","有","和","这","那","就","很","还"]
    jie_guo = []
    for ci in ci_lie:
        if ci not in ting_ci and len(ci) > 1:
            jie_guo.append(ci)
    return jie_guo

# 批量文本清洗分词
def pi_liang_chu_li(ping_lun_lie):
    chu_li_result = []
    for single_text in ping_lun_lie:
        chu_li_result.append(fen_ci(single_text))
    return chu_li_result

# 训练文本库
x_xun_lian = [
    "画面好看，内容很棒","很好看，值得看","制作用心，看了很多次",
    "普通样子，没有亮点","不好不坏，一般水平",
    "画质差，内容难看，浪费时间","很难看，不推荐，很失望"
]
y_xun_lian = ["zheng_mian","zheng_mian","zheng_mian","zhong_xing","zhong_xing","fu_mian","fu_mian"]

# 自动分词
x_fenci_lie = []
for wen_zi in x_xun_lian:
    x_fenci_lie.append(fen_ci(wen_zi))

# TF-IDF特征提取
x_chuli_hou = [" ".join(ci_lie) for ci_lie in x_fenci_lie]
tf_idf = TfidfVectorizer()
x_xiang_liang = tf_idf.fit_transform(x_chuli_hou)

# 朴素贝叶斯训练
mo_xing = MultinomialNB()
mo_xing.fit(x_xiang_liang, y_xun_lian)

# 单条预测
def yu_ce_qing_gan(fen_ci_lie):
    he_cheng = " ".join(fen_ci_lie)
    xiang_liang = tf_idf.transform([he_cheng])
    return mo_xing.predict(xiang_liang)[0]

# 批量预测
def pi_liang_yu_ce(quan_bu_fenci):
    jie_guo_lie = []
    for fen in quan_bu_fenci:
        jie_guo_lie.append(yu_ce_qing_gan(fen))
    return jie_guo_lie
