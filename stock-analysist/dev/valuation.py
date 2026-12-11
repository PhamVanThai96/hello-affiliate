"""
valuation.py - Giá định giá theo nhiều phương pháp, mặc định lấy số liệu từ yfinance (không cần nhập tay).

Quy ước độ chắc chắn: mỗi mức giá có cờ `uncertain` (True = chưa chắc chắn) kèm lý do; bảng markdown bọc số chưa chắc chắn trong {{?...}}
(báo cáo HTML hiển thị đậm + đỏ). Một mức giá bị coi là chưa chắc chắn khi:
  - dữ liệu đầu vào yfinance nghi vấn (EPS/FCF/lợi nhuận âm, lệch giữa các trường, doanh nghiệp tài chính có TTM méo, thiếu thiểu số...);
  - phụ thuộc mạnh vào giả định chủ quan: biên low–high rộng > 45% giá cơ sở;
  - giá cơ sở lệch > 60% so với thị giá (cần đối chiếu BCTC trước khi tin).
Tham số giả định (rf, ERP, g, bội số mục tiêu) là GIẢ ĐỊNH MINH HOẠ, in rõ trong kết quả; không phải số liệu thị trường.
Đây là công cụ tham khảo, KHÔNG phải khuyến nghị mua/bán.
"""
import math

RF, ERP, G_LT, KD, TAX = 0.032, 0.07, 0.04, 0.09, 0.20     # giả định minh hoạ (VN)
PE_RANGE, PB_FALLBACK, EV_RANGE = (10.0, 12.5, 15.0), (1.0, 1.5, 2.0), (7.0, 9.0, 11.0)


def _f(v):
    try:
        v = float(v)
        return None if math.isnan(v) else v
    except (TypeError, ValueError):
        return None


def _m(method, low, base, high, formula, inputs, flags=()):
    return {"method": method, "low": low, "base": base, "high": high, "formula": formula, "inputs": inputs, "flags": list(flags)}


def _compute(fund, info=None):
    """Định giá từ MỘT bộ số liệu. fund: dạng cli.fundamentals(); info: có thể chứa dividendRate."""
    info = info or {}
    price, sh = _f(fund.get("price")), _f(fund.get("shares_outstanding_m"))
    eps, bv, beta, roe = _f(fund.get("eps_ttm")), _f(fund.get("bvps")), _f(fund.get("beta")), _f(fund.get("roe"))
    fin = bool(fund.get("is_financial"))
    bs = fund.get("balance_sheet") or {}
    debt = _f(bs.get("total_debt_bn")) if _f(bs.get("total_debt_bn")) is not None else _f(fund.get("total_debt_bn"))
    cash = _f(fund.get("cash_bn")) or 0.0
    mi = _f(bs.get("minority_interest_bn"))
    ebitda, fcf, ni = _f(fund.get("ebitda_ttm_bn")), _f(fund.get("free_cashflow_bn")), _f(fund.get("net_income_ttm_bn"))
    notes = []
    b_used = beta if beta is not None else 1.0
    if beta is None or not 0.5 <= beta <= 1.8:
        notes.append("Beta thiếu/bất thường (Yahoo) nên dùng/ép về khoảng 0,5–1,8: Ke kém chắc chắn")
    b_used = min(max(b_used, 0.5), 1.8)
    ke = RF + b_used * ERP
    base_flags = []
    if fin:
        base_flags.append("doanh nghiệp tài chính: EPS/lợi nhuận TTM của Yahoo có thể méo")
    if eps and sh and ni and abs(eps * sh / 1000 - ni) / max(abs(ni), 1e-9) > 0.15:
        base_flags.append(f"EPS×số cổ phiếu ({eps * sh / 1000:,.0f} tỷ) lệch >15% so với lợi nhuận TTM ({ni:,.0f} tỷ)")
    ms = []

    # 1) P/E mục tiêu
    if eps and eps > 0:
        ms.append(_m("P/E mục tiêu", *(eps * x for x in PE_RANGE), f"EPS TTM × P/E mục tiêu ({PE_RANGE[0]}–{PE_RANGE[2]}x, giả định)",
                     f"EPS TTM {eps:,.0f}đ (yfinance)", base_flags))
    else:
        notes.append("Bỏ P/E: EPS TTM âm/thiếu")
    # 2) P/B theo ROE bền vững
    if bv and bv > 0 and roe is not None and roe > G_LT + 0.005:
        def pb(k, g):
            return (roe - g) / (k - g) if k > g else None
        lo, ba, hi = pb(ke + 0.01, G_LT), pb(ke, G_LT), pb(ke - 0.01, G_LT)
        if ba and ba > 0 and lo and hi:
            cap = lambda x: min(max(x, 0.3), 6.0)
            ms.append(_m("P/B theo ROE", bv * cap(lo), bv * cap(ba), bv * cap(hi), f"BVPS × (ROE−g)/(Ke−g); ROE {roe:.1%}, Ke {ke:.1%}, g {G_LT:.0%}",
                         f"BVPS {bv:,.0f}đ, ROE {roe:.1%} (yfinance); Ke dùng beta {b_used}", ["ROE cao kéo P/B mục tiêu lên: ROE khó bền vững" ] if roe > 0.2 else []))
    elif bv and bv > 0:
        ms.append(_m("P/B tham chiếu", *(bv * x for x in PB_FALLBACK), "BVPS × P/B (giả định 1,0–2,0x)", f"BVPS {bv:,.0f}đ (yfinance)", ["ROE thiếu/thấp (≤ g) hoặc méo (TTM Yahoo): dùng P/B giả định"]))
    # 3) Graham
    if eps and eps > 0 and bv and bv > 0:
        gr = math.sqrt(22.5 * eps * bv)
        ms.append(_m("Graham Number", gr, gr, gr, "√(22,5 × EPS × BVPS)", f"EPS {eps:,.0f}đ, BVPS {bv:,.0f}đ", base_flags))
    # 4) DDM Gordon
    dv = _f(info.get("dividendRate"))
    if dv and dv > 0 and ke > G_LT:
        ms.append(_m("DDM (Gordon)", dv * (1 + G_LT - 0.01) / (ke + 0.01 - (G_LT - 0.01)), dv * (1 + G_LT) / (ke - G_LT), dv * (1 + G_LT + 0.01) / (ke - 0.01 - (G_LT + 0.01)),
                     f"D1/(Ke−g); cổ tức {dv:,.0f}đ/cp, Ke {ke:.1%}, g {G_LT:.0%}", "cổ tức từ yfinance", []))
    if not fin and sh and debt is not None:
        nd = debt - cash
        mi_v = mi if mi is not None else 0.0
        mi_flag = [] if mi is not None else ["thiếu lợi ích cổ đông thiểu số (coi =0) → giá có thể bị thổi phồng"]
        # 5) EV/EBITDA
        if ebitda and ebitda > 0:
            f_ev = lambda mult: (mult * ebitda - nd - mi_v) * 1e9 / (sh * 1e6)
            ms.append(_m("EV/EBITDA", *(f_ev(x) for x in EV_RANGE), f"(EV/EBITDA {EV_RANGE[0]}–{EV_RANGE[2]}x giả định × EBITDA − nợ ròng − thiểu số)/số cổ phiếu",
                         f"EBITDA {ebitda:,.0f} tỷ, nợ ròng {nd:,.0f} tỷ, thiểu số {mi_v:,.0f} tỷ (yfinance)", mi_flag))
        # 6) DCF FCFF 5 năm
        if fcf and fcf > 0:
            e = max(fund.get("market_cap_bn") or 0, 1.0)
            wd = debt / (debt + e) if debt else 0
            wacc = (1 - wd) * ke + wd * KD * (1 - TAX)
            def dcf(g1, w):
                if w <= G_LT:
                    return None
                pv, c = 0.0, fcf
                for t in range(1, 6):
                    c *= 1 + g1 + (G_LT - g1) * (t - 1) / 5
                    pv += c / (1 + w) ** t
                tv = c * (1 + G_LT) / (w - G_LT) / (1 + w) ** 5
                return ((pv + tv) - nd - mi_v) * 1e9 / (sh * 1e6)
            lo, ba, hi = dcf(0.04, wacc + 0.01), dcf(0.07, wacc), dcf(0.10, wacc - 0.01)
            if lo is not None and ba is not None and hi is not None:
                fl = list(mi_flag)
                ocf = _f(fund.get("operating_cashflow_bn"))
                if ocf is not None and ocf < fcf:
                    fl.append(f"FCF {fcf:,.0f} tỷ > dòng tiền HĐKD {ocf:,.0f} tỷ: số FCF Yahoo mâu thuẫn")
                ms.append(_m("DCF (FCFF 5 năm)", lo, ba, hi, f"FCF TTM {fcf:,.0f} tỷ, tăng trưởng 4–10% giảm dần về g={G_LT:.0%}, WACC {wacc:.1%}", "FCF/nợ/tiền từ yfinance", fl))
    # cờ độ chắc chắn
    for m in ms:
        b = m["base"]
        if b is None or b <= 0:
            m["flags"].append("giá trị ≤ 0"); continue
        if (m["high"] - m["low"]) / b > 0.45:
            m["flags"].append(f"biên thấp–cao rộng {(m['high'] - m['low']) / b:.0%} (phụ thuộc giả định)")
        if price and abs(b / price - 1) > 0.60:
            m["flags"].append(f"lệch {b / price - 1:+.0%} so với thị giá: cần đối chiếu BCTC")
        m["uncertain"] = bool(m["flags"])
        for k in ("low", "base", "high"):
            m[k] = round(m[k], -1) if m[k] else m[k]
    ms = [m for m in ms if m["base"] and m["base"] > 0]
    bases = sorted(m["base"] for m in ms)
    summary = None
    if bases:
        med = bases[len(bases) // 2] if len(bases) % 2 else (bases[len(bases) // 2 - 1] + bases[len(bases) // 2]) / 2
        sure = sorted(m["base"] for m in ms if not m["uncertain"])
        summary = {"median_base": round(med, -1), "min_base": bases[0], "max_base": bases[-1], "n_methods": len(ms),
                   "median_certain_only": round(sure[len(sure) // 2], -1) if sure else None, "n_certain": len(sure)}
    out = {"source": "yfinance", "price": price, "assumptions": {"rf": RF, "erp": ERP, "ke": round(ke, 4), "g_long_term": G_LT, "kd": KD, "tax": TAX,
           "pe_range": PE_RANGE, "ev_ebitda_range": EV_RANGE, "beta_used": b_used, "label": "GIẢ ĐỊNH MINH HOẠ (không phải số liệu thị trường)"},
           "methods": ms, "summary": summary, "notes": notes, "financial": fin}
    return out


def merge_vietstock(fund, vs):
    """Bộ số liệu cho phương pháp theo Vietstock: giá/số cp/EPS/BVPS/beta/ROE từ Vietstock; nợ, tiền, EBITDA, FCF, thiểu số (Vietstock trang này không có) lấy từ yfinance."""
    f = dict(fund)
    for k in ("price", "shares_outstanding_m", "eps_ttm", "bvps", "beta", "roe", "market_cap_bn", "pe_ttm", "pb", "net_income_ttm_bn"):
        if vs.get(k) is not None:
            f[k] = vs[k]
    return f


def compute(fund, info=None, vs=None):
    """fund: cli.fundamentals() (yfinance); vs: vietstock.fetch() (tuỳ chọn). Có vs thì tính cả 2 nguồn và so sánh."""
    out = _compute(fund, info)
    out["source"] = "yfinance"
    if vs and not vs.get("error"):
        vinfo = dict(info or {})
        if vs.get("dividend_per_share") is not None:
            vinfo["dividendRate"] = vs["dividend_per_share"]
        v2 = _compute(merge_vietstock(fund, vs), vinfo)
        for m in v2["methods"]:
            if m["method"] in ("P/E mục tiêu", "P/B theo ROE", "P/B tham chiếu", "Graham Number", "DDM (Gordon)"):
                m["inputs"] = m["inputs"].replace("yfinance", "Vietstock")
        out["vietstock"] = {"fundamentals": vs, "methods": v2["methods"], "summary": v2["summary"], "price": v2["price"], "notes": v2["notes"], "assumptions_ke": v2["assumptions"]["ke"]}
        out["inputs_compare"] = inputs_compare(fund, vs)
        # lệch giữa 2 nguồn > 15% cho cùng một phương pháp → cả hai chưa chắc chắn
        vm = {m["method"]: m for m in v2["methods"]}
        for m in out["methods"]:
            o = vm.get(m["method"])
            if o and m["base"] and o["base"]:
                d = o["base"] / m["base"] - 1
                m["vs_diff"] = d
                if abs(d) > 0.15:
                    msg = f"2 nguồn lệch {d:+.0%} (Vietstock so với yfinance)"
                    for x in (m, o):
                        if msg not in x["flags"]:
                            x["flags"].append(msg)
                        x["uncertain"] = True
    elif vs:
        out["vietstock_error"] = vs.get("error")
    out["markdown"] = to_markdown(out)
    return out


def inputs_compare(f, vs):
    rows = []
    for key, label, fmt in (("price", "Giá đóng cửa (đ)", 0), ("shares_outstanding_m", "Số cổ phiếu lưu hành (triệu)", 1), ("eps_ttm", "EPS (đ)", 0), ("bvps", "BVPS (đ)", 0),
                            ("pe_ttm", "P/E (lần)", 2), ("pb", "P/B (lần)", 2), ("beta", "Beta", 2), ("roe", "ROE", 3), ("market_cap_bn", "Vốn hoá (tỷ đ)", 0)):
        a, b = f.get(key), vs.get(key)
        d = (b / a - 1) if a and b and a != 0 else None
        rows.append({"item": label, "yfinance": a, "vietstock": b, "diff": d, "fmt": fmt, "key": key})
    return rows


def _px(x):
    return f"{x:,.0f}".replace(",", ".")


def _val(x, fmt, key=None):
    if x is None:
        return "n/a"
    if key == "roe":
        return f"{x * 100:.1f}%"
    return f"{x:,.{fmt}f}".replace(",", "X").replace(".", ",").replace("X", ".") if fmt else _px(x)


def to_markdown(v):
    price = v.get("price")
    if not v["methods"]:
        return "{{?Chưa định giá được từ yfinance (thiếu EPS/BVPS/ROE hợp lệ" + (", " + "; ".join(v["notes"]) if v["notes"] else "") + "): cần lấy BCTC từ nguồn Việt Nam.}}"
    red = lambda s, u: ("{{?" + s + "}}") if u else s
    vs = v.get("vietstock")
    parts = []
    if v.get("inputs_compare"):
        t = ["| Số liệu đầu vào | yfinance | Vietstock | Chênh lệch |", "|---|---|---|---|"]
        for r in v["inputs_compare"]:
            big = r["diff"] is not None and abs(r["diff"]) > 0.10
            ds = "" if r["diff"] is None else f"{r['diff'] * 100:+.0f}%"
            t.append(f"| {r['item']} | {_val(r['yfinance'], r['fmt'], r['key'])} | {_val(r['vietstock'], r['fmt'], r['key'])} | {red(ds, big)} |")
        parts.append("\n".join(t))
    if vs:
        vm = {m["method"]: m for m in vs["methods"]}
        vprice = vs["price"] or price
        head = "| Phương pháp | Giá thấp (Vietstock) | Giá cơ sở (Vietstock) | Giá cao (Vietstock) | Giá cơ sở (yfinance) | Chênh lệch 2 nguồn | So với thị giá (Vietstock) | Cơ sở / lưu ý |"
        rows = [head, "|---|---|---|---|---|---|---|---|"]
        names = [m["method"] for m in v["methods"]] + [k for k in vm if k not in {m["method"] for m in v["methods"]}]
        ym = {m["method"]: m for m in v["methods"]}
        for n in names:
            y, o = ym.get(n), vm.get(n)
            ou, yu = bool(o and o["uncertain"]), bool(y and y["uncertain"])
            ds = "" if not (y and o and y["base"]) else f"{(o['base'] / y['base'] - 1) * 100:+.0f}%"
            pd_ = "" if not (o and vprice) else f"{(o['base'] / vprice - 1) * 100:+.0f}%"
            fl = sorted({f for m in (y, o) if m for f in m["flags"]})
            note = (o or y)["inputs"] + (" — {{?CHƯA CHẮC CHẮN: " + "; ".join(fl) + "}}" if fl else "")
            rows.append(f"| {n} | {red(_px(o['low']), ou) if o else 'n/a'} | {red(_px(o['base']), ou) if o else 'n/a'} | {red(_px(o['high']), ou) if o else 'n/a'} | "
                        f"{red(_px(y['base']), yu) if y else 'n/a'} | {red(ds, ou or yu) if ds else ''} | {red(pd_, ou) if pd_ else ''} | {note} |")
        s, ys = vs["summary"], v["summary"]
        if vprice:
            rows.append(f"| Thị giá hiện tại | | {_px(vprice)} | | {_px(price) if price else 'n/a'} | | | Vietstock / yfinance |")
        if s:
            rows.append(f"| Khoảng tham chiếu (trung vị các phương pháp) | {_px(s['min_base'])} | {_px(s['median_base'])} | {_px(s['max_base'])} | {_px(ys['median_base']) if ys else 'n/a'} | "
                        f"{'' if not ys else f'{(s['median_base'] / ys['median_base'] - 1) * 100:+.0f}%'} | {(s['median_base'] / vprice - 1) * 100:+.0f}% | {s['n_methods']} phương pháp (số thấp/cao/cơ sở theo Vietstock) |")
        parts.append("\n".join(rows))
        parts.append("Ghi chú: giá theo Vietstock dùng giá, số cổ phiếu, EPS, BVPS, beta, ROE, cổ tức của Vietstock; nợ, tiền, EBITDA, FCF, thiểu số chỉ có từ yfinance (dùng chung cho cả hai cột). Số in đậm đỏ là chưa chắc chắn.")
        return "\n\n".join(parts)
    rows = ["| Phương pháp | Giá thấp | Giá cơ sở | Giá cao | So với thị giá | Cơ sở / lưu ý |", "|---|---|---|---|---|---|"]
    for m in v["methods"]:
        u = m["uncertain"]
        d = (m["base"] / price - 1) if price else None
        ds = "" if d is None else f"{d * 100:+.0f}%"
        note = m["inputs"] + (" — {{?CHƯA CHẮC CHẮN: " + "; ".join(m["flags"]) + "}}" if u else "")
        rows.append(f"| {m['method']} | {red(_px(m['low']), u)} | {red(_px(m['base']), u)} | {red(_px(m['high']), u)} | {red(ds, u) if ds else ''} | {note} |")
    s = v.get("summary")
    if s and price:
        rows.append(f"| Thị giá hiện tại | | {_px(price)} | | | yfinance |")
        rows.append(f"| Khoảng tham chiếu (trung vị các phương pháp) | {_px(s['min_base'])} | {_px(s['median_base'])} | {_px(s['max_base'])} | {s['median_base'] / price * 100 - 100:+.0f}% | {s['n_methods']} phương pháp |")
    parts.append("\n".join(rows))
    if v.get("vietstock_error"):
        parts.append("{{?Không lấy được số liệu Vietstock: " + str(v["vietstock_error"]) + "}}")
    return "\n\n".join(parts)
