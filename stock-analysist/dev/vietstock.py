"""
vietstock.py - Số liệu cổ phiếu từ finance.vietstock.vn (nguồn Việt Nam), để đối chiếu với yfinance.

Trang cổ phiếu https://finance.vietstock.vn/<MÃ>-x.htm nhúng sẵn JSON `_stockTrade` (giá, EPS, BVPS, P/E, P/B, beta, cổ tức, vốn hoá, số cổ phiếu lưu hành,
lợi nhuận, vốn chủ). Không cần đăng nhập; chỉ đọc 1 trang công khai cho mỗi mã. Số liệu có thể trễ/khác cách tính của nguồn khác → luôn đối chiếu.
"""
import json
import re

import requests

UA = "Mozilla/5.0 (compatible; stock-analysis-research)"
URL = "https://finance.vietstock.vn/{code}-x.htm"


def _num(v):
    if v is None:
        return None
    s = re.sub(r"<[^>]+>", "", str(v)).replace(",", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def fetch(ticker, timeout=20):
    """Trả dict chuẩn hoá cùng khoá với cli.fundamentals() (đơn vị: đồng, triệu cp, tỷ đồng) hoặc {'error': ...}."""
    code = ticker.split(".")[0].upper()
    try:
        r = requests.get(URL.format(code=code), headers={"User-Agent": UA}, timeout=timeout)
        if r.status_code != 200:
            return {"source": "vietstock", "error": f"HTTP {r.status_code} (mã {code} không có trên Vietstock?)"}
        m = re.search(r"var _stockTrade=(\{.*?\})\|\|\{\};", r.text, re.S)
        if not m:
            return {"source": "vietstock", "error": "không đọc được dữ liệu trang (cấu trúc đổi?)"}
        d = json.loads(m.group(1))
    except Exception as e:  # noqa: BLE001
        return {"source": "vietstock", "error": str(e)[:200]}
    profit, equity, shares = _num(d.get("Profit")), _num(d.get("OwnerEquity")), _num(d.get("KLCPLH"))
    return {
        "source": "vietstock", "url": URL.format(code=code), "as_of": d.get("TradingDate"),
        "price": _num(d.get("ClosePrice")), "shares_outstanding_m": None if shares is None else round(shares / 1e6, 2),
        "market_cap_bn": _num(d.get("MarketCapital")), "pe_ttm": _num(d.get("PE")), "pb": _num(d.get("PB")), "eps_ttm": _num(d.get("EPS")),
        "bvps": _num(d.get("BVPS")), "beta": _num(d.get("Beta")), "dividend_per_share": _num(d.get("Dividend")),
        "net_income_ttm_bn": None if profit is None else round(profit / 1e9, 1), "equity_bn": None if equity is None else round(equity / 1e9, 1),
        "roe": round(profit / equity, 4) if profit and equity else None, "week52_low": _num(d.get("Min52W")), "week52_high": _num(d.get("Max52W")),
        "free_float_pct": _num(d.get("FreeFloat")), "note": "Nguồn finance.vietstock.vn (trang tổng quan); ROE = lợi nhuận/vốn chủ do công cụ tự tính.",
    }
