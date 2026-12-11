"""
technical_view.py - Phân tích CẤU TRÚC giá khung ngày, có lập luận từng bước (thay cho nhãn MUA/BÁN theo luật).

Phân tích kỹ thuật đúng bản chất không phải đoán một mũi tên, mà là: (1) đọc cấu trúc xu hướng (đỉnh/đáy, MA, đà),
(2) xác định VỊ TRÍ giá so với các mức quan trọng (hỗ trợ/kháng cự, Value Area), (3) xác nhận bằng khối lượng/động lượng,
(4) đặt KỊCH BẢN CÓ ĐIỀU KIỆN: "nếu đóng cửa trên X thì ..., nếu thủng Y thì ...", kèm mức vô hiệu hóa.
Mỗi yếu tố bỏ phiếu +1 (ủng hộ tăng) / -1 (ủng hộ giảm) / 0 (trung lập) kèm lý do; tổng phiếu cho "thiên về". Đây là MÔ TẢ cấu trúc,
KHÔNG phải dự báo đã kiểm chứng (hướng 10 phiên ~52%, xem VALIDATION trong cli.py) và KHÔNG phải khuyến nghị mua/bán.
"""
import numpy as np
import pandas as pd
from scipy.signal import argrelextrema


def _swings(df, order=4, lookback=90):
    d = df.tail(lookback).reset_index(drop=True)
    hi = argrelextrema(d["High"].to_numpy(float), np.greater_equal, order=order)[0]
    lo = argrelextrema(d["Low"].to_numpy(float), np.less_equal, order=order)[0]
    off = len(df) - len(d)
    highs = [(int(i) + off, float(d["High"].iloc[i])) for i in hi][-3:]
    lows = [(int(i) + off, float(d["Low"].iloc[i])) for i in lo][-3:]
    return highs, lows


def _fmt(v):
    return f"{v:,.0f}"


def build_view(df_ind, channel=None, sr=None, outlook=None, vp=None):
    df = df_ind.reset_index(drop=True)
    c = float(df["Close"].iloc[-1])
    ma50 = float(df["MA50"].iloc[-1]) if "MA50" in df and pd.notna(df["MA50"].iloc[-1]) else None
    ma200 = float(df["MA200"].iloc[-1]) if "MA200" in df and pd.notna(df["MA200"].iloc[-1]) else None
    rsi = float(df["RSI14"].iloc[-1]) if "RSI14" in df and pd.notna(df["RSI14"].iloc[-1]) else None
    mfi = float(df["MFI14"].iloc[-1]) if "MFI14" in df and pd.notna(df["MFI14"].iloc[-1]) else None
    roc20 = (c / float(df["Close"].iloc[-21]) - 1) * 100 if len(df) > 21 else None
    votes = []

    # 1) Xếp hàng đường trung bình
    if ma50 and ma200:
        if c > ma50 > ma200:
            votes.append(("Đường trung bình", 1, f"Giá {_fmt(c)} > MA50 {_fmt(ma50)} > MA200 {_fmt(ma200)} (xếp hàng tăng)"))
        elif c < ma50 < ma200:
            votes.append(("Đường trung bình", -1, f"Giá {_fmt(c)} < MA50 {_fmt(ma50)} < MA200 {_fmt(ma200)} (xếp hàng giảm)"))
        else:
            side50 = "trên" if c > ma50 else "dưới"
            side200 = "trên" if c > ma200 else "dưới"
            votes.append(("Đường trung bình", 0, f"Giá {side50} MA50 ({_fmt(ma50)}) nhưng {side200} MA200 ({_fmt(ma200)}): chưa xếp hàng"))

    # 2) Cấu trúc đỉnh/đáy (swing)
    highs, lows = _swings(df)
    if len(highs) >= 2 and len(lows) >= 2:
        hh, hl = highs[-1][1] > highs[-2][1], lows[-1][1] > lows[-2][1]
        if hh and hl:
            votes.append(("Cấu trúc đỉnh/đáy", 1, f"Đỉnh cao hơn ({_fmt(highs[-2][1])}→{_fmt(highs[-1][1])}) và đáy cao hơn ({_fmt(lows[-2][1])}→{_fmt(lows[-1][1])})"))
        elif (not hh) and (not hl):
            votes.append(("Cấu trúc đỉnh/đáy", -1, f"Đỉnh thấp hơn ({_fmt(highs[-2][1])}→{_fmt(highs[-1][1])}) và đáy thấp hơn ({_fmt(lows[-2][1])}→{_fmt(lows[-1][1])})"))
        else:
            votes.append(("Cấu trúc đỉnh/đáy", 0, f"Đỉnh {'cao' if hh else 'thấp'} hơn nhưng đáy {'cao' if hl else 'thấp'} hơn: cấu trúc lẫn lộn"))

    # 3) Đà 20 phiên
    if roc20 is not None:
        v = 1 if roc20 > 3 else (-1 if roc20 < -3 else 0)
        votes.append(("Đà 20 phiên", v, f"Thay đổi giá 20 phiên {roc20:+.1f}% (ngưỡng ±3%)"))

    # 4) Vị trí so với Value Area 60 phiên
    if vp:
        vah, val, poc = vp["vah"], vp["val"], vp["poc"]
        if c > vah:
            votes.append(("Vị trí so với Value Area", 1, f"Giá trên VAH {_fmt(vah)} (được thị trường chấp nhận ở vùng giá cao hơn)"))
        elif c < val:
            votes.append(("Vị trí so với Value Area", -1, f"Giá dưới VAL {_fmt(val)} (bị đẩy khỏi vùng giá trị xuống thấp)"))
        else:
            votes.append(("Vị trí so với Value Area", 0, f"Giá trong Value Area {_fmt(val)}–{_fmt(vah)} (POC {_fmt(poc)}): cân bằng"))

    # 5) Động lượng RSI
    if rsi is not None:
        v = 1 if rsi > 55 else (-1 if rsi < 45 else 0)
        votes.append(("Động lượng RSI14", v, f"RSI14 = {rsi:.0f} (>55 mạnh, <45 yếu)"))

    # 6) Khối lượng xác nhận: tổng KL phiên tăng / phiên giảm trong 20 phiên
    t = df.tail(21)
    chg = t["Close"].diff()
    up_vol = float(t.loc[chg > 0, "Volume"].sum()); dn_vol = float(t.loc[chg < 0, "Volume"].sum())
    if up_vol and dn_vol:
        ratio = up_vol / dn_vol
        v = 1 if ratio > 1.2 else (-1 if ratio < 0.8 else 0)
        votes.append(("Khối lượng xác nhận", v, f"KL phiên tăng / KL phiên giảm (20 phiên) = {ratio:.2f} (>1,2 ủng hộ tăng, <0,8 ủng hộ giảm)"))

    score = sum(v for _, v, _ in votes); n = len(votes)
    if score >= 3:
        bias, bias_label = 1, "TĂNG"
    elif score <= -3:
        bias, bias_label = -1, "GIẢM"
    else:
        bias, bias_label = 0, "TRUNG LẬP / HỖN HỢP"

    # Phân kỳ RSI (cảnh báo): so 2 đáy/đỉnh gần nhất
    divergence = None
    if rsi is not None and len(lows) >= 2 and len(highs) >= 2 and "RSI14" in df:
        (i1, p1), (i2, p2) = lows[-2], lows[-1]
        if p2 < p1 and df["RSI14"].iloc[i2] > df["RSI14"].iloc[i1]:
            divergence = "Phân kỳ dương: giá lập đáy thấp hơn nhưng RSI lập đáy cao hơn (đà giảm yếu dần)"
        (j1, q1), (j2, q2) = highs[-2], highs[-1]
        if q2 > q1 and df["RSI14"].iloc[j2] < df["RSI14"].iloc[j1]:
            divergence = "Phân kỳ âm: giá lập đỉnh cao hơn nhưng RSI lập đỉnh thấp hơn (đà tăng yếu dần)"

    # Mức quan trọng: gom ứng viên rồi lấy gần nhất phía trên/dưới giá
    cands = []
    if sr:
        for z in (sr.get("support_zones") or []) + (sr.get("resistance_zones") or []):
            cands.append((float(z["level"]), f"vùng chạm {z['touches']} lần"))
    if vp:
        cands += [(float(vp["vah"]), "VAH 60 phiên"), (float(vp["val"]), "VAL 60 phiên"), (float(vp["poc"]), "POC 60 phiên")]
    if ma50: cands.append((ma50, "MA50"))
    if ma200: cands.append((ma200, "MA200"))
    cands += [(p, "đỉnh gần") for _, p in highs[-2:]] + [(p, "đáy gần") for _, p in lows[-2:]]
    gap = 0.004 * c  # bỏ mức quá sát giá (<0,4%)
    above = sorted({round(l): n_ for l, n_ in cands if l > c + gap}.items())
    below = sorted({round(l): n_ for l, n_ in cands if l < c - gap}.items(), reverse=True)
    def chain(levels, sign):  # mức kế tiếp phải cách mức trước >= 1,8% (tránh mục tiêu sát nhau vô nghĩa)
        out = []
        for lv_ in levels:
            if not out or abs(lv_[0] - out[-1][0]) >= 0.018 * c:
                out.append(lv_)
        return out
    above, below = chain(above, 1), chain(below, -1)
    r1 = above[0] if above else None; r2 = above[1] if len(above) > 1 else None
    s1 = below[0] if below else None; s2 = below[1] if len(below) > 1 else None

    vol_ratio = float(df["VOL_RATIO"].iloc[-1]) if "VOL_RATIO" in df and pd.notna(df["VOL_RATIO"].iloc[-1]) else None
    scen = {}
    if r1:
        tgt = r2[0] if r2 else round(r1[0] * 1.04)
        scen["up"] = {"trigger": r1[0], "trigger_note": r1[1], "target": tgt, "confirm": "kèm khối lượng ≥ 1,2× TB20 (hiện " + (f"{vol_ratio:.2f}×" if vol_ratio else "n/a") + ")",
                      "invalid": s1[0] if s1 else None}
    if s1:
        tgt = s2[0] if s2 else round(s1[0] * 0.96)
        scen["down"] = {"trigger": s1[0], "trigger_note": s1[1], "target": tgt, "confirm": "khối lượng lớn thì tín hiệu mạnh hơn",
                        "invalid": r1[0] if r1 else None}

    ol = outlook or {}
    p_up = ol.get("p_up")
    reliability = ("Xác suất lịch sử đã hiệu chuẩn P(tăng 10 phiên)" + (f"≈{p_up*100:.0f}%" if p_up is not None else " n/a")
                   + " gần mức nền ~50%: cấu trúc chỉ MÔ TẢ hiện trạng, độ tin cậy dự báo hướng thấp; biên độ dự kiến (vùng 80%) đáng tin hơn hướng.")
    conflict = bool(p_up is not None and bias != 0 and ((bias > 0 and p_up < 0.5) or (bias < 0 and p_up > 0.5)))
    return {
        "bias": bias, "bias_label": bias_label, "score": score, "n_votes": n,
        "votes": [{"factor": f, "vote": v, "reason": r} for f, v, r in votes],
        "divergence": divergence,
        "levels": {"r1": r1, "r2": r2, "s1": s1, "s2": s2},
        "scenarios": scen,
        "range_note": (f"Giá đang kẹt giữa hỗ trợ {_fmt(s1[0])} và kháng cự {_fmt(r1[0])}: chờ phá vỡ có xác nhận" if (s1 and r1) else None),
        "reliability": reliability, "conflicts_with_probability": conflict,
        "disclaimer": "Mô tả cấu trúc giá để tham khảo, không phải dự báo đã kiểm chứng và không phải khuyến nghị mua/bán/giữ.",
    }
