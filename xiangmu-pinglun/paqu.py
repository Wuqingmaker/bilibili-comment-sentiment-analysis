import requests
import time
import re

cookie_wen = "SESSDATA=fffd47d1%2C1797086037%2C8fa4e%2A61CjDp7FVwsr_COkJfgE47mjSxndcmFlc8Cm6GdFLKFH_-fGYRsejVxjWGhkT5SIZghRQSVnlDNC1FQ3pXMExkdXNTRWNKX3JWSGlkY21oZzRqQS05bnpDeHRFN3dva2VpY1NoWkV3R3VtRVQ2OHQ2ejU2bjBHVWllemhadzZaSXFjNXk4b093X3dnIIEC; bili_jct=d2af0fea59ac00340ce9c49f44c52499; DedeUserID=553295279;"
tou_xinxi = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/122.0.0.0",
    "Cookie":cookie_wen,
    "Referer":"https://www.bilibili.com/"
}

def ti_qu_bv(lian_jie):
    jie_guo = re.search(r"BV(\w{10})",lian_jie)
    if jie_guo:
        return "BV"+jie_guo.group(1)
    return ""

def bv_zhuan_hz(bv_hao):
    time.sleep(1.3)
    try:
        hui_fu = requests.get(f"https://api.bilibili.com/x/web-interface/view?bvid={bv_hao}",headers=tou_xinxi,timeout=10)
        shu_ju = hui_fu.json()
        if shu_ju["code"] == 0:
            return shu_ju["data"]["aid"]
        return -1
    except:
        return -2

def paqu_ping_lun(shipin_lian, zui_da_ye=3):
    bv_hao = ti_qu_bv(shipin_lian)
    if not bv_hao:
        return "bv_cuo_wu",[]
    hz_hao = bv_zhuan_hz(bv_hao)
    if hz_hao == -1:
        return "cookie_cuo_wu",[]
    if hz_hao == -2:
        return "wang_luo_cuo_wu",[]
    quan_bu_ping = []
    xia_yi_ye = 0
    for i in range(zui_da_ye):
        time.sleep(1.8)
        try:
            api_di_zhi = f"https://api.bilibili.com/x/v2/reply/main?oid={hz_hao}&type=1&next={xia_yi_ye}"
            jie_guo = requests.get(api_di_zhi,headers=tou_xinxi,timeout=10)
            json_shu = jie_guo.json()
            if json_shu["code"] != 0:
                return "fang_zhi",quan_bu_ping
            ping_lun_lie = json_shu["data"]["replies"]
            if not ping_lun_lie:
                break
            for xiang_mu in ping_lun_lie:
                nei_rong = xiang_mu["content"]["message"].strip()
                if len(nei_rong) > 0:
                    quan_bu_ping.append(nei_rong)
            xia_yi_ye = json_shu["data"]["cursor"]["next"]
            if json_shu["data"]["cursor"]["is_end"]:
                break
        except:
            continue
    return "cheng_gong",quan_bu_ping

if __name__ == "__main__":
    msg, pl = paqu_ping_lun("https://www.bilibili.com/video/BV1kpE56bExq/?spm_id_from=333.1007.tianma.1-1-1.click&vd_source=1518bc40fe161ddf3ac0176692429004")
    print(msg, pl)