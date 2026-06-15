from flask import Flask,render_template,request,jsonify
import paqu
import wenben_chuli
import keshihua

app = Flask(__name__)

@app.route("/")
def shou_ye():
    return render_template("index.html")

@app.route("/fen_xi",methods=["POST"])
def fen_xi_jie_kou():
    lian_jie = request.form.get("shipin_lian")
    ye_shu = int(request.form.get("ye_shu"))
    zhuang_tai,ping_lie = paqu.paqu_ping_lun(lian_jie,ye_shu)
    if zhuang_tai != "cheng_gong":
        return jsonify({"zhuang_tai":zhuang_tai})
    fen_ci_quan = wenben_chuli.pi_liang_chu_li(ping_lie)
    yu_ce_quan = wenben_chuli.pi_liang_yu_ce(fen_ci_quan)
    keshihua.hua_tong_ji(yu_ce_quan)
    keshihua.hua_ci_yun(fen_ci_quan)
    shu_ju_lie = []
    for ping,qing in zip(ping_lie,yu_ce_quan):
        shu_ju_lie.append({"ping_lun":ping,"qing_gan":qing})
    return jsonify({
        "zhuang_tai":"cheng_gong",
        "zong_shu":len(ping_lie),
        "tongji_tu":"static/tongji_tu.png",
        "ciyun_tu":"static/ciyun_tu.png",
        "shu_ju":shu_ju_lie
    })

if __name__ == "__main__":
    app.run(debug=True)
