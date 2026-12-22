# 07. Machine Learning cơ bản (ML Basics) - Để máy học quy luật từ dữ liệu, và biết khi nào không nên dùng nó

> **Mục tiêu**: Giúp quản lý và chủ SME hiểu bản chất của machine learning (ML): học có giám sát và không giám sát, quy trình CRISP-DM, các thuật toán phân loại nền tảng (logistic, cây quyết định, rừng ngẫu nhiên, k-NN, Naive Bayes), phân cụm khách hàng (k-means, RFM), hệ gợi ý, đánh đổi bias–variance, đánh giá đúng (cross-validation, confusion matrix, ROC-AUC, mất cân bằng lớp), giải thích mô hình (feature importance, SHAP), và quan trọng nhất là phán đoán khi nào ML đáng đầu tư, khi nào một quy tắc đơn giản là đủ. Các thuật toán cốt lõi đều được tự cài đặt bằng numpy ở quy mô nhỏ và đã chạy thật.

**Phân vai trong thư mục `10-data-analytics-and-business-intelligence`**: 01 mô tả → 02 chẩn đoán → 03 dự đoán → 04 đề xuất → 05 trực quan hóa → 06 thống kê nền tảng (suy diễn, hồi quy, kiểm định) → **07 machine learning cơ bản (file này)** → 08 A/B testing → 09 thiết kế dashboard KPI. File này **không chép lại**: hồi quy và kiểm định giả thuyết (xem file 06 cùng thư mục), hồi quy logistic chi tiết cho churn, chia dữ liệu theo thời gian, rò rỉ dữ liệu, calibration, drift (xem `03-predictive-analytics.md`, mục 2.3, 2.5-2.7, 2.11), dự báo nhu cầu (xem `../6-operations-management/07-forecasting.md`), CLV (xem `../2-marketing-management/03-customer-life-time-value.md`), quy định dữ liệu cá nhân (xem `../9-business-law-and-ethics/07-data-privacy.md`). Ở đây tập trung vào **các họ thuật toán, cách chọn, cách đánh giá và các bẫy khi đưa vào SME**.

---

## MỤC LỤC

- [I. Khái niệm & Lý thuyết](#i-khái-niệm--lý-thuyết)
- [II. Chi tiết từng thành phần](#ii-chi-tiết-từng-thành-phần)
- [III. Case Studies thực tế](#iii-case-studies-thực-tế)
- [IV. Ứng dụng cho SME](#iv-ứng-dụng-cho-sme)
- [V. Tools & Templates](#v-tools--templates)
- [VI. Bài tập thực hành](#vi-bài-tập-thực-hành)
- [PHỤ LỤC: CHECKLIST MACHINE LEARNING CƠ BẢN TỔNG HỢP](#phụ-lục-checklist-machine-learning-cơ-bản-tổng-hợp)

---

## I. Khái niệm & Lý thuyết

### 1.1. Vấn đề kinh doanh mà ML giải quyết

Cách truyền thống để máy tính ra quyết định là **lập trình quy tắc**: con người viết "nếu khách không mua quá 60 ngày thì gửi voucher". Cách này hoạt động tốt khi quy tắc đơn giản và ổn định. Nó gãy khi (1) có quá nhiều yếu tố tác động đồng thời (hàng chục đặc trưng của khách), (2) quy luật khó diễn đạt thành lời (người thích món này thường thích món kia), hoặc (3) quy luật đổi theo thời gian. **ML đảo ngược quy trình**: đưa vào dữ liệu và đáp án đã biết, để máy tự tìm quy tắc rồi áp dụng cho trường hợp mới.

```
Lập trình truyền thống:   Dữ liệu + QUY TẮC (người viết)  ──►  Đáp án
Machine learning:         Dữ liệu + ĐÁP ÁN (đã biết)      ──►  QUY TẮC (máy học) ──► áp dụng cho dữ liệu mới
```

Hệ quả cần nhớ ngay từ đầu: ML **chỉ tốt bằng dữ liệu nó học**, chỉ khái quát hóa nếu quy luật quá khứ còn đúng trong tương lai, và luôn phải thắng một **đường cơ sở đơn giản** (baseline) thì mới đáng dùng (xem mục 2.11 và case SME).

### 1.2. Giám sát, không giám sát và các nhánh khác

| Tiêu chí | Học có giám sát (Supervised) | Học không giám sát (Unsupervised) | Học tăng cường (Reinforcement) |
|---|---|---|---|
| Dữ liệu | Có **nhãn** (đáp án đã biết) | **Không nhãn** | Phản hồi thưởng/phạt theo hành động |
| Câu hỏi | "Khách này có rời bỏ không?", "Doanh số tuần sau?" | "Khách tự nhiên chia thành mấy nhóm?" | "Hành động nào tối đa hóa thưởng dài hạn?" |
| Bài toán điển hình | Phân loại (nhãn rời rạc), hồi quy (số liên tục) | Phân cụm, giảm chiều, hệ gợi ý dựa trên tương đồng | Định giá động, quảng cáo thời gian thực |
| Cách đánh giá | So với đáp án trên dữ liệu kiểm tra | Khó hơn: nội tại (silhouette) + hữu ích kinh doanh | Mô phỏng/thử nghiệm sống |
| Ví dụ SME | Dự đoán churn, chấm điểm lead | Phân khúc RFM, nhóm sản phẩm hay mua cùng | Hiếm khi cần ở SME |

File này tập trung hai cột đầu. Hồi quy (dự đoán số) đã nằm ở 06 và 03; ở đây phần giám sát chủ yếu là **phân loại**.

### 1.3. Nguồn gốc (và vì sao mỗi công cụ ra đời)

| Công cụ | Người/năm | Vì sao ra đời |
|---|---|---|
| Thuật ngữ "machine learning" | Arthur Samuel (IBM), 1959, chương trình chơi cờ đam | Cho máy tự cải thiện nước đi qua kinh nghiệm thay vì lập trình từng nước |
| Định lý Bayes (nền của Naive Bayes) | Thomas Bayes (công bố 1763) | Cập nhật niềm tin khi có bằng chứng mới; về sau dùng lọc thư rác |
| k-NN | Fix và Hodges (1951); Cover và Hart (1967) | Phân loại mà không cần giả định dạng phân phối: "giống ai thì cùng nhóm người đó" |
| k-means | Lloyd (1957, Bell Labs, công bố 1982); MacQueen (1967) đặt tên | Lượng tử hóa tín hiệu, sau dùng để gom dữ liệu thành nhóm |
| Cây quyết định | Breiman, Friedman, Olshen, Stone (CART, 1984); Quinlan (ID3, 1986) | Mô hình đọc được như lưu đồ, xử lý đặc trưng hỗn hợp |
| Rừng ngẫu nhiên | Leo Breiman (2001) | Cây đơn lẻ không ổn định (phương sai cao); lấy trung bình nhiều cây để giảm |
| Cross-validation | Stone (1974), Geisser (1975) | Đánh giá mô hình công bằng khi dữ liệu ít, không phí tập kiểm tra |
| Ridge (regularization) | Hoerl và Kennard (1970) | Ổn định hồi quy khi đặc trưng tương quan hoặc quá nhiều tham số |
| Bias–variance | Geman, Bienenstock, Doursat (1992) trong mạng nơ-ron | Giải thích vì sao mô hình phức tạp hơn chưa chắc dự đoán tốt hơn |
| "Collaborative filtering" | Hệ Tapestry (Goldberg, Nichols, Oki, Terry, 1992) | Lọc thư dựa trên đánh giá của người khác |
| Item-to-item CF | Amazon (Linden, Smith, York, 2003, IEEE Internet Computing) | CF theo người dùng không mở rộng được khi số khách lớn |
| Silhouette | Peter Rousseeuw (1987) | Đo "cụm có tách bạch không" bằng một con số |
| Giá trị Shapley / SHAP | Lloyd Shapley (1953); Lundberg và Lee (2017) | Chia công bằng "đóng góp" của từng thành viên (đặc trưng) vào kết quả chung |
| CRISP-DM | Consortium nhiều công ty (khởi xướng 1996, bản 1.0 khoảng 1999-2000) | Quy trình chung cho dự án khai phá dữ liệu, không phụ thuộc công cụ |

### 1.4. Quy trình CRISP-DM

CRISP-DM (Cross-Industry Standard Process for Data Mining) ra đời vì các dự án phân tích hay thất bại do làm sai thứ tự: lao vào mô hình trước khi hiểu bài toán kinh doanh. Sáu pha, lặp vòng:

```
1 Hiểu kinh doanh ⇄ 2 Hiểu dữ liệu → 3 Chuẩn bị dữ liệu → 4 Mô hình hóa → 5 Đánh giá → 6 Triển khai
   ▲___________________ lặp lại, quay về pha 1 khi bối cảnh đổi ___________________│
```

| Pha | Câu hỏi chính | Sản phẩm | Sai lầm hay gặp |
|---|---|---|---|
| 1. Hiểu kinh doanh | Quyết định nào sẽ đổi nếu có dự đoán? Chi phí sai lầm? | Mục tiêu, chỉ số thành công bằng tiền | Bắt đầu từ "muốn dùng AI" thay vì từ quyết định |
| 2. Hiểu dữ liệu | Có gì, thiếu gì, sạch đến đâu? | Báo cáo chất lượng dữ liệu | Không kiểm tra nhãn có đáng tin không |
| 3. Chuẩn bị | Làm sạch, tạo đặc trưng, chia train/test | Bảng đặc trưng | Rò rỉ dữ liệu (xem 03, mục 2.3) |
| 4. Mô hình hóa | Thuật toán nào, siêu tham số nào? | Vài mô hình ứng viên + baseline | Chạy hàng chục thuật toán, chọn cái đẹp nhất trên test |
| 5. Đánh giá | Có thắng baseline? Có lãi theo chi phí? | Quyết định "làm tiếp / dừng" | Chỉ nhìn độ chính xác, không nhìn tiền |
| 6. Triển khai | Ai dùng kết quả, theo dõi thế nào? | Quy trình vận hành + giám sát | Xong mô hình là xong dự án |

Quy trình 8 bước ở file 03 là phiên bản chi tiết cho riêng bài toán dự đoán; CRISP-DM là khung bao quát hơn, dùng được cả cho phân cụm và hệ gợi ý.

---

## II. Chi tiết từng thành phần

### 2.1. Đặc trưng: nguyên liệu quyết định chất lượng

Thuật toán chỉ là máy xay; **đặc trưng (feature)** là nguyên liệu. Các thao tác thường dùng:

| Thao tác | Vì sao cần | Ví dụ |
|---|---|---|
| Biến phân loại thành số (one-hot) | Thuật toán toán học chỉ nhận số; mã hóa 1,2,3 cho "Q1, Q3, Thủ Đức" tạo thứ tự giả | `khu_vuc_Q1`, `khu_vuc_Q3` (0/1) |
| Chuẩn hóa (z-score: $z=(x-\mu)/\sigma$) | k-NN, k-means dùng khoảng cách; biến đơn vị lớn (tiền, nghìn VND) át biến nhỏ (số đơn) | Chi tiêu hàng nghìn vs số đơn hàng đơn vị |
| Biến đổi log | Dữ liệu tiền, thời gian lệch phải; vài khách rất lớn kéo lệch trung bình | $\log(1+\text{doanh thu})$ |
| Đặc trưng thời gian (recency, tần suất, xu hướng) | Hành vi gần đây thường dự báo tốt hơn hành vi xa | Số ngày kể từ lần mua gần nhất |
| Xử lý thiếu | Nhiều thuật toán không chấp nhận NaN; thiếu có thể mang thông tin | Điền trung vị + thêm cột "đã thiếu" |

Nguyên tắc chống rò rỉ: mọi phép chuẩn hóa/điền thiếu phải **học trên tập train rồi áp lên test** (xem 03, mục 2.3.3). Mã dưới đây làm đúng điều đó (`KNN.fit` lưu trung bình/độ lệch chuẩn của train).

### 2.2. Bộ mã nền: dữ liệu giả lập và các mô hình tự cài đặt

Toàn bộ ví dụ dùng dữ liệu **giả định minh họa**, sinh bằng numpy với seed cố định để bạn tái lập. Khách hàng một cửa hàng cà phê online: `recency` (ngày kể từ đơn gần nhất), `frequency` (số đơn 12 tháng), `monetary` (chi tiêu trung bình mỗi đơn, nghìn VND), `tenure` (tháng gắn bó), `promo` (1 nếu chủ yếu mua khi khuyến mãi), `complaint` (1 nếu từng khiếu nại). Nhãn `y=1` là rời bỏ. Quy luật sinh dữ liệu là logistic (ẩn với mô hình), nên **logistic có lợi thế sân nhà**; đó là điều trung thực cần ghi nhận khi so sánh. Lưu hai file dưới đây cùng thư mục với các script ví dụ và chạy `python tên_script.py`.

**File `common.py`** (dữ liệu, chia train/test, AUC, ma trận nhầm lẫn):

```python
import numpy as np

def make_customers(n=2400, seed=7, b0=-1.2):
    """Khách hàng giả lập (giả định minh họa): 6 đặc trưng + nhãn rời bỏ."""
    rng = np.random.default_rng(seed)
    recency   = rng.gamma(2.0, 20, n)            # ngày kể từ đơn gần nhất
    frequency = rng.poisson(5, n) + 1            # số đơn 12 tháng
    monetary  = rng.gamma(2.5, 150, n)           # chi tiêu TB/đơn (nghìn VND)
    tenure    = rng.uniform(1, 36, n)            # tháng gắn bó
    promo     = rng.binomial(1, 0.4, n)          # 1 = chủ yếu mua khi khuyến mãi
    complaint = rng.binomial(1, 0.12, n)         # 1 = từng khiếu nại
    z = (b0 + 0.03*recency - 0.22*frequency - 0.0008*monetary
         - 0.02*tenure + 0.7*promo + 1.0*complaint)
    p = 1/(1+np.exp(-z))
    y = (rng.random(n) < p).astype(int)
    X = np.column_stack([recency, frequency, monetary, tenure, promo, complaint])
    names = ["recency","frequency","monetary","tenure","promo","complaint"]
    return X, y, names

def split(X, y, test=0.3, seed=11):
    rng = np.random.default_rng(seed)
    idx = rng.permutation(len(y)); k = int(len(y)*(1-test))
    return X[idx[:k]], y[idx[:k]], X[idx[k:]], y[idx[k:]]

def auc(y, s):
    """ROC-AUC = xác suất điểm của 1 mẫu dương > điểm của 1 mẫu âm (Mann-Whitney), xử lý hòa."""
    y = np.asarray(y); s = np.asarray(s, float)
    order = np.argsort(s, kind="mergesort"); ranks = np.empty(len(s)); 
    ss = s[order]; i = 0; r = np.arange(1, len(s)+1, dtype=float)
    while i < len(s):
        j = i
        while j+1 < len(s) and ss[j+1] == ss[i]: j += 1
        r[i:j+1] = (i+1+j+1)/2; i = j+1
    ranks[order] = r
    n1 = y.sum(); n0 = len(y)-n1
    return (ranks[y==1].sum() - n1*(n1+1)/2)/(n1*n0)

def confusion(y, pred):
    tp = int(((y==1)&(pred==1)).sum()); fp = int(((y==0)&(pred==1)).sum())
    fn = int(((y==1)&(pred==0)).sum()); tn = int(((y==0)&(pred==0)).sum())
    return tp, fp, fn, tn

def prf(y, pred):
    tp, fp, fn, tn = confusion(y, pred)
    p = tp/(tp+fp) if tp+fp else 0.0; r = tp/(tp+fn) if tp+fn else 0.0
    f = 2*p*r/(p+r) if p+r else 0.0
    return p, r, f, (tp+tn)/len(y)
```

**File `models.py`** (cây quyết định Gini, rừng ngẫu nhiên, k-NN, Naive Bayes Gaussian, logistic IRLS có L2 và trọng số mẫu):

```python
import numpy as np

# ---------- Cây quyết định (Gini) ----------
def gini(y):
    if len(y) == 0: return 0.0
    p = y.mean(); return 2*p*(1-p)

class Tree:
    def __init__(self, max_depth=3, min_leaf=10, max_features=None, rng=None, n_thr=20):
        self.max_depth, self.min_leaf, self.max_features = max_depth, min_leaf, max_features
        self.rng, self.n_thr = rng, n_thr
    def fit(self, X, y):
        self.root = self._grow(X, y, 0); return self
    def _grow(self, X, y, d):
        node = {"p": y.mean(), "n": len(y)}
        if d >= self.max_depth or len(y) < 2*self.min_leaf or gini(y) == 0: return node
        feats = np.arange(X.shape[1])
        if self.max_features: feats = self.rng.choice(feats, self.max_features, replace=False)
        best = (0.0, None, None); g0 = gini(y)
        for j in feats:
            qs = np.unique(np.quantile(X[:, j], np.linspace(0.05, 0.95, self.n_thr)))
            for t in qs:
                L = X[:, j] <= t; nl = L.sum(); nr = len(y)-nl
                if nl < self.min_leaf or nr < self.min_leaf: continue
                gain = g0 - (nl*gini(y[L]) + nr*gini(y[~L]))/len(y)
                if gain > best[0]: best = (gain, j, t)
        if best[1] is None: return node
        _, j, t = best; L = X[:, j] <= t
        node.update(j=j, t=t, gain=best[0], l=self._grow(X[L], y[L], d+1), r=self._grow(X[~L], y[~L], d+1))
        return node
    def predict_proba(self, X):
        out = np.empty(len(X))
        for i, x in enumerate(X):
            n = self.root
            while "j" in n: n = n["l"] if x[n["j"]] <= n["t"] else n["r"]
            out[i] = n["p"]
        return out
    def show(self, names, node=None, ind=0):
        node = node or self.root; pad = "  "*ind
        if "j" not in node:
            return f"{pad}-> P(rời bỏ)={node['p']:.2f} (n={node['n']})\n"
        s = f"{pad}nếu {names[node['j']]} <= {node['t']:.2f}:\n" + self.show(names, node["l"], ind+1)
        s += f"{pad}ngược lại:\n" + self.show(names, node["r"], ind+1); return s

# ---------- Rừng ngẫu nhiên (bagging + chọn ngẫu nhiên đặc trưng) ----------
class Forest:
    def __init__(self, n_trees=60, max_depth=6, min_leaf=8, seed=0):
        self.B, self.d, self.m, self.seed = n_trees, max_depth, min_leaf, seed
    def fit(self, X, y):
        rng = np.random.default_rng(self.seed); self.trees = []
        mf = max(1, int(np.sqrt(X.shape[1])))
        for _ in range(self.B):
            i = rng.integers(0, len(y), len(y))               # bootstrap
            self.trees.append(Tree(self.d, self.m, mf, rng).fit(X[i], y[i]))
        return self
    def predict_proba(self, X): return np.mean([t.predict_proba(X) for t in self.trees], axis=0)

# ---------- k-NN ----------
class KNN:
    def __init__(self, k=15): self.k = k
    def fit(self, X, y):
        self.mu, self.sd = X.mean(0), X.std(0); self.X, self.y = (X-self.mu)/self.sd, y; return self
    def predict_proba(self, X):
        Z = (X-self.mu)/self.sd
        D = ((Z[:, None, :]-self.X[None, :, :])**2).sum(-1)    # bình phương khoảng cách Euclid
        nn = np.argsort(D, axis=1)[:, :self.k]
        return self.y[nn].mean(1)

# ---------- Naive Bayes Gaussian ----------
class GNB:
    def fit(self, X, y):
        self.cls = [0, 1]
        self.prior = np.array([(y==c).mean() for c in self.cls])
        self.mu = np.array([X[y==c].mean(0) for c in self.cls])
        self.var = np.array([X[y==c].var(0)+1e-6 for c in self.cls]); return self
    def predict_proba(self, X):
        ll = []
        for k in range(2):
            lp = -0.5*(np.log(2*np.pi*self.var[k]) + (X-self.mu[k])**2/self.var[k]).sum(1)
            ll.append(np.log(self.prior[k]) + lp)
        ll = np.array(ll).T; ll -= ll.max(1, keepdims=True); p = np.exp(ll)
        return p[:, 1]/p.sum(1)

# ---------- Logistic (IRLS + L2, có trọng số mẫu) ----------
class Logit:
    def __init__(self, lam=1.0, w=None): self.lam, self.w = lam, w
    def fit(self, X, y, sw=None):
        self.mu, self.sd = X.mean(0), X.std(0)+1e-12
        A = np.column_stack([np.ones(len(X)), (X-self.mu)/self.sd]); sw = np.ones(len(y)) if sw is None else sw
        b = np.zeros(A.shape[1]); R = self.lam*np.eye(A.shape[1]); R[0,0] = 0
        for _ in range(30):
            p = 1/(1+np.exp(-A@b)); W = sw*p*(1-p)
            H = A.T@(A*W[:, None]) + R; g = A.T@(sw*(y-p)) - R@b
            step = np.linalg.solve(H, g); b += step
            if np.abs(step).max() < 1e-8: break
        self.b = b; return self
    def predict_proba(self, X):
        A = np.column_stack([np.ones(len(X)), (X-self.mu)/self.sd]); return 1/(1+np.exp(-A@self.b))
```

### 2.3. Phân loại: nguyên lý từng thuật toán

#### 2.3.1. Hồi quy logistic (tóm tắt, chi tiết xem 03)

Mô hình tuyến tính trong thang log-odds: $P(y=1\mid x)=\sigma(\beta_0+\beta^\top x)$, với $\sigma(z)=1/(1+e^{-z})$. Ưu điểm: nhanh, ổn định với dữ liệu nhỏ, hệ số đọc được ($e^{\beta_j}$ là tỉ số odds). Nhược điểm: chỉ bắt quan hệ tuyến tính trong log-odds, không tự bắt tương tác (ví dụ "đã khiếu nại **và** mua theo khuyến mãi") nếu không tạo đặc trưng tương tác. Cách ước lượng Newton-Raphson/L2 và case churn: xem 03, mục 2.5-2.6.

#### 2.3.2. Cây quyết định (Decision Tree)

**Ý tưởng**: hỏi liên tiếp các câu hỏi có/không về đặc trưng để chia khách thành các nhóm ngày càng "thuần". Vấn đề cần giải: chọn câu hỏi nào trước? Dùng **độ tạp Gini**: với nút có tỉ lệ dương $p$, $G=2p(1-p)$ (bằng 0 khi nút thuần, lớn nhất 0,5 khi lẫn 50/50). Mỗi lần tách nút thành trái (L) và phải (R), chọn ngưỡng làm **giảm Gini có trọng số lớn nhất**:

$$\Delta G=G_{\text{cha}}-\left(\frac{n_L}{n}G_L+\frac{n_R}{n}G_R\right)$$

Nguyên tắc "tham lam": tại mỗi nút chọn tách tốt nhất tại chỗ, không nhìn xa. Nếu không dừng, cây tách đến khi mỗi lá chỉ còn vài khách, tức **học thuộc lòng nhiễu** (overfitting, mục 2.4). Hai nút chặn: độ sâu tối đa và số mẫu tối thiểu mỗi lá. Ưu điểm: đọc được như lưu đồ, không cần chuẩn hóa. Nhược điểm: không ổn định (đổi một ít dữ liệu, cây đổi hẳn), phương sai cao.

#### 2.3.3. Rừng ngẫu nhiên (Random Forest)

Để giảm phương sai của cây đơn, Breiman (2001) trồng **nhiều cây khác nhau rồi lấy trung bình**. Hai nguồn ngẫu nhiên làm các cây ít tương quan: (1) **bootstrap**: mỗi cây học trên mẫu lấy có hoàn lại cùng cỡ dữ liệu gốc; (2) mỗi lần tách chỉ xét ngẫu nhiên $\sqrt{d}$ đặc trưng. Trung bình của $B$ dự đoán có phương sai nhỏ hơn khi các dự đoán không tương quan hoàn toàn. Đổi lại, mất tính đọc được (phải dùng feature importance/SHAP, mục 2.8).

#### 2.3.4. k láng giềng gần nhất (k-NN)

"Giống ai thì cùng nhóm người đó": với khách mới, tìm $k$ khách train gần nhất (khoảng cách Euclid trên đặc trưng đã chuẩn hóa) và lấy tỉ lệ rời bỏ của họ. **Không có giai đoạn huấn luyện**; tốn tính toán khi dự đoán; $k$ nhỏ thì nhiễu (k=1 khớp tuyệt đối dữ liệu train), $k$ lớn thì mịn quá. Chuẩn hóa là bắt buộc. Kém khi nhiều đặc trưng (lời nguyền chiều cao: mọi điểm trở nên "xa như nhau").

#### 2.3.5. Naive Bayes

Dùng định lý Bayes: $P(y\mid x)\propto P(y)\prod_j P(x_j\mid y)$. Chữ "naive" (ngây thơ) nằm ở giả định các đặc trưng **độc lập có điều kiện** khi biết nhãn, hiếm khi đúng nhưng cho phép ước lượng từng $P(x_j\mid y)$ riêng lẻ nên cần rất ít dữ liệu. Bản Gaussian giả định mỗi đặc trưng trong mỗi lớp phân phối chuẩn. Xác suất đầu ra thường quá cực đoan (vì độc lập giả), nhưng **thứ hạng** thường vẫn tốt. Rất phổ biến để lọc thư rác và phân loại văn bản.

#### 2.3.6. So sánh nhanh

| Thuật toán | Cần chuẩn hóa | Đọc được | Dữ liệu nhỏ | Rủi ro chính |
|---|---|---|---|---|
| Logistic | Nên | Cao (hệ số) | Tốt | Không bắt tương tác phi tuyến |
| Cây | Không | Rất cao | Trung bình | Quá khớp, không ổn định |
| Rừng | Không | Thấp (hộp đen) | Trung bình | Quá khớp nhẹ hơn cây, khó giải thích |
| k-NN | **Có** | Trung bình ("giống ai") | Kém khi nhiều chiều | Chậm khi dự đoán, nhạy $k$ |
| Naive Bayes | Không | Trung bình | Tốt | Xác suất lệch, giả định độc lập |

#### 2.3.7. Chạy thật: so sánh năm mô hình trên cùng dữ liệu

```python
import numpy as np
from common import *; from models import *
X, y, names = make_customers(); Xtr, ytr, Xte, yte = split(X, y)
print("n =", len(y), "tỉ lệ rời bỏ =", round(y.mean(),3), "| train", len(ytr), "test", len(yte), "test churn", round(yte.mean(),3))
print("\n== Cây quyết định depth 3 ==")
t = Tree(3, 20).fit(Xtr, ytr); print(t.show(names))
print("== So sánh mô hình (test) ==")
models = {"Logistic L2": Logit(1.0).fit(Xtr,ytr), "Cây depth=3": t, "Rừng 60 cây": Forest().fit(Xtr,ytr),
          "kNN k=15": KNN(15).fit(Xtr,ytr), "Naive Bayes": GNB().fit(Xtr,ytr)}
for k, m in models.items():
    ptr, pte = m.predict_proba(Xtr), m.predict_proba(Xte)
    P,R,F,A = prf(yte, (pte>=0.5).astype(int))
    print(f"{k:14s} AUC train {auc(ytr,ptr):.3f} test {auc(yte,pte):.3f} | @0.5 P {P:.2f} R {R:.2f} F1 {F:.2f} Acc {A:.3f}")
print("\n== Quá khớp: độ sâu cây ==")
for d in [1,2,3,5,8,12,20]:
    m = Tree(d, 2).fit(Xtr,ytr); print(d, f"AUC train {auc(ytr,m.predict_proba(Xtr)):.3f} test {auc(yte,m.predict_proba(Xte)):.3f}")
```

Kết quả (đã chạy, numpy 1.26):

```
n = 2400 tỉ lệ rời bỏ = 0.2 | train 1680 test 720 test churn 0.192

== Cây quyết định depth 3 ==
nếu recency <= 64.81:
  nếu frequency <= 5.00:
    nếu recency <= 18.00:
      -> P(rời bỏ)=0.10 (n=176)
    ngược lại:
      -> P(rời bỏ)=0.26 (n=437)
  ngược lại:
    nếu complaint <= 0.00:
      -> P(rời bỏ)=0.09 (n=727)
    ngược lại:
      -> P(rời bỏ)=0.23 (n=96)
ngược lại:
  nếu recency <= 97.48:
    nếu complaint <= 0.00:
      -> P(rời bỏ)=0.35 (n=137)
    ngược lại:
      -> P(rời bỏ)=0.72 (n=25)
  ngược lại:
    nếu tenure <= 25.59:
      -> P(rời bỏ)=0.81 (n=54)
    ngược lại:
      -> P(rời bỏ)=0.50 (n=28)

== So sánh mô hình (test) ==
Logistic L2    AUC train 0.774 test 0.752 | @0.5 P 0.53 R 0.23 F1 0.32 Acc 0.814
Cây depth=3    AUC train 0.732 test 0.691 | @0.5 P 0.56 R 0.17 F1 0.26 Acc 0.815
Rừng 60 cây    AUC train 0.847 test 0.741 | @0.5 P 0.60 R 0.19 F1 0.29 Acc 0.821
kNN k=15       AUC train 0.798 test 0.711 | @0.5 P 0.49 R 0.17 F1 0.26 Acc 0.807
Naive Bayes    AUC train 0.754 test 0.735 | @0.5 P 0.42 R 0.38 F1 0.40 Acc 0.782

== Quá khớp: độ sâu cây ==
1 AUC train 0.637 test 0.639
2 AUC train 0.700 test 0.680
3 AUC train 0.732 test 0.691
5 AUC train 0.796 test 0.666
8 AUC train 0.899 test 0.593
12 AUC train 0.970 test 0.599
20 AUC train 0.990 test 0.587
```

**Diễn giải**:
- Cây độ sâu 3 đọc được như luật kinh doanh: khách im lặng quá 97 ngày và gắn bó chưa quá 25,6 tháng có xác suất rời bỏ 0,81; khách mới mua trong 18 ngày chỉ 0,10. Đây là loại kết quả có thể **trao cho nhân viên bán hàng**.
- AUC trên test: logistic 0,752, Naive Bayes 0,735, rừng 0,741, cây 0,691, k-NN 0,711. Chênh lệch giữa logistic, NB và rừng nhỏ so với độ nhiễu của 720 khách test; không nên kết luận "logistic thắng rừng". Điều đúng là: **thuật toán phức tạp hơn không tự động tốt hơn**, nhất là khi quy luật vốn đơn giản và dữ liệu vài nghìn dòng.
- Rừng: AUC train 0,847 so với test 0,741: khoảng cách này là dấu hiệu quá khớp.
- Ngưỡng 0,5 bắt được rất ít người rời bỏ (recall 0,17-0,38) vì chỉ khoảng 20% khách rời bỏ; vấn đề ngưỡng ở 2.6-2.7.
- Khi tăng độ sâu cây từ 3 lên 20, AUC train tăng 0,732 → 0,990 trong khi AUC test **giảm** 0,691 → 0,587. Đó là quá khớp bằng số.

### 2.4. Bias–variance, overfitting và regularization

#### 2.4.1. Vì sao có hiện tượng quá khớp

Dữ liệu = quy luật thật + nhiễu ngẫu nhiên. Mô hình quá linh hoạt "học" cả nhiễu của tập train; sang dữ liệu mới nhiễu khác nên dự đoán kém. Sai số kỳ vọng tại một điểm phân rã (Geman và cộng sự, 1992):

$$E[(y-\hat f(x))^2]=\underbrace{\big(E[\hat f(x)]-f(x)\big)^2}_{\text{bias}^2}+\underbrace{\operatorname{Var}[\hat f(x)]}_{\text{phương sai}}+\underbrace{\sigma^2}_{\text{nhiễu không giảm được}}$$

**Bias** là sai lệch hệ thống do mô hình quá đơn giản (đường thẳng cho dữ liệu cong). **Phương sai** là độ dao động của mô hình khi dữ liệu train đổi. Phức tạp tăng → bias giảm, phương sai tăng; đáy của sai số kiểm định nằm ở điểm cân bằng.

```
Sai số
  │ \                       /  ← sai số kiểm định (test)
  │  \          ___        /
  │   \________/   \______/
  │    \  (bias² giảm)  (variance tăng)
  │     \______ sai số train luôn giảm
  └────────────────────────────────► độ phức tạp mô hình
   thiếu khớp (underfit)    quá khớp (overfit)
```

#### 2.4.2. Mô phỏng: hồi quy đa thức, hàm thật $\sin(2\pi x)$, nhiễu $\sigma=0{,}3$

Lặp 300 lần: sinh bộ dữ liệu 30 điểm, khớp đa thức bậc $d$, đo bias² và phương sai trên 50 điểm lưới. **Ridge** (regularization L2) thêm phạt $\lambda\|\beta\|^2$ để kéo hệ số về gần 0, đổi một ít bias lấy giảm phương sai đáng kể:

$$\hat\beta_{\text{ridge}}=(X^\top X+\lambda I)^{-1}X^\top y$$

```python
import numpy as np
# ===== Bias-variance: hồi quy đa thức, hàm thật sin(2πx), nhiễu σ=0.3, n=30 =====
f = lambda x: np.sin(2*np.pi*x); sigma = 0.3; n = 30
xg = np.linspace(0.0, 1.0, 50)
def design(x, d): return np.vander(2*x-1, d+1, increasing=True)      # chuẩn hóa x về [-1,1]
def fit(x, y, d, lam=0.0):
    A = design(x, d); R = lam*np.eye(d+1); R[0, 0] = 0
    return np.linalg.solve(A.T@A + R, A.T@y)
rng = np.random.default_rng(42); S = 300
print("== Bias²–Variance theo bậc đa thức (300 bộ dữ liệu, n=30) ==")
print("bậc | bias²  | var    | sai số kiểm định kỳ vọng (bias²+var+σ²) | train MSE TB")
for d in [1, 3, 5, 9, 12]:
    preds = []; trmse = []
    for _ in range(S):
        x = np.linspace(0, 1, n); y = f(x)+rng.normal(0, sigma, n); b = fit(x, y, d)
        preds.append(design(xg, d)@b); trmse.append(np.mean((design(x, d)@b-y)**2))
    P = np.array(preds); bias2 = np.mean((P.mean(0)-f(xg))**2); var = np.mean(P.var(0))
    print(f"{d:3d} | {bias2:.4f} | {var:.4f} | {bias2+var+sigma**2:.4f}  | {np.mean(trmse):.4f}")
print("\n== Ridge (bậc 12) theo λ ==")
for lam in [0, 1e-4, 1e-2, 1e-1, 1, 10]:
    preds = []; 
    rng2 = np.random.default_rng(42)
    for _ in range(S):
        x = np.linspace(0, 1, n); y = f(x)+rng2.normal(0, sigma, n); preds.append(design(xg, 12)@fit(x, y, 12, lam))
    P = np.array(preds); bias2 = np.mean((P.mean(0)-f(xg))**2); var = np.mean(P.var(0))
    print(f"λ={lam:<7g} bias²={bias2:.4f} var={var:.4f} tổng={bias2+var:.4f}")
```

```
== Bias²–Variance theo bậc đa thức (300 bộ dữ liệu, n=30) ==
bậc | bias²  | var    | sai số kiểm định kỳ vọng (bias²+var+σ²) | train MSE TB
  1 | 0.2107 | 0.0060 | 0.3067  | 0.3049
  3 | 0.0053 | 0.0114 | 0.1067  | 0.0838
  5 | 0.0002 | 0.0173 | 0.1075  | 0.0724
  9 | 0.0000 | 0.0282 | 0.1182  | 0.0612
 12 | 0.0002 | 0.0381 | 0.1282  | 0.0519

== Ridge (bậc 12) theo λ ==
λ=0       bias²=0.0000 var=0.0400 tổng=0.0400
λ=0.0001  bias²=0.0000 var=0.0264 tổng=0.0264
λ=0.01    bias²=0.0015 var=0.0188 tổng=0.0203
λ=0.1     bias²=0.0127 var=0.0148 tổng=0.0275
λ=1       bias²=0.0753 var=0.0102 tổng=0.0855
λ=10      bias²=0.2651 var=0.0054 tổng=0.2705
```

**Diễn giải**: bậc 1 bias² 0,2107 (thiếu khớp), bậc 3 chạm đáy sai số kỳ vọng 0,1067 (≈ σ² = 0,09 cộng bias² và phương sai nhỏ). Bậc 12 có bias² gần 0 nhưng phương sai 0,0381 và train MSE (0,0519) thấp nhất: **train MSE giảm đều theo độ phức tạp, nên không bao giờ dùng nó để chọn mô hình**. Với bậc 12, ridge λ = 0,01 giảm tổng (bias²+phương sai) từ 0,0400 xuống 0,0203, gần một nửa; λ quá lớn (10) làm bias² 0,2651 (thiếu khớp trở lại). Cách chọn λ: cross-validation (mục 2.5). Trong ML ứng dụng, regularization xuất hiện dưới nhiều tên: L2 ở logistic (`lam` trong mã), giới hạn độ sâu và số mẫu lá ở cây, tăng $k$ ở k-NN, trung bình nhiều cây ở rừng.

### 2.5. Cross-validation: đánh giá khi dữ liệu ít

Một lần chia train/test duy nhất cho kết quả phụ thuộc may rủi của lần chia. **k-fold cross-validation** (Stone, 1974): chia dữ liệu train thành $k$ phần phân tầng (giữ tỉ lệ dương như nhau), luân phiên dùng một phần làm kiểm định, $k-1$ phần còn lại để học, lấy trung bình điểm. Dùng để **chọn siêu tham số** (độ sâu cây, $k$ của k-NN, $\lambda$) mà không đụng tập test; test chỉ dùng **một lần cuối**. Với dữ liệu có thứ tự thời gian, dùng chia theo thời gian (xem 03, mục 2.4), không xáo trộn.

```python
import numpy as np, itertools
from common import *; from models import *
X, y, names = make_customers(); Xtr, ytr, Xte, yte = split(X, y)

# --- 1. Cross-validation 5-fold phân tầng để chọn độ sâu cây và k của kNN (chỉ dùng tập train) ---
def strat_folds(y, k=5, seed=3):
    rng = np.random.default_rng(seed); folds = [[] for _ in range(k)]
    for c in (0, 1):
        idx = rng.permutation(np.where(y == c)[0])
        for i, j in enumerate(idx): folds[i % k].append(j)
    return [np.array(f) for f in folds]
def cv_auc(make, X, y, k=5):
    fo = strat_folds(y, k); s = []
    for i in range(k):
        va = fo[i]; tr = np.concatenate([fo[j] for j in range(k) if j != i])
        s.append(auc(y[va], make().fit(X[tr], y[tr]).predict_proba(X[va])))
    return np.mean(s), np.std(s, ddof=1)
print("== CV 5-fold (train) ==")
for d in [1, 2, 3, 4, 6, 10]:
    m, s = cv_auc(lambda: Tree(d, 10), Xtr, ytr); print(f"cây depth={d:2d}: AUC {m:.3f} ± {s:.3f}")
for k in [5, 15, 31, 61, 101]:
    m, s = cv_auc(lambda: KNN(k), Xtr, ytr); print(f"kNN k={k:3d}: AUC {m:.3f} ± {s:.3f}")

# --- 2. Ma trận nhầm lẫn và ngưỡng, ROC (logistic) ---
lg = Logit(1.0).fit(Xtr, ytr); p = lg.predict_proba(Xte)
print("\n== Logistic: ngưỡng ==  AUC test", round(auc(yte, p), 3))
for th in [0.5, 0.35, 0.25, 0.2, 0.15]:
    pred = (p >= th).astype(int); tp, fp, fn, tn = confusion(yte, pred); P, R, F, A = prf(yte, pred)
    print(f"th={th:.2f} TP={tp} FP={fp} FN={fn} TN={tn} | P={P:.2f} R={R:.2f} F1={F:.2f} Acc={A:.3f} | gắn cờ {pred.sum()}")
# ROC điểm
for th in [0.6, 0.4, 0.3, 0.2, 0.1]:
    pred = p >= th; print(f"ROC th={th}: TPR={(pred&(yte==1)).sum()/(yte==1).sum():.3f} FPR={(pred&(yte==0)).sum()/(yte==0).sum():.3f}")
print("baseline luôn đoán 'không rời bỏ': Acc =", round(1-yte.mean(), 3))

# --- 3. Mất cân bằng lớp: dữ liệu hiếm (b0 = -3.3) ---
Xr, yr, _ = make_customers(n=6000, seed=21, b0=-3.3); Xa, ya, Xb, yb = split(Xr, yr, seed=5)
print("\n== Mất cân bằng: tỉ lệ dương", round(yr.mean(), 3), "| test dương", int(yb.sum()), "/", len(yb))
def report(tag, p, th=0.5):
    P, R, F, A = prf(yb, (p >= th).astype(int)); print(f"{tag:34s} AUC {auc(yb,p):.3f} | th={th:.3f} P={P:.2f} R={R:.2f} F1={F:.2f} Acc={A:.3f}")
m0 = Logit(1.0).fit(Xa, ya); report("không xử lý, ngưỡng 0.5", m0.predict_proba(Xb))
w = np.where(ya == 1, (1-ya.mean())/ya.mean(), 1.0)
m1 = Logit(1.0).fit(Xa, ya, sw=w); report("trọng số lớp (cân bằng), ngưỡng 0.5", m1.predict_proba(Xb))
report("không xử lý, ngưỡng = tỉ lệ dương", m0.predict_proba(Xb), th=ya.mean())
rng = np.random.default_rng(1); pos = np.where(ya == 1)[0]; neg = rng.choice(np.where(ya == 0)[0], len(pos), replace=False)
ii = np.concatenate([pos, neg]); m2 = Logit(1.0).fit(Xa[ii], ya[ii]); report("undersampling âm = dương, ngưỡng 0.5", m2.predict_proba(Xb))
print("luôn đoán 'âm': Acc =", round(1-yb.mean(), 3))

# --- 4. Feature importance: hoán vị (permutation) trên test, rừng ngẫu nhiên ---
rf = Forest().fit(Xtr, ytr); base = auc(yte, rf.predict_proba(Xte)); rng = np.random.default_rng(5)
print("\n== Permutation importance (rừng), AUC gốc", round(base, 3))
imp = []
for j in range(X.shape[1]):
    d = []
    for _ in range(10):
        Xp = Xte.copy(); Xp[:, j] = rng.permutation(Xp[:, j]); d.append(base - auc(yte, rf.predict_proba(Xp)))
    imp.append(np.mean(d))
for j in np.argsort(imp)[::-1]: print(f"{names[j]:10s} ΔAUC = {imp[j]:+.3f}")

# --- 5. Shapley chính xác cho 1 khách (logistic, 6 đặc trưng, nền = 300 khách train) ---
from math import factorial
def shapley(f, x, bg):
    d = len(x); phi = np.zeros(d)
    def v(S):
        Z = bg.copy()
        for j in S: Z[:, j] = x[j]
        return f(Z).mean()
    cache = {}
    def vv(S):
        S = tuple(sorted(S))
        if S not in cache: cache[S] = v(S)
        return cache[S]
    for j in range(d):
        others = [k for k in range(d) if k != j]
        for r in range(d):
            for S in itertools.combinations(others, r):
                wgt = factorial(r)*factorial(d-r-1)/factorial(d)
                phi[j] += wgt*(vv(S+(j,)) - vv(S))
    return phi, vv(()), vv(tuple(range(d)))
bg = Xtr[:300]; i0 = int(np.argmax(p)); x = Xte[i0]
phi, base_v, fx = shapley(lg.predict_proba, x, bg)
print("\n== Shapley chính xác, khách có xác suất cao nhất ==")
print("x =", dict(zip(names, np.round(x, 1))))
print("E[f] =", round(base_v, 4), " f(x) =", round(fx, 4), " tổng phi =", round(phi.sum(), 4), " E[f]+Σphi =", round(base_v+phi.sum(), 4))
for j in np.argsort(-np.abs(phi)): print(f"{names[j]:10s} phi = {phi[j]:+.4f}")
```

Kết quả (đã chạy):

```
== CV 5-fold (train) ==
cây depth= 1: AUC 0.635 ± 0.023
cây depth= 2: AUC 0.687 ± 0.045
cây depth= 3: AUC 0.713 ± 0.045
cây depth= 4: AUC 0.725 ± 0.049
cây depth= 6: AUC 0.728 ± 0.048
cây depth=10: AUC 0.699 ± 0.047
kNN k=  5: AUC 0.668 ± 0.035
kNN k= 15: AUC 0.703 ± 0.034
kNN k= 31: AUC 0.724 ± 0.029
kNN k= 61: AUC 0.745 ± 0.032
kNN k=101: AUC 0.745 ± 0.040

== Logistic: ngưỡng ==  AUC test 0.752
th=0.50 TP=32 FP=28 FN=106 TN=554 | P=0.53 R=0.23 F1=0.32 Acc=0.814 | gắn cờ 60
th=0.35 TP=55 FP=63 FN=83 TN=519 | P=0.47 R=0.40 F1=0.43 Acc=0.797 | gắn cờ 118
th=0.25 TP=80 FP=122 FN=58 TN=460 | P=0.40 R=0.58 F1=0.47 Acc=0.750 | gắn cờ 202
th=0.20 TP=90 FP=172 FN=48 TN=410 | P=0.34 R=0.65 F1=0.45 Acc=0.694 | gắn cờ 262
th=0.15 TP=104 FP=246 FN=34 TN=336 | P=0.30 R=0.75 F1=0.43 Acc=0.611 | gắn cờ 350
ROC th=0.6: TPR=0.181 FPR=0.033
ROC th=0.4: TPR=0.348 FPR=0.079
ROC th=0.3: TPR=0.507 FPR=0.148
ROC th=0.2: TPR=0.652 FPR=0.296
ROC th=0.1: TPR=0.891 FPR=0.624
baseline luôn đoán 'không rời bỏ': Acc = 0.808

== Mất cân bằng: tỉ lệ dương 0.041 | test dương 73 / 1800
không xử lý, ngưỡng 0.5            AUC 0.858 | th=0.500 P=0.78 R=0.10 F1=0.17 Acc=0.962
trọng số lớp (cân bằng), ngưỡng 0.5 AUC 0.857 | th=0.500 P=0.13 R=0.78 F1=0.23 Acc=0.784
không xử lý, ngưỡng = tỉ lệ dương  AUC 0.858 | th=0.041 P=0.14 R=0.82 F1=0.23 Acc=0.783
undersampling âm = dương, ngưỡng 0.5 AUC 0.857 | th=0.500 P=0.12 R=0.78 F1=0.22 Acc=0.769
luôn đoán 'âm': Acc = 0.959

== Permutation importance (rừng), AUC gốc 0.741
recency    ΔAUC = +0.152
frequency  ΔAUC = +0.054
complaint  ΔAUC = +0.027
promo      ΔAUC = +0.020
tenure     ΔAUC = +0.012
monetary   ΔAUC = +0.006

== Shapley chính xác, khách có xác suất cao nhất ==
x = {'recency': 146.9, 'frequency': 4.0, 'monetary': 804.2, 'tenure': 3.3, 'promo': 0.0, 'complaint': 1.0}
E[f] = 0.2078  f(x) = 0.9543  tổng phi = 0.7466  E[f]+Σphi = 0.9543
recency    phi = +0.5606
complaint  phi = +0.1205
frequency  phi = +0.0636
tenure     phi = +0.0512
promo      phi = -0.0302
monetary   phi = -0.0192
```

**Diễn giải CV**: cây có AUC CV cao nhất ở độ sâu 6 (0,728) và 4 (0,725), rơi xuống 0,699 ở độ sâu 10; k-NN cải thiện đến k = 61-101 (0,745). Độ lệch chuẩn giữa các fold (0,03-0,05) cho biết chênh 0,01 giữa hai cấu hình **không có ý nghĩa**. Quy tắc thực dụng: chọn mô hình đơn giản nhất nằm trong 1 độ lệch chuẩn của mô hình tốt nhất.

### 2.6. Chỉ số đánh giá phân loại

#### 2.6.1. Ma trận nhầm lẫn và vì sao "độ chính xác" không đủ

|  | Dự đoán dương | Dự đoán âm |
|---|---|---|
| **Thật dương** | TP (bắt đúng) | FN (bỏ sót) |
| **Thật âm** | FP (báo nhầm) | TN |

$$\text{Precision}=\frac{TP}{TP+FP},\quad \text{Recall}=\frac{TP}{TP+FN},\quad F_1=\frac{2PR}{P+R},\quad \text{Accuracy}=\frac{TP+TN}{n}$$

Precision trả lời "trong số khách tôi gắn cờ, bao nhiêu thật sự rời bỏ" (tiền voucher không phí). Recall trả lời "trong số thật sự rời bỏ, tôi bắt được bao nhiêu" (doanh thu không mất). $F_1$ là trung bình điều hòa nên chỉ cao khi cả hai cùng cao. Accuracy đánh lừa khi lớp lệch: trong dữ liệu test, "luôn đoán không rời bỏ" đạt accuracy 0,808, **ngang mô hình ở ngưỡng 0,5 (0,814) và cao hơn mọi ngưỡng thấp hơn trong bảng dưới** dù vô dụng về kinh doanh.

Logistic trên 720 khách test (138 người rời bỏ), quét ngưỡng:

| Ngưỡng | TP | FP | FN | TN | Precision | Recall | F1 | Accuracy | Số cờ |
|---|---|---|---|---|---|---|---|---|---|
| 0,50 | 32 | 28 | 106 | 554 | 0,53 | 0,23 | 0,32 | 0,814 | 60 |
| 0,35 | 55 | 63 | 83 | 519 | 0,47 | 0,40 | 0,43 | 0,797 | 118 |
| 0,25 | 80 | 122 | 58 | 460 | 0,40 | 0,58 | 0,47 | 0,750 | 202 |
| 0,20 | 90 | 172 | 48 | 410 | 0,34 | 0,65 | 0,45 | 0,694 | 262 |
| 0,15 | 104 | 246 | 34 | 336 | 0,30 | 0,75 | 0,43 | 0,611 | 350 |

Ngưỡng tối ưu nằm quanh 0,25 theo $F_1$, **nhưng ngưỡng đúng là ngưỡng theo chi phí** (xem 2.6.3), không phải theo $F_1$ hay 0,5.

#### 2.6.2. ROC và AUC

Quét mọi ngưỡng, vẽ **TPR (=recall)** theo **FPR** $=FP/(FP+TN)$: đó là đường ROC (từ lý thuyết phát hiện tín hiệu, Green và Swets, 1966). **AUC** là diện tích dưới đường, và có nghĩa trực quan: **xác suất một khách rời bỏ được chấm điểm cao hơn một khách không rời bỏ chọn ngẫu nhiên** (hàm `auc` trong mã tính đúng theo cách xếp hạng này). AUC = 0,5 là đoán bừa, 1 là hoàn hảo. Với logistic: ngưỡng 0,3 cho TPR 0,507, FPR 0,148; ngưỡng 0,2 cho TPR 0,652, FPR 0,296. AUC chỉ đánh giá **thứ hạng**, không nói gì về việc chọn ngưỡng hay xác suất có đúng (calibration, xem 03, mục 2.7.4).

#### 2.6.3. Chọn ngưỡng theo tiền

Gắn cờ một khách tốn $C$ (voucher), nếu khách thật sự sắp rời bỏ và ưu đãi giữ được với xác suất $s$, ta giữ lại giá trị $V$. Gắn cờ có lãi khi $p\cdot s\cdot V>C$, tức $p>p^*=C/(sV)$. Ví dụ $C=40$ nghìn, $s=0{,}4$, $V=300$ nghìn: $p^*=40/(0{,}4\times300)=0{,}333$. Đây là lý do 0,5 hầu như không bao giờ là ngưỡng đúng (chi tiết 03, mục 2.10).

### 2.7. Mất cân bằng lớp

Khi sự kiện hiếm (gian lận, rời bỏ trong khách VIP), mô hình học được "luôn đoán số đông" đã đạt accuracy rất cao. Dưới đây dữ liệu hiếm (4,1% dương, 6.000 khách; trong test 1.800 khách chỉ có 73 người dương). Các cách xử lý:

| Cách | Nguyên lý | Lưu ý |
|---|---|---|
| Đổi ngưỡng | AUC/thứ hạng không đổi; chỉ chọn lại điểm cắt | Rẻ nhất, thường đủ |
| Trọng số lớp | Mẫu dương nặng hơn trong hàm mất mát | Xác suất bị đẩy lên, cần hiệu chỉnh lại nếu dùng làm xác suất |
| Undersampling | Bỏ bớt mẫu âm cho cân bằng | Mất dữ liệu |
| Oversampling/SMOTE | Nhân bản/tạo mẫu dương tổng hợp | Dễ quá khớp, phải làm **sau** khi chia train/test |

Kết quả đã chạy (phần "Mất cân bằng" trong đầu ra ở 2.5):

| Cách | AUC | Precision | Recall | Accuracy |
|---|---|---|---|---|
| Không xử lý, ngưỡng 0,5 | 0,858 | 0,78 | 0,10 | 0,962 |
| Trọng số lớp, ngưỡng 0,5 | 0,857 | 0,13 | 0,78 | 0,784 |
| Không xử lý, ngưỡng = 4,1% | 0,858 | 0,14 | 0,82 | 0,783 |
| Undersampling, ngưỡng 0,5 | 0,857 | 0,12 | 0,78 | 0,769 |
| Luôn đoán "âm" | - | - | 0 | 0,959 |

**Diễn giải**: AUC gần như không đổi (0,857-0,858): cả bốn cách đều **xếp hạng** như nhau; chúng chỉ khác nhau ở điểm cắt. "Mô hình chính xác 96,2%" thua cả mô hình ngu "luôn đoán âm" (95,9%) về ý nghĩa: bắt được 10% người thật sự dương. Cách rẻ nhất (hạ ngưỡng về gần tỉ lệ dương) cho kết quả tương đương trọng số lớp. Kết hợp lựa chọn với chi phí FN/FP thật.

### 2.8. Giải thích mô hình

**Vấn đề**: nhân viên và chủ doanh nghiệp không dùng thứ họ không hiểu; luật (và đạo đức) cũng đòi giải thích khi quyết định ảnh hưởng đến cá nhân.

- **Hệ số/luật** (logistic, cây): giải thích nội tại.
- **Permutation importance**: xáo trộn ngẫu nhiên một cột trong tập test và đo AUC giảm bao nhiêu; giảm càng nhiều, đặc trưng càng quan trọng. Mô hình-agnostic. Cẩn trọng khi hai đặc trưng tương quan mạnh (xáo một cột, mô hình lấy thông tin từ cột kia, đánh giá thấp cả hai). Tập quan trọng toàn cục, không nói về từng khách.
- **SHAP** (Lundberg và Lee, 2017): dựa trên **giá trị Shapley** của lý thuyết trò chơi hợp tác (Shapley, 1953). Coi mỗi đặc trưng là một người chơi, "giải thưởng" là chênh lệch giữa dự đoán cho khách này và dự đoán trung bình. Phần của đặc trưng $j$ là trung bình đóng góp biên của nó qua mọi thứ tự thêm đặc trưng:

$$\phi_j=\sum_{S\subseteq N\setminus\{j\}}\frac{|S|!\,(d-|S|-1)!}{d!}\big[v(S\cup\{j\})-v(S)\big]$$

Tính chất đẹp: **cộng được**, $f(x)=E[f]+\sum_j\phi_j$. Với $d$ đặc trưng cần $2^d$ tổ hợp nên thư viện dùng xấp xỉ; ở $d=6$ ta tính chính xác bằng enumeration (mã đã chạy ở 2.5, hàm `shapley`; $v(S)$ = dự đoán trung bình khi cố định các đặc trưng trong $S$ bằng giá trị của khách và lấy ngẫu nhiên phần còn lại từ 300 khách nền). SHAP cho giải thích theo **tương quan trong mô hình**, không phải nhân quả (muốn nhân quả, xem 08).

Kết quả: permutation importance của rừng: recency +0,152, frequency +0,054, complaint +0,027, promo +0,020, tenure +0,012, monetary +0,006 (ΔAUC; recency chi phối). Với khách có xác suất cao nhất: trung bình nền $E[f]=0{,}2078$, dự đoán $f(x)=0{,}9543$, tổng $\phi=0{,}7466$ (cộng khớp, $0{,}2078+0{,}7466=0{,}9544$, sai lệch làm tròn). Đóng góp: recency (146,9 ngày) +0,5606, khiếu nại +0,1205, frequency +0,0636, tenure +0,0512, promo -0,0302, monetary -0,0192. Câu giải thích cho nhân viên: "Khách này chỉ mua 4 đơn và đã 147 ngày chưa quay lại; chính khoảng im lặng đó đóng góp phần lớn khả năng rời bỏ, và việc từng khiếu nại làm tăng thêm."

### 2.9. Phân cụm (Clustering)

#### 2.9.1. Vấn đề và RFM

Không có nhãn "khách thuộc nhóm nào", ta muốn máy tự gom khách giống nhau để **đối xử khác nhau** (chăm VIP khác khách ngủ đông). Đầu vào kinh điển là **RFM**: Recency (lần mua gần nhất), Frequency (số lần mua), Monetary (tổng chi tiêu). Nguồn gốc từ bán hàng trực tiếp (catalog) những năm 1960-1980; hợp SME vì tính được từ hóa đơn/POS (xem `../2-marketing-management/03-customer-life-time-value.md` về CLV).

#### 2.9.2. k-means: nguyên lý

Bài toán: chia $n$ điểm thành $k$ cụm sao cho tổng bình phương khoảng cách tới tâm cụm (**inertia**, WCSS) nhỏ nhất:

$$\min\sum_{j=1}^{k}\sum_{x_i\in C_j}\|x_i-\mu_j\|^2$$

Thuật toán Lloyd lặp hai bước: (1) gán mỗi điểm vào tâm gần nhất; (2) cập nhật tâm = trung bình cụm; dừng khi tâm không đổi. Mỗi bước không làm inertia tăng nên chắc chắn hội tụ, nhưng chỉ tới **cực tiểu cục bộ** phụ thuộc điểm khởi tạo, nên (a) khởi tạo **k-means++** (chọn tâm ban đầu xa nhau) và (b) chạy nhiều lần lấy kết quả tốt nhất (`n_init`). Giới hạn: giả định cụm dạng cầu cùng cỡ, nhạy với ngoại lệ, bắt buộc đặc trưng đã **log + chuẩn hóa**.

#### 2.9.3. Chọn $k$: elbow và silhouette

- **Elbow**: vẽ inertia theo $k$; inertia luôn giảm khi tăng $k$ (tại $k=n$ bằng 0), nên tìm "khuỷu tay" nơi lợi ích giảm nhanh chuyển sang chậm.
- **Silhouette** (Rousseeuw, 1987): với mỗi điểm, $a$ = khoảng cách trung bình tới cùng cụm, $b$ = khoảng cách trung bình tới cụm gần nhất khác; $s=(b-a)/\max(a,b)\in[-1,1]$; trung bình càng gần 1 càng tách bạch.
- Cả hai chỉ là gợi ý. **Tiêu chí cuối là hành động được**: có chiến dịch/đối xử riêng cho từng nhóm không?

```python
import numpy as np
# ---------- Dữ liệu RFM giả lập (giả định minh họa): 4 nhóm ẩn, 1.300 khách ----------
def make_rfm(seed=2026):
    rng = np.random.default_rng(seed)
    spec = [(300, 12, 8.0, 3500), (520, 45, 2.5, 900), (380, 160, 0.8, 500), (100, 35, 0.5, 4000)]
    R, F, M, G = [], [], [], []
    for g, (m, r, lam, mo) in enumerate(spec):
        R.append(np.exp(np.log(r)+rng.normal(0, 0.45, m)))            # recency: ngày
        F.append(1+rng.poisson(lam, m))                                # frequency: số đơn/12 tháng
        M.append(np.exp(np.log(mo)+rng.normal(0, 0.45, m)))            # monetary: nghìn VND/12 tháng
        G += [g]*m
    return np.column_stack([np.concatenate(R), np.concatenate(F), np.concatenate(M)]), np.array(G)

# ---------- k-means tự cài đặt (Lloyd + khởi tạo k-means++) ----------
def kmeans(X, k, n_init=10, seed=0, iters=100):
    rng = np.random.default_rng(seed); best = None
    for _ in range(n_init):
        C = [X[rng.integers(len(X))]]
        for _ in range(1, k):                                          # k-means++: ưu tiên điểm xa tâm hiện có
            d2 = np.min(((X[:, None]-np.array(C)[None])**2).sum(-1), axis=1); C.append(X[rng.choice(len(X), p=d2/d2.sum())])
        C = np.array(C)
        for _ in range(iters):
            lab = np.argmin(((X[:, None]-C[None])**2).sum(-1), axis=1)
            Cn = np.array([X[lab == j].mean(0) if (lab == j).any() else C[j] for j in range(k)])
            if np.allclose(Cn, C): break
            C = Cn
        inertia = ((X-C[lab])**2).sum()
        if best is None or inertia < best[0]: best = (inertia, lab, C)
    return best

def silhouette(X, lab):
    D = np.sqrt(((X[:, None]-X[None])**2).sum(-1)); s = []
    ks = np.unique(lab)
    for i in range(len(X)):
        same = lab == lab[i]; 
        a = D[i, same].sum()/max(same.sum()-1, 1)
        b = min(D[i, lab == c].mean() for c in ks if c != lab[i])
        s.append(0 if same.sum() == 1 else (b-a)/max(a, b))
    return np.mean(s)

if __name__ == "__main__":
    X, G = make_rfm(); print("n =", len(X), "| nhóm thật:", np.bincount(G))
    Z = np.log1p(X); Z = (Z-Z.mean(0))/Z.std(0)
    print("\nk | inertia | silhouette")
    for k in range(1, 9):
        ine, lab, C = kmeans(Z, k)
        print(f"{k} | {ine:8.1f} | " + (f"{silhouette(Z, lab):.3f}" if k > 1 else "-"))
    k = 4; ine, lab, C = kmeans(Z, k)
    print("\n== k=4: hồ sơ cụm (đơn vị gốc) ==")
    tot = X[:, 2].sum()
    for j in np.argsort([X[lab == c, 0].mean() for c in range(k)]):
        m = lab == j
        print(f"cụm {j}: n={m.sum():4d} ({m.mean()*100:4.1f}%) R={X[m,0].mean():6.1f} ngày | F={X[m,1].mean():4.1f} đơn | M={X[m,2].mean():7.0f} nghìn | doanh thu {X[m,2].sum()/tot*100:4.1f}% | nhóm thật chiếm ưu thế {np.bincount(G[m], minlength=4)}")
```

```
n = 1300 | nhóm thật: [300 520 380 100]

k | inertia | silhouette
1 |   3900.0 | -
2 |   1865.2 | 0.467
3 |   1211.9 | 0.399
4 |    878.9 | 0.428
5 |    778.4 | 0.363
6 |    715.0 | 0.324
7 |    659.5 | 0.307
8 |    605.7 | 0.259

== k=4: hồ sơ cụm (đơn vị gốc) ==
cụm 1: n= 303 (23.3%) R=  14.1 ngày | F= 9.2 đơn | M=   3779 nghìn | doanh thu 50.5% | nhóm thật chiếm ưu thế [297   6   0   0]
cụm 3: n= 160 (12.3%) R=  38.2 ngày | F= 1.6 đơn | M=   3138 nghìn | doanh thu 22.1% | nhóm thật chiếm ưu thế [  1  57   2 100]
cụm 2: n= 442 (34.0%) R=  51.7 ngày | F= 4.0 đơn | M=    917 nghìn | doanh thu 17.9% | nhóm thật chiếm ưu thế [  2 423  17   0]
cụm 0: n= 395 (30.4%) R= 171.0 ngày | F= 1.7 đơn | M=    549 nghìn | doanh thu  9.6% | nhóm thật chiếm ưu thế [  0  34 361   0]
```

**Diễn giải**: inertia gãy mạnh từ k=1→2→3→4 (3.900 → 1.865 → 1.212 → 879) rồi chậm lại (778 ở k=5): khuỷu tay quanh k=3-4. Silhouette cao nhất ở k=2 (0,467, tách "VIP" với "còn lại"), k=4 đạt 0,428. Số liệu không cho một đáp án duy nhất; ta chọn **k=4 vì cho 4 nhóm hành động khác nhau**:

| Cụm | Quy mô | R (ngày) | F (đơn) | M (nghìn VND/năm) | % doanh thu | Gọi tên và hành động |
|---|---|---|---|---|---|---|
| 1 | 303 (23,3%) | 14,1 | 9,2 | 3.779 | 50,5% | Trung thành: chăm sóc riêng, ưu tiên sản phẩm mới, không giảm giá vô cớ |
| 3 | 160 (12,3%) | 38,2 | 1,6 | 3.138 | 22,1% | Mua ít nhưng đơn lớn (quà, doanh nghiệp): chào combo, nhắc đúng dịp |
| 2 | 442 (34,0%) | 51,7 | 4,0 | 917 | 17,9% | Thường xuyên vừa: kích tăng giá trị đơn, đăng ký định kỳ |
| 0 | 395 (30,4%) | 171,0 | 1,7 | 549 | 9,6% | Ngủ đông: chiến dịch kéo quay lại có giới hạn ngân sách |

Cụm 1 chỉ chiếm 23% khách nhưng 50,5% doanh thu: đúng tinh thần Pareto. Cột "nhóm thật chiếm ưu thế" (4 nhóm ẩn dùng để sinh dữ liệu) cho thấy k-means tìm lại gần đúng cấu trúc (297/303, 423/442, 361/395) nhưng nhóm "đơn lớn hiếm" bị lẫn 57 khách của nhóm thường xuyên vừa: dữ liệu thật còn lộn xộn hơn thế, **nhãn cụm là giả thuyết kinh doanh, không phải sự thật**.

#### 2.9.4. Phân cụm phân cấp và các thuật toán khác (khái niệm)

**Hierarchical (agglomerative)**: bắt đầu mỗi điểm một cụm, lần lượt gộp hai cụm gần nhất (đo bằng liên kết đơn, đầy đủ, trung bình hoặc Ward) đến khi còn một cụm; kết quả là cây **dendrogram** để cắt ở độ cao mong muốn, không cần chọn $k$ trước, nhưng tốn $O(n^2)$ bộ nhớ nên chỉ hợp vài nghìn điểm. **DBSCAN** gom theo mật độ, tự tìm số cụm và đánh dấu ngoại lệ, hợp dữ liệu địa lý. **Gaussian Mixture** cho phép cụm elip và gán "xác suất thuộc cụm". Với SME, k-means + RFM đã đủ cho phần lớn nhu cầu.

### 2.10. Hệ gợi ý (Recommender systems)

#### 2.10.1. Vấn đề

Khách không thể xem hết danh mục; gợi ý đúng món/sản phẩm tăng giá trị đơn và độ gắn bó. Có ba họ phương pháp cốt lõi và một "khung" quan trọng là **dữ liệu ngầm (implicit: mua/không mua)** hay dùng hơn **dữ liệu rõ (explicit: chấm sao)** ở SME vì khách ít khi chấm điểm.

| Phương pháp | Ý tưởng | Cần gì | Điểm mạnh | Điểm yếu |
|---|---|---|---|---|
| Phổ biến (popularity) | Gợi ý món bán chạy nhất chưa mua | Chỉ đơn hàng | Đơn giản, ổn định, xử lý được khách mới | Ai cũng thấy giống nhau; độ phủ thấp |
| CF theo khách (user-based) | Tìm khách giống tôi, gợi ý món họ thích | Ma trận khách-món | Bắt được gu | Tốn khi nhiều khách; thưa |
| CF theo món (item-based) | Món nào hay đi cùng món tôi đã mua | Ma trận khách-món | Mở rộng tốt, ổn định, giải thích được ("mua X thì thường mua Y") | Món mới (cold-start) |
| Dựa trên nội dung (content-based) | Gợi ý món có thuộc tính giống món tôi thích | Thuộc tính món | Không cần dữ liệu người khác; xử lý món mới | Hẹp ("bong bóng"), cần tạo đặc trưng |
| Phân rã ma trận (SVD/factorization) | Học vài "nhân tố ẩn" của khách và món | Ma trận khách-món | Mạnh nhất khi nhiều dữ liệu, bắt được gu ẩn | Hộp đen, cần dữ liệu |

**Độ tương đồng cosine**: coi mỗi khách (hoặc món) là một véc-tơ, đo góc giữa hai véc-tơ:

$$\cos(a,b)=\frac{a\cdot b}{\|a\|\,\|b\|}\in[0,1]\ \text{(với số liệu không âm)}$$

Vì sao cosine chứ không phải khoảng cách: nó chỉ quan tâm **hướng** (gu), không quan tâm độ lớn (khách mua nhiều hay ít). Dự đoán điểm của khách $u$ cho món $j$ theo user-based: $\hat r_{uj}=\sum_v \text{sim}(u,v)\,r_{vj}\big/\sum_v \text{sim}(u,v)$ trên những khách $v$ đã đánh giá món $j$.

#### 2.10.2. Ví dụ tay: 5 khách, 4 món

Ma trận điểm (0 = chưa chấm): An (5,4,0,0), Bình (4,5,1,0), Chi (0,1,5,4), Dung (1,0,4,5), Em (5,0,0,0) với bốn món Cà phê phin, Cold brew, Bánh flan, Trà đào. Em mới chỉ chấm một món; hệ muốn đoán Em có thích Cold brew không. Tính: cosine(An, Em) = 5·5/(√41·5)=0,781; cosine(Bình, Em)=0,617; cosine(Chi, Em)=0. Dự đoán Em-Cold brew = (0,781·4+0,617·5)/(0,781+0,617)=4,441 (Chi có trọng số 0 nên không ảnh hưởng). Item-based: cosine(cột Phin, cột Cold brew)=0,754, trong khi (Phin, Bánh flan)=0,151: món hay được chấm cao bởi cùng nhóm khách thì "gần nhau".

#### 2.10.3. Chạy thật: 400 khách, 24 món, hit-rate@3

Dữ liệu giả lập: 3 "gu" ẩn, mỗi gu thích 8 món; độ phổ biến chung khác nhau. Đánh giá: với mỗi khách có ≥2 món, **giữ lại ngẫu nhiên 1 món đã mua** làm "đáp án", gợi ý 3 món từ phần còn lại; **hit-rate@3** = tỉ lệ khách mà món bị giữ nằm trong 3 gợi ý. (Đánh giá offline thế này chỉ là proxy; chuẩn vàng là thử nghiệm sống, xem 08.)

```python
import numpy as np
# ===== (1) Ví dụ tay 5 khách x 4 món: cosine user-based và item-based =====
items = ["Cà phê phin", "Cold brew", "Bánh flan", "Trà đào"]
R = np.array([[5, 4, 0, 0],      # An
              [4, 5, 1, 0],      # Bình
              [0, 1, 5, 4],      # Chi
              [1, 0, 4, 5],      # Dung
              [5, 0, 0, 0]], float)   # Em (mới, chỉ chấm 1 món)
users = ["An", "Bình", "Chi", "Dung", "Em"]
def cos(a, b): return a@b/(np.linalg.norm(a)*np.linalg.norm(b))
print("cosine(An,Bình) =", round(cos(R[0], R[1]), 3), "| cosine(An,Chi) =", round(cos(R[0], R[2]), 3))
print("cosine(Em,An) =", round(cos(R[4], R[0]), 3), "| cosine(Em,Bình) =", round(cos(R[4], R[1]), 3), "| cosine(Em,Chi) =", round(cos(R[4], R[2]), 3), "| cosine(Em,Dung) =", round(cos(R[4], R[3]), 3))
# user-based: dự đoán điểm Em cho Cold brew = Σ sim*rating / Σ sim (trên những khách đã chấm món đó)
j = 1; num = den = 0
for u in range(4):
    if R[u, j] > 0: s = cos(R[4], R[u]); num += s*R[u, j]; den += s; print(f"  {users[u]}: sim={s:.3f}, chấm {R[u,j]:.0f}")
print("User-based: điểm dự đoán Em-Cold brew =", round(num/den, 3))
# item-based: cosine giữa các cột
print("Item-based cosine(Cà phê phin, Cold brew) =", round(cos(R[:, 0], R[:, 1]), 3), "| (Cà phê phin, Bánh flan) =", round(cos(R[:, 0], R[:, 2]), 3), "| (Cà phê phin, Trà đào) =", round(cos(R[:, 0], R[:, 3]), 3))

# ===== (2) Mô phỏng đơn hàng: 400 khách x 24 món, sở thích 3 "gu" ẩn, đánh giá hit-rate@3 =====
def make_orders(seed=99, U=400, I=24):
    rng = np.random.default_rng(seed)
    gu = rng.integers(0, 3, U)                       # gu của khách
    affin = np.full((3, I), 0.04); 
    for g in range(3): affin[g, g*8:(g+1)*8] = 0.28   # mỗi gu thích 8 món
    pop = np.linspace(1.6, 0.6, I); rng.shuffle(pop)  # độ phổ biến chung
    P = np.clip(affin[gu]*pop, 0, 0.9)
    return (rng.random((U, I)) < P).astype(float), gu, pop
B, gu, pop = make_orders()
print("\nĐơn: mật độ", round(B.mean(), 3), "| số khách có >=2 món:", int((B.sum(1) >= 2).sum()))

def split_holdout(B, seed=5):
    rng = np.random.default_rng(seed); tr = B.copy(); held = {}
    for u in range(len(B)):
        pos = np.where(B[u] == 1)[0]
        if len(pos) >= 2: j = rng.choice(pos); tr[u, j] = 0; held[u] = j
    return tr, held

def recs_pop(tr, u, n=3):
    s = tr.sum(0).astype(float); s[tr[u] == 1] = -1; return np.argsort(-s)[:n]
def cosmat(M):
    nrm = np.linalg.norm(M, axis=1, keepdims=True); nrm[nrm == 0] = 1; Z = M/nrm; return Z@Z.T
def recs_user(tr, u, n=3, k=20, S=None):
    s = S[u].copy(); s[u] = -1; nb = np.argsort(-s)[:k]
    sc = s[nb]@tr[nb]; sc[tr[u] == 1] = -1; return np.argsort(-sc)[:n]
def recs_item(tr, u, n=3, S=None):
    sc = tr[u]@S; sc = sc.copy(); sc[tr[u] == 1] = -1; return np.argsort(-sc)[:n]
def recs_svd(tr, u, n=3, k=3, V=None):
    sc = (tr[u]@V[:, :k])@V[:, :k].T; sc = sc.copy(); sc[tr[u] == 1] = -1; return np.argsort(-sc)[:n]

tr, held = split_holdout(B); users_ev = sorted(held)
Su = cosmat(tr); Si = cosmat(tr.T); Si[np.diag_indices_from(Si)] = 0
U_, s_, Vt = np.linalg.svd(tr, full_matrices=False); V = Vt.T
def hit(fn, subset=None):
    us = users_ev if subset is None else subset
    return np.mean([held[u] in fn(u) for u in us])
print("\n== Hit-rate@3 (giữ lại 1 món mỗi khách, %d khách đánh giá) ==" % len(users_ev))
rnd = np.mean([ (len(set(np.random.default_rng(u).choice(np.where(tr[u]==0)[0], 3, replace=False)) & {held[u]})>0) for u in users_ev])
print(f"Ngẫu nhiên:               {rnd:.3f}")
print(f"Phổ biến (popularity):    {hit(lambda u: recs_pop(tr, u)):.3f}")
print(f"User-based cosine (k=20): {hit(lambda u: recs_user(tr, u, S=Su)):.3f}")
print(f"Item-based cosine:        {hit(lambda u: recs_item(tr, u, S=Si)):.3f}")
print(f"SVD hạng 3 (phân rã):     {hit(lambda u: recs_svd(tr, u, V=V)):.3f}")
print("Phương sai giải thích bởi 3 thành phần đầu:", np.round((s_**2/np.sum(s_**2))[:5], 3))
# Cold-start: khách chỉ còn 1 món trong train (vì đã giữ lại 1 trong 2)
cold = [u for u in users_ev if tr[u].sum() == 1]; warm = [u for u in users_ev if tr[u].sum() >= 3]
print(f"\nCold-ish (còn 1 món, n={len(cold)}): pop {hit(lambda u: recs_pop(tr,u), cold):.3f} | item-based {hit(lambda u: recs_item(tr,u,S=Si), cold):.3f}")
print(f"Warm (>=3 món, n={len(warm)}):    pop {hit(lambda u: recs_pop(tr,u), warm):.3f} | item-based {hit(lambda u: recs_item(tr,u,S=Si), warm):.3f}")
print("Độ phủ (coverage) top-3 popularity:", len({j for u in users_ev for j in recs_pop(tr,u)}), "/ 24 món | item-based:", len({j for u in users_ev for j in recs_item(tr,u,S=Si)}), "/ 24 món")

# ===== (3) Content-based: đặc trưng món (đắng, ngọt, béo, đồ ăn) =====
F = np.array([[0.9, 0.1, 0.2, 0], [0.8, 0.2, 0.1, 0], [0.2, 0.9, 0.7, 0], [0.1, 0.8, 0.3, 0], [0.1, 0.9, 0.9, 1], [0.0, 0.3, 0.4, 1]])
fn = ["Phin đen", "Cold brew", "Bạc xỉu", "Trà đào", "Bánh flan", "Bánh mì que"]
prof = F[[0]].mean(0)                       # khách đã mua Phin đen
sims = [cos(prof, F[j]) for j in range(len(F))]
print("\nContent-based, khách đã mua 'Phin đen':")
for j in np.argsort(sims)[::-1]: print(f"  {fn[j]:12s} cosine={sims[j]:.3f}")
```

```
cosine(An,Bình) = 0.964 | cosine(An,Chi) = 0.096
cosine(Em,An) = 0.781 | cosine(Em,Bình) = 0.617 | cosine(Em,Chi) = 0.0 | cosine(Em,Dung) = 0.154
  An: sim=0.781, chấm 4
  Bình: sim=0.617, chấm 5
  Chi: sim=0.000, chấm 1
User-based: điểm dự đoán Em-Cold brew = 4.441
Item-based cosine(Cà phê phin, Cold brew) = 0.754 | (Cà phê phin, Bánh flan) = 0.151 | (Cà phê phin, Trà đào) = 0.095

Đơn: mật độ 0.13 | số khách có >=2 món: 347

== Hit-rate@3 (giữ lại 1 món mỗi khách, 347 khách đánh giá) ==
Ngẫu nhiên:               0.167
Phổ biến (popularity):    0.216
User-based cosine (k=20): 0.363
Item-based cosine:        0.378
SVD hạng 3 (phân rã):     0.438
Phương sai giải thích bởi 3 thành phần đầu: [0.149 0.091 0.077 0.056 0.053]

Cold-ish (còn 1 món, n=87): pop 0.172 | item-based 0.287
Warm (>=3 món, n=159):    pop 0.252 | item-based 0.396
Độ phủ (coverage) top-3 popularity: 6 / 24 món | item-based: 24 / 24 món

Content-based, khách đã mua 'Phin đen':
  Phin đen     cosine=1.000
  Cold brew    cosine=0.987
  Bạc xỉu      cosine=0.382
  Trà đào      cosine=0.288
  Bánh flan    cosine=0.239
  Bánh mì que  cosine=0.106
```

**Diễn giải**: ngẫu nhiên 0,167, popularity 0,216, user-based 0,363, item-based 0,378, SVD hạng 3 0,438 (3 thành phần đầu giải thích ~32% phương sai, đúng 3 gu ẩn đã dùng để sinh dữ liệu). Với 347 khách đánh giá, sai số chuẩn khoảng ±0,026, nên "item-based hơn user-based" chưa chắc, nhưng "cả hai hơn popularity" thì rõ. **Cold-start** (khách chỉ còn 1 món): popularity 0,172, item-based 0,287; khách có nhiều món cả hai đều tốt hơn (0,252 và 0,396). Độ phủ: popularity chỉ gợi ý 6/24 món, item-based phủ 24/24: gợi ý cá nhân hóa **khai thác được "đuôi dài"** của danh mục. Content-based (cuối đầu ra): khách mua "Phin đen" được gợi ý "Cold brew" (cosine 0,987) trước "Bạc xỉu" (0,382), không cần dữ liệu người khác nên xử lý được món mới.

#### 2.10.4. Cold-start, phân rã ma trận và đánh giá

- **Cold-start** (khách/món mới, chưa có lịch sử): chiến lược: popularity theo ngữ cảnh (khu vực, giờ), hỏi nhanh 2-3 sở thích khi đăng ký, content-based cho món mới, chuyển dần sang CF khi có dữ liệu.
- **Phân rã ma trận** (nổi tiếng nhờ cuộc thi Netflix Prize, Koren, Bell và Volinsky, 2009): xấp xỉ ma trận khách-món bằng tích hai ma trận hạng thấp $R\approx PQ^\top$, mỗi khách/món là véc-tơ vài chiều "nhân tố ẩn" (ví dụ mức thích đắng, thích ngọt). `recs_svd` trong mã dùng SVD trên ma trận nhị phân để minh họa; sản phẩm thật dùng biến thể (ALS, tối ưu bình phương tối thiểu có regularization) cho ma trận thưa.
- **Đánh giá**: ngoại tuyến (RMSE cho điểm sao; hit-rate, precision@k, recall@k, NDCG cho xếp hạng), cộng chỉ số kinh doanh: độ phủ (coverage), độ đa dạng, và quan trọng nhất **tỉ lệ nhấp/mua và giá trị đơn trong thử nghiệm A/B** (08).

---

### 2.11. Khi nào KHÔNG cần ML (và baseline luôn đi trước)

ML có chi phí thật: dữ liệu sạch, người làm, bảo trì, rủi ro pháp lý, và độ phức tạp khiến lỗi khó thấy. Quy tắc: **baseline đơn giản trước, ML chỉ khi vượt baseline đủ để bù chi phí**.

| Tình huống | Nên dùng | Lý do |
|---|---|---|
| Quy tắc rõ, ổn định, có thể viết thành lời (giảm giá khi đơn > 500k) | Quy tắc / bảng tính | ML không thêm thông tin |
| Quyết định hiếm, giá trị lớn, cần có người chịu trách nhiệm (tuyển quản lý, cấp tín dụng lớn) | Phán đoán con người, ML chỉ hỗ trợ | Dữ liệu ít, hậu quả nặng, cần giải thích |
| Dữ liệu dưới vài trăm dòng hoặc nhãn rất ít | Thống kê mô tả, quy tắc, hồi quy đơn giản (06) | ML sẽ quá khớp |
| Mục tiêu là hiểu nguyên nhân hoặc tác động của một hành động | Thử nghiệm A/B (08), không phải mô hình dự đoán | Tương quan ≠ nhân quả |
| Một chỉ số đơn đã dự báo tốt (recency cho churn) | Xếp hạng theo chỉ số đó | Case SME dưới đây cho thấy chênh lệch có thể nhỏ |
| Quy luật đổi liên tục, không có dữ liệu mới có nhãn | Đừng tự động hóa; theo dõi thủ công | Mô hình sẽ lạc hậu |
| Không có quyết định nào đổi dựa trên dự đoán | Không làm | Dự đoán không dùng là chi phí thuần |

**Bài kiểm tra 4 câu** trước khi bắt đầu: (1) quyết định nào sẽ khác đi nếu có dự đoán? (2) lợi ích kinh doanh ước tính hằng năm là bao nhiêu và chi phí xây + vận hành là bao nhiêu? (3) baseline đơn giản đạt bao nhiêu phần trăm lợi ích? (4) ai sở hữu việc giám sát mô hình sau triển khai?

### 2.12. MLOps tối thiểu cho SME

MLOps (vận hành ML) ở SME không cần nền tảng đắt tiền; cần **kỷ luật tối thiểu** để mô hình không âm thầm hỏng:

| Hạng mục | Làm gì | Đủ cho SME |
|---|---|---|
| Phiên bản hóa | Ghi lại phiên bản dữ liệu, mã, siêu tham số, ngày huấn luyện, seed | Một thư mục + file ghi chú/Git |
| Tái lập | Cố định seed, ghi phiên bản thư viện (`requirements.txt`) | Có |
| Đánh giá trước khi bật | So với baseline trên dữ liệu chưa thấy, theo chi phí | Một báo cáo 1 trang |
| Giám sát | Theo dõi phân phối đầu vào (drift), tỉ lệ dương dự đoán, và kết quả thực tế khi có nhãn (xem 03, mục 2.11) | Bảng tính hằng tuần/tháng |
| Huấn luyện lại | Lịch cố định (hằng quý) hoặc khi chỉ số tụt quá ngưỡng | Thủ công, có checklist |
| Ngắt khẩn cấp | Có đường quay về quy tắc cũ | Bắt buộc |
| Trách nhiệm | Một người sở hữu mô hình | Bắt buộc |

### 2.13. Đạo đức, thiên kiến và dữ liệu cá nhân

**Thiên kiến vào từ dữ liệu**: mô hình học từ lịch sử, nên tái tạo định kiến của lịch sử. Vụ công khai nổi tiếng: theo Reuters (Dastin, 10/2018), Amazon từng thử một công cụ chấm hồ sơ tuyển dụng bằng ML từ 2014; theo bài báo, công cụ học từ hồ sơ lịch sử vốn thiên về nam giới và bị báo cáo là hạ điểm hồ sơ chứa từ "women's"; dự án bị ngừng, Amazon nói công cụ chưa bao giờ được tuyển dụng viên dùng để đánh giá ứng viên. Bài học: **đặc trưng gián tiếp (proxy)** như trường học, sở thích có thể thay thế thuộc tính nhạy cảm.

| Rủi ro | Dấu hiệu | Biện pháp |
|---|---|---|
| Thiên kiến lịch sử | Nhãn phản ánh quyết định thiên lệch của con người | Kiểm tra tỉ lệ kết quả theo nhóm; đừng coi nhãn là chân lý |
| Proxy | Đặc trưng tương quan với thuộc tính nhạy cảm | Rà soát đặc trưng; loại hoặc kiểm tra tác động |
| Phản hồi tự củng cố | Gợi ý chỉ thấy cái đã phổ biến | Giữ phần khám phá (ngẫu nhiên có kiểm soát) |
| Thiếu minh bạch | "Hộp đen" ảnh hưởng đến quyền lợi người ta | Giải thích (2.8), có người xem xét lại |
| Dữ liệu cá nhân | Thu quá mức, dùng sai mục đích | Tối thiểu hóa, đồng ý, ẩn danh khi có thể |

**Việt Nam**: dữ liệu cá nhân chịu điều chỉnh của Luật 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thay Nghị định 13/2023/NĐ-CP); **cần đối chiếu văn bản hiện hành**, chi tiết xem `../9-business-law-and-ethics/07-data-privacy.md`. Điểm thực hành cho ML trên khách hàng: chỉ dùng dữ liệu đã có cơ sở hợp pháp, ghi mục đích xử lý, hạn chế đặc trưng nhạy cảm, và coi **hồ sơ chấm điểm khách hàng/ra quyết định tự động** là hoạt động cần cân nhắc pháp lý. Ví dụ phân cụm RFM ở 2.9 chỉ cần mã khách hàng ẩn danh, không cần tên hay số điện thoại.

### 2.14. ML sinh tạo (LLM): nhận diện rủi ro

Mô hình ngôn ngữ lớn (LLM, như các mô hình chat) là ML **sinh tạo**: dự đoán từ tiếp theo từ lượng văn bản khổng lồ, khác với các mô hình phân loại ở trên (dự đoán nhãn). Hữu ích cho soạn nội dung, tóm tắt, phân loại văn bản, trích xuất thông tin; nhưng có rủi ro riêng cần nhận diện, không bàn kỹ thuật ở đây:

| Rủi ro | Mô tả | Cách giảm thiểu |
|---|---|---|
| "Ảo giác" (hallucination) | Sinh thông tin sai nhưng trông thuyết phục | Yêu cầu nguồn, kiểm chứng số liệu/điều luật, người duyệt |
| Rò rỉ dữ liệu | Dán dữ liệu khách hàng/hợp đồng vào dịch vụ bên ngoài | Chính sách dữ liệu, bản dành cho doanh nghiệp, ẩn danh |
| Tiêm lệnh (prompt injection) | Văn bản bên ngoài chứa lệnh làm LLM làm sai | Không cho LLM quyền hành động tự động khi đọc nội dung không tin cậy |
| Thiên kiến, nội dung độc hại | Phản chiếu dữ liệu huấn luyện | Rà soát đầu ra trước khi công bố |
| Bản quyền, trách nhiệm | Nguồn gốc nội dung, ai chịu trách nhiệm | Quy trình duyệt, ghi nhận nội dung do AI hỗ trợ |
| Tính ổn định | Cùng câu hỏi, kết quả khác nhau; mô hình đổi phiên bản | Không dùng cho tính toán chính xác; kiểm thử định kỳ |

Nguyên tắc: **LLM đề xuất, người quyết định** với việc có hậu quả tiền bạc/pháp lý; số liệu tính bằng bảng tính hoặc mã, không bằng "trí nhớ" của mô hình.

---

## III. Case Studies thực tế

### 1. Case Thành công: Amazon và gợi ý "item-to-item" (collaborative filtering theo món)

#### Bối cảnh
Năm 2003, Greg Linden, Brent Smith và Jeremy York (Amazon) công bố trên *IEEE Internet Computing* bài "Amazon.com Recommendations: Item-to-Item Collaborative Filtering" (tập 7, số 1, tr. 76-80). Theo tóm tắt công bố, thuật toán của họ được so với CF truyền thống, mô hình cụm và phương pháp dựa trên tìm kiếm, với ưu điểm chính: **phần tính toán trực tuyến không phụ thuộc số lượng khách hàng hay số lượng món** trong danh mục. (Một số nguồn thứ cấp nói phương pháp được Amazon dùng từ khoảng 1998; chưa kiểm chứng từ nguồn gốc.)

#### Vấn đề và dữ liệu
CF theo khách phải so khách đang xem với hàng triệu khách khác ngay lúc tải trang: chi phí tăng theo số khách. Dữ liệu: ma trận khách-món (mua/xem), rất thưa vì mỗi khách chỉ mua một phần rất nhỏ của danh mục.

#### Phân tích từng bước
1. **Đổi trục**: tính độ tương đồng **giữa các món** (cosine giữa hai cột ma trận) thay vì giữa các khách. Bước nặng này làm **ngoại tuyến** (batch), lưu bảng "món gần nhất".
2. **Lúc khách mua/xem món A**, hệ chỉ tra bảng các món gần A và lọc món đã mua: phép tra, không phải tính lại.
3. **So quy mô** (minh họa, tính $N^2$ và $M^2$): với 400 khách và 24 món như ví dụ ở 2.10, ma trận tương đồng giữa khách có 160.000 cặp so với 576 cặp giữa món (tỉ lệ 278 lần). Với giả định 1 triệu khách và 10.000 món: 1,00e12 cặp so với 1,00e8 cặp (10.000 lần). Với giả định 50 triệu khách và 1 triệu món: 2,50e15 so với 1,00e12 (2.500 lần). Các số này là **giả định minh họa về quy mô**, không phải số liệu Amazon.
4. **Kiểm chứng trên mô phỏng của ta**: item-based hit-rate@3 0,378 so với user-based 0,363 và popularity 0,216; item-based phủ 24/24 món, popularity chỉ 6/24.

#### Diễn giải kinh doanh
Lý do thành công không nằm ở độ chính xác tuyệt đối mà ở **kiến trúc phù hợp quy mô**: quan hệ giữa món ổn định hơn quan hệ giữa khách (khách đổi gu, món bổ trợ nhau thì vẫn bổ trợ), dễ giải thích ("Khách mua A cũng mua B") và cập nhật bảng theo lịch. Với SME, bài học còn rõ hơn: bạn không cần hạ tầng của Amazon; chỉ cần ma trận 24 món × vài trăm khách là đã tính ra "món hay mua cùng".

#### Bài học và hành động
Bắt đầu bằng "mua cùng nhau" (item-to-item) trên đơn hàng POS; đo bằng thử nghiệm A/B (08); luôn có popularity làm dự phòng cho khách mới.

### 2. Case Thất bại: Zillow Offers (mô hình định giá nhà và rủi ro quyết định)

#### Bối cảnh
Zillow dùng mô hình định giá tự động (Zestimate) và mở chương trình mua nhà bằng tiền mặt rồi bán lại (Zillow Offers). Tháng 11/2021, Hội đồng quản trị quyết định **đóng chương trình**; theo các nguồn đã tra (hồ sơ SEC và báo chí; chưa mở trực tiếp báo cáo SEC), Zillow ghi nhận **khoản giảm giá trị hàng tồn kho 304,4 triệu USD trong Q3/2021** (407,9 triệu USD cả năm 2021) và dự kiến cắt khoảng 25% nhân sự. CEO Rich Barton nói công ty "unable to predict future pricing" của nhà ở đủ chính xác để kinh doanh an toàn (nguồn báo chí trích dẫn). Zillow cho biết dùng Zestimate "như điểm xuất phát"; các nhà phân tích bên ngoài tranh luận phần lỗi nằm ở thuật toán, ở mô hình kinh doanh, hay ở biến động thị trường. **Không có nguồn nào định lượng được phần lỗ do sai số mô hình riêng**; ta không khẳng định nguyên nhân duy nhất.

#### Vấn đề cho người học ML
Một mô hình có sai số "không thiên lệch" (trung bình bằng 0) vẫn có thể gây lỗ khi dùng để **ra quyết định mua** vì cơ chế **chọn lọc bất lợi / winner's curse**: bạn thắng những giao dịch mà người bán (biết rõ nhà của họ hơn mô hình) thấy chào mua của bạn là hời cho họ, tức những nhà mô hình định giá **cao hơn** thực tế.

#### Mô phỏng từng bước (giả định minh họa, không phải mô hình Zillow)
Giá trị thật $V=400$ (đơn vị tùy ý). Mô hình ước tính $\hat V=V(1+e)$, $e\sim N(0;5\%)$, trung bình 0. Chào mua = $0{,}97\hat V$ (biên an toàn 3%). Người bán chấp nhận nếu chào ≥ 97% giá họ tự nghĩ $V(1+u)$, $u\sim N(0;3\%)$. Bán lại thu $0{,}98V$ (sau chi phí). Mã (200.000 đề nghị, seed 2021):
```python
import numpy as np
# ---- Lựa chọn bất lợi (winner's curse), mô hình định giá có sai số ngẫu nhiên KHÔNG thiên lệch ----
rng = np.random.default_rng(2021); n = 200_000
V = 400.0                                                    # giá trị thị trường thật (triệu VND hoặc nghìn USD, đơn vị tùy ý)
e = rng.normal(0, 0.05, n)                                   # sai số mô hình: trung bình 0, độ lệch chuẩn 5%
est = V*(1+e); offer = est*0.97                              # chào mua = ước tính trừ 3% biên an toàn
u = rng.normal(0, 0.03, n); reserve = V*(1+u)                # giá tối thiểu người bán chấp nhận (họ biết nhà họ rõ hơn mô hình)
accept = offer >= reserve*0.97                               # người bán chấp nhận nếu chào >= 97% giá họ nghĩ
resale = V*0.98                                              # bán lại thu 98% giá thật sau chi phí bán
pnl_all = resale - offer; pnl_acc = (resale - offer)[accept]
print(f"\nTỉ lệ chào mua được chấp nhận {accept.mean():.3f}")
print(f"Nếu mua MỌI đề nghị: lãi/lỗ trung bình {pnl_all.mean():+.2f} ({pnl_all.mean()/V*100:+.2f}% giá thật)")
print(f"Chỉ các giao dịch được chấp nhận: lãi/lỗ TB {pnl_acc.mean():+.2f} ({pnl_acc.mean()/V*100:+.2f}%), sai số mô hình TB trong nhóm này {e[accept].mean()*100:+.2f}%")
print(f"Tỉ lệ giao dịch lỗ trong nhóm được chấp nhận: {(pnl_acc<0).mean():.3f}")
```
Kết quả (đã chạy):
```

Tỉ lệ chào mua được chấp nhận 0.502
Nếu mua MỌI đề nghị: lãi/lỗ trung bình +3.89 (+0.97% giá thật)
Chỉ các giao dịch được chấp nhận: lãi/lỗ TB -9.37 (-2.34%), sai số mô hình TB trong nhóm này +3.44%
Tỉ lệ giao dịch lỗ trong nhóm được chấp nhận: 0.737
```
- Nếu mua **mọi** đề nghị: lãi trung bình +3,89 (+0,97% giá thật): mô hình không thiên lệch nên kinh doanh có lãi mỏng.
- Chỉ tính các giao dịch **được chấp nhận** (50,2%): trung bình **lỗ 9,37 (−2,34%)**, vì sai số mô hình trung bình trong nhóm này là **+3,44%** (nhóm mô hình định giá quá cao), và 73,7% giao dịch lỗ.

#### Diễn giải kinh doanh và bài học
Chất lượng đo ngoại tuyến (sai số trung bình 0) **không** bảo đảm lãi khi quyết định tác động lên dữ liệu bạn nhìn thấy. Bài học: (1) đánh giá mô hình **trên đúng tập giao dịch sẽ xảy ra** (không phải tập ngẫu nhiên); (2) dự báo giá tương lai trong thị trường đổi chiều là việc khác với định giá hiện tại; (3) đặt giới hạn vị thế (không dồn vốn theo mô hình) và cơ chế ngắt khi sai số vượt ngưỡng (2.12); (4) cần thông tin mà mô hình không thấy (tình trạng nhà) từ con người.

### 3. Case SME Việt Nam (giả định minh họa): "Hạt Núi", cà phê rang xay bán online, có cần ML để giữ chân khách?

#### Bối cảnh
Hạt Núi (tên giả định) là cửa hàng rang xay ở Đà Lạt bán qua website/Zalo/Shopee, 2.400 khách mua trong 12 tháng (dữ liệu từ hóa đơn điện tử và POS; **dữ liệu giả lập seed 7**, xem 2.2). Nhãn: khách không quay lại trong 90 ngày kế tiếp (20% rời bỏ). Chủ shop có ngân sách **100 voucher/đợt** (mỗi voucher 40.000 VND), ước tính giữ lại khách thành công 40% và mỗi khách giữ được mang lại **300.000 VND** biên lợi nhuận còn lại. Anh nhân viên đề xuất thuê freelancer làm mô hình ML (giả định chi phí 15 triệu VND ban đầu và 1 triệu/tháng bảo trì); chủ shop hỏi: có xứng không?

#### Dữ liệu
1.680 khách train, 720 khách test (138 người thật sự rời bỏ, 19,2%). Baseline: **luật 1 dòng**, chấm điểm = số ngày kể từ lần mua gần nhất, mời 100 khách im lặng lâu nhất. Đối thủ: logistic, rừng ngẫu nhiên, Naive Bayes.

#### Phân tích từng bước (mã `run_e.py`, dùng `common.py` và `models.py` ở 2.2)
```python
import numpy as np
from common import *; from models import *
X, y, names = make_customers(); Xtr, ytr, Xte, yte = split(X, y)
# Baseline luật đơn giản: chấm điểm = số ngày kể từ lần mua gần nhất
rule = Xte[:, 0]
lg = Logit(1.0).fit(Xtr, ytr); p = lg.predict_proba(Xte)
nb = GNB().fit(Xtr, ytr).predict_proba(Xte); rf = Forest().fit(Xtr, ytr).predict_proba(Xte)
print("AUC test: luật recency", round(auc(yte, rule), 3), "| logistic", round(auc(yte, p), 3), "| NB", round(auc(yte, nb), 3), "| rừng", round(auc(yte, rf), 3))
# Bootstrap hiệu AUC logistic - luật
rng = np.random.default_rng(3); d = []
for _ in range(1000):
    i = rng.integers(0, len(yte), len(yte)); 
    if yte[i].min() == yte[i].max(): continue
    d.append(auc(yte[i], p[i]) - auc(yte[i], rule[i]))
print("ΔAUC TB", round(np.mean(d), 3), "KTC95% [", round(np.percentile(d, 2.5), 3), ",", round(np.percentile(d, 97.5), 3), "]")
# Ngân sách 100 voucher trong 720 khách test: tóm số người rời bỏ nằm trong top-100
K = 100
for tag, s in [("ngẫu nhiên", None), ("luật recency", rule), ("logistic", p), ("rừng", rf)]:
    if s is None: print(f"{tag:14s} kỳ vọng bắt được {K*yte.mean():.1f} / {int(yte.sum())} người rời bỏ"); continue
    top = np.argsort(-s)[:K]; print(f"{tag:14s} bắt được {int(yte[top].sum())} / {int(yte.sum())} (precision {yte[top].mean():.2f})")
# Kinh tế: voucher C=40k, giá trị giữ lại V=300k (biên LN còn lại), hiệu quả s=0.4
C, V, s = 40, 300, 0.4
for tag, sc in [("luật recency", rule), ("logistic", p)]:
    top = np.argsort(-sc)[:K]; ben = (yte[top]*s*V).sum() - K*C
    print(f"{tag:14s} lợi ích kỳ vọng top-{K}: {ben:.0f} nghìn VND (chi phí voucher {K*C} nghìn)")
print("ngưỡng hòa vốn của xác suất rời bỏ: p* = C/(s*V) =", round(C/(s*V), 3))
print("Lift@top-100 logistic:", round(yte[np.argsort(-p)[:K]].mean()/yte.mean(), 2), "| luật:", round(yte[np.argsort(-rule)[:K]].mean()/yte.mean(), 2))
```
```
AUC test: luật recency 0.688 | logistic 0.752 | NB 0.735 | rừng 0.741
ΔAUC TB 0.063 KTC95% [ 0.024 , 0.105 ]
ngẫu nhiên     kỳ vọng bắt được 19.2 / 138 người rời bỏ
luật recency   bắt được 45 / 138 (precision 0.45)
logistic       bắt được 51 / 138 (precision 0.51)
rừng           bắt được 50 / 138 (precision 0.50)
luật recency   lợi ích kỳ vọng top-100: 1400 nghìn VND (chi phí voucher 4000 nghìn)
logistic       lợi ích kỳ vọng top-100: 2120 nghìn VND (chi phí voucher 4000 nghìn)
ngưỡng hòa vốn của xác suất rời bỏ: p* = C/(s*V) = 0.333
Lift@top-100 logistic: 2.66 | luật: 2.35
```
1. **AUC**: luật recency 0,688; logistic 0,752; NB 0,735; rừng 0,741. Chênh logistic - luật = +0,063, khoảng tin cậy 95% bootstrap [0,024; 0,105] (1.000 lần lấy mẫu lại tập test): ML **có** hơn luật, nhưng không nhiều.
2. **Ngân sách 100 voucher**: ngẫu nhiên kỳ vọng bắt 19,2/138 người rời bỏ; luật bắt 45/138 (precision 0,45, lift 2,35); logistic bắt 51/138 (precision 0,51, lift 2,66). Tính lift: $0{,}51/0{,}192=2{,}66$.
3. **Lợi ích kỳ vọng mỗi đợt** = (số người rời bỏ bắt được) × 0,4 × 300.000 − 100 × 40.000. Luật: $45\times120.000-4.000.000=1.400.000$ VND; logistic: $51\times120.000-4.000.000=2.120.000$ VND. Chênh lệch **720.000 VND mỗi đợt**.
4. **Ngưỡng hòa vốn** $p^*=40/(0{,}4\times300)=0{,}333$: chỉ nên gửi voucher cho khách có xác suất rời bỏ >33%; luật "ngày im lặng" ở trên **không biết xác suất**, nên đợt nào cũng gửi đủ 100 voucher kể cả khi nhiều khách dưới ngưỡng.

#### Diễn giải kinh doanh
Mô hình thắng luật nhưng chênh lệch tuyệt đối nhỏ: nếu chạy 12 đợt/năm, lợi ích tăng thêm 8,64 triệu VND, **thấp hơn chi phí tự xây 15 triệu + 12 triệu bảo trì** trong năm đầu. Với quy mô này, quyết định hợp lý là: (a) **dùng luật recency ngay hôm nay** (không tốn gì), cộng điều kiện "đã khiếu nại" và "chỉ mua khi khuyến mãi" làm cờ ưu tiên (rút từ cây độ sâu 3 ở 2.3.7); (b) chạy logistic trong **bảng tính/Python tự làm** nếu có nhân sự, vì không tốn tiền ngoài; (c) chỉ thuê ML khi quy mô khách tăng ~10 lần hoặc khi ngân sách voucher/đợt lớn hơn; (d) cùng lúc phân cụm RFM (2.9) cho chiến dịch phân khúc, vì đó là chỗ ML cho nhiều giá trị hơn với ít dữ liệu.

#### Bài học và hành động
Quyết định ML bằng **tiền** (lợi ích tăng thêm so với baseline, trừ chi phí xây + bảo trì), không bằng AUC. Chốt: tháng 1 chạy luật + cờ; tháng 4 đánh giá lại bằng đợt A/B (08) giữa nhóm được mời theo luật và nhóm ngẫu nhiên.

---

## IV. Ứng dụng cho SME

### 4.1. Lộ trình áp dụng ML theo quy mô

| Giai đoạn | Quy mô dữ liệu | Việc làm | Công cụ |
|---|---|---|---|
| 0 | < 500 khách | Thống kê mô tả, RFM bằng bảng tính, quy tắc | Excel/Google Sheets |
| 1 | 500-5.000 khách | Phân khúc RFM (k-means), churn logistic hoặc cây nông, "mua cùng nhau" | Python (pandas + numpy), Orange |
| 2 | 5.000-50.000 | Rừng/boosting, gợi ý item-to-item, giám sát định kỳ | Python + scikit-learn, BI |
| 3 | > 50.000, có đội dữ liệu | Hệ thống gợi ý, mô hình theo thời gian thực | Nền tảng ML đám mây |

Các ngưỡng quy mô trên là **kinh nghiệm thực hành, ước tính**, không phải quy tắc cứng; chất lượng nhãn và độ ổn định của hành vi quan trọng hơn con số.

### 4.2. Dữ liệu SME Việt Nam có sẵn

Hóa đơn điện tử và POS (KiotViet, Sapo, iPOS...) cho mã khách, món, giá, thời gian: đủ cho RFM, giỏ hàng, gợi ý, churn; sàn TMĐT cho đơn và hoàn hàng; Zalo OA/CRM cho tương tác; sổ công nợ cho rủi ro thanh toán (03).

### 4.3. Sai lầm thường gặp

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Không có baseline | Không biết ML có giúp gì | So với quy tắc 1 dòng (2.11) |
| Chọn mô hình theo kết quả test nhiều lần | Quá khớp ngầm vào test | CV để chọn, test dùng 1 lần |
| Chỉ nhìn accuracy khi lớp lệch | Mô hình vô dụng nhưng "chính xác 96%" | Precision/recall/AUC, chi phí (2.6-2.7) |
| Quên chuẩn hóa với k-NN/k-means | Biến tiền át mọi thứ | z-score, log (2.1) |
| Hiểu cụm là sự thật | Hành động trên nhóm do máy gán mà không kiểm tra | Đặt tên, kiểm tra với người bán hàng |
| Triển khai rồi bỏ | Mô hình lạc hậu | Giám sát, lịch huấn luyện lại (2.12) |
| Dán dữ liệu khách vào công cụ AI bên ngoài | Rò rỉ, vi phạm bảo vệ dữ liệu | Ẩn danh, chính sách nội bộ (2.13-2.14) |

---

## V. Tools & Templates

### 5.1. Công cụ

Chưa tra giá/chính sách trực tiếp; các mục dưới là **tham khảo, có thể thay đổi**, cần kiểm tra trang chính thức trước khi dùng.

| Công cụ | Dùng cho | Ghi chú |
|---|---|---|
| Python + numpy/pandas | Mọi ví dụ trong file | Miễn phí, mã nguồn mở |
| scikit-learn | Mô hình, CV, đánh giá, tiền xử lý chuẩn | Mã nguồn mở. Tra ngày 22/12/2026: dòng ổn định 1.9.x (1.9.0 phát hành 02/06/2026; chưa đối chiếu trang chính thức về 1.9.1), 1.10 còn bản thử; hỗ trợ Python 3.11-3.14 |
| Google Colab, Jupyter | Chạy mã không cần cài đặt | Có gói miễn phí giới hạn; chưa tra giá hiện hành |
| Orange, Weka | Giao diện kéo-thả để thử mô hình | Mã nguồn mở; hợp người không lập trình |
| Excel/Google Sheets | RFM, bảng ngưỡng, giám sát | Không có k-means sẵn trong bảng tính tiêu chuẩn |
| Power BI, Tableau, Looker Studio | Hiển thị điểm rủi ro, cụm | Một số có nhóm/cụm tích hợp; xem 05, 09 |

### 5.2. Mã scikit-learn tương đương (chưa chạy thử trong phiên soạn, cần kiểm tra khi dùng)

Không có scikit-learn trong môi trường soạn thảo; phần lõi đã kiểm chứng bằng numpy ở trên. Mã dưới là **tham khảo tương đương**:

```python
# CHƯA CHẠY THỬ trong phiên soạn, cần kiểm tra khi dùng (scikit-learn 1.x)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
cv = StratifiedKFold(5, shuffle=True, random_state=3)
pipe = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, class_weight="balanced", max_iter=1000))
print(cross_val_score(pipe, Xtr, ytr, cv=cv, scoring="roc_auc").mean())
km = KMeans(n_clusters=4, n_init=10, random_state=0).fit(Z); print(silhouette_score(Z, km.labels_))
```

### 5.3. Template: một trang quyết định dự án ML

```
TÊN DỰ ÁN: ______   NGƯỜI SỞ HỮU: ______   NGÀY: ______
1. Quyết định sẽ đổi: ______________________________
2. Baseline hiện tại (luật/thủ công) và kết quả: ______
3. Chỉ số kinh doanh (tiền): lợi ích tăng thêm/đợt = ______ ; chi phí xây = ______ ; bảo trì/năm = ______
4. Dữ liệu: nguồn ______ ; số dòng ______ ; nhãn lấy từ ______ ; cơ sở pháp lý xử lý dữ liệu cá nhân ______
5. Chia dữ liệu: ______ (theo thời gian?) ; CV: ____ fold ; test dùng 1 lần: [ ]
6. Kết quả: AUC ______ ± ______ ; precision/recall tại ngưỡng ______ ; vs baseline ______
7. Ngưỡng theo chi phí: p* = C/(s·V) = ______
8. Rủi ro đạo đức/thiên kiến rà soát: [ ]   Giải thích cho người dùng: [ ]
9. Giám sát: chỉ số ______ ; tần suất ______ ; ngắt khẩn cấp ______
10. Quyết định: [ ] làm  [ ] dừng  [ ] dùng luật   Ngày xem lại: ______
```

---

## VI. Bài tập thực hành

Số liệu các bài dưới đã được kiểm tra lại bằng Python trong phiên soạn.

**Bài 1 (chỉ số phân loại).** Một mô hình churn trên 720 khách cho TP = 80, FP = 122, FN = 58, TN = 460. Tính precision, recall, F1, accuracy. Accuracy này có cao hơn việc "luôn đoán không rời bỏ" (138 người rời bỏ trong 720) không?
*Đáp án*: Precision = 80/202 = 0,396; recall = 80/138 = 0,580; F1 = 2·0,396·0,580/(0,396+0,580) = 0,471; accuracy = (80+460)/720 = 0,750. "Luôn đoán không" có accuracy = 582/720 = 0,808 > 0,750: **thấp hơn một mô hình vô dụng**, nên accuracy không phải thước đo phù hợp; mô hình này bắt được 58% người rời bỏ còn baseline bắt 0%.

**Bài 2 (Gini).** Một nút có 100 khách, 40 rời bỏ. Tách theo "recency > 60 ngày": nhánh trái 50 khách (35 rời bỏ), nhánh phải 50 khách (5 rời bỏ). Tính Gini cha, Gini hai nhánh và mức giảm Gini.
*Đáp án*: $G_{cha}=2\cdot0{,}4\cdot0{,}6=0{,}48$; $G_L=2\cdot0{,}7\cdot0{,}3=0{,}42$; $G_R=2\cdot0{,}1\cdot0{,}9=0{,}18$; Gini sau tách = $0{,}5\cdot0{,}42+0{,}5\cdot0{,}18=0{,}30$; giảm = 0,18. Cây sẽ chọn cách tách này nếu không có tách nào giảm hơn.

**Bài 3 (AUC bằng tay).** Điểm dự đoán của 3 khách dương: 0,9; 0,6; 0,4 và 4 khách âm: 0,7; 0,3; 0,2; 0,1. Tính AUC.
*Đáp án*: có 3×4 = 12 cặp (dương, âm). 0,9 thắng cả 4; 0,6 thắng 3 (thua 0,7); 0,4 thắng 3 (thua 0,7). Tổng 10/12: AUC = 0,833.

**Bài 4 (ngưỡng theo chi phí).** Voucher 40.000 VND, tỉ lệ giữ thành công 40%, giá trị giữ lại 300.000 VND. Ngưỡng xác suất rời bỏ để gửi voucher? Nếu chi phí voucher tăng lên 60.000 thì sao?
*Đáp án*: $p^*=40/(0{,}4\cdot300)=0{,}333$; với 60.000: $60/120=0{,}5$. Voucher đắt hơn thì chỉ nên gửi cho nhóm rất có khả năng rời bỏ.

**Bài 5 (cosine).** An chấm 4 món (5, 4, 0, 1), Bình chấm (4, 5, 1, 0). Tính cosine.
*Đáp án*: tích vô hướng = 20+20+0+0 = 40; $\|An\|=\sqrt{25+16+0+1}=\sqrt{42}$; $\|Bình\|=\sqrt{16+25+1}=\sqrt{42}$; cosine = 40/42 = 0,952.

**Bài 6 (Naive Bayes).** Tỉ lệ rời bỏ nền 20%. $P(\text{promo}=1\mid\text{rời})=0{,}6$, $P(\text{promo}=1\mid\text{ở lại})=0{,}35$; $P(\text{khiếu nại}=1\mid\text{rời})=0{,}3$, $P(\text{khiếu nại}=1\mid\text{ở lại})=0{,}08$. Khách mua theo khuyến mãi và từng khiếu nại: xác suất rời bỏ?
*Đáp án*: tử số = 0,2·0,6·0,3 = 0,036; mẫu số = 0,036 + 0,8·0,35·0,08 = 0,036+0,0224 = 0,0584; hậu nghiệm = 0,616. Từ 20% nền lên 61,6%.

**Bài 7 (k-means một bước).** Sáu điểm 1 chiều: 1, 2, 3, 10, 11, 12; tâm ban đầu 2 và 11. Gán cụm, cập nhật tâm, tính inertia.
*Đáp án*: cụm 1 = {1,2,3}, cụm 2 = {10,11,12}; tâm mới 2 và 11 (không đổi, hội tụ); inertia = (1+0+1)+(1+0+1) = 4.

**Bài 8 (mất cân bằng).** Tỉ lệ gian lận 4%. Mô hình đạt accuracy 96%. Có tốt không?
*Đáp án*: không biết: "luôn đoán không gian lận" cũng đạt 96%. Phải xem recall/precision/AUC và chi phí bỏ sót/báo nhầm.

**Bài 9 (SHAP cộng tính).** Dự đoán trung bình nền 0,2078; một khách có dự đoán 0,9543. Tổng đóng góp SHAP của các đặc trưng phải bằng bao nhiêu? Nếu recency +0,5606, khiếu nại +0,1205, frequency +0,0636, tenure +0,0512, promo −0,0302, monetary −0,0192 thì có khớp không?
*Đáp án*: tổng = 0,9543 − 0,2078 = 0,7465; cộng các đóng góp đã làm tròn = 0,7465 (tổng chưa làm tròn 0,7466): khớp, sai lệch do làm tròn.

**Bài 10 (quyết định kinh doanh).** Một mô hình tăng lợi ích 720.000 VND mỗi đợt so với luật, chạy 12 đợt/năm, chi phí xây 15 triệu + bảo trì 1 triệu/tháng. Có đáng làm trong năm đầu? Cần tăng quy mô bao nhiêu lần để hòa vốn (giả định lợi ích tuyến tính theo quy mô)?
*Đáp án*: lợi ích năm = 8,64 triệu < chi phí 15 + 12 = 27 triệu: lỗ 18,36 triệu. Hòa vốn nếu lợi ích ≥ 27 triệu: cần gấp 27/8,64 = 3,1 lần quy mô (năm đầu); từ năm thứ hai (chỉ còn bảo trì 12 triệu) cần 12/8,64 = 1,4 lần.

---

## PHỤ LỤC: CHECKLIST MACHINE LEARNING CƠ BẢN TỔNG HỢP

**Trước khi bắt đầu**
- □ Xác định quyết định sẽ thay đổi và chỉ số bằng tiền
- □ Có baseline đơn giản và đã đo kết quả của nó
- □ Qua bài kiểm tra 4 câu (2.11): có lợi ích > chi phí xây + vận hành
- □ Kiểm tra cơ sở pháp lý xử lý dữ liệu cá nhân (đối chiếu văn bản hiện hành)

**Dữ liệu và đánh giá**
- □ Chia train/test trước khi chuẩn hóa/điền thiếu (không rò rỉ); dữ liệu theo thời gian thì chia theo thời gian
- □ Chuẩn hóa/log cho k-NN, k-means
- □ Chọn siêu tham số bằng CV phân tầng, test dùng một lần
- □ Báo cáo AUC kèm độ không chắc chắn (độ lệch chuẩn CV hoặc bootstrap)
- □ Xem precision/recall/F1, không chỉ accuracy; xử lý lớp lệch (ngưỡng, trọng số)
- □ Chọn ngưỡng theo chi phí: $p^*=C/(sV)$

**Chọn và giải thích mô hình**
- □ Đã thử logistic/cây nông trước rừng/mô hình phức tạp
- □ So khoảng cách train-test (quá khớp)
- □ Có giải thích (hệ số, permutation importance, SHAP) cho người dùng cuối
- □ Phân cụm: đã log+chuẩn hóa, chạy nhiều khởi tạo, kết hợp elbow + silhouette + tính hành động được
- □ Hệ gợi ý: có popularity dự phòng, xử lý cold-start, đánh giá bằng A/B

**Vận hành và đạo đức**
- □ Một người sở hữu mô hình; có ghi chú phiên bản, seed, ngày huấn luyện
- □ Giám sát drift, lịch huấn luyện lại, ngắt khẩn cấp về quy tắc cũ
- □ Rà soát thiên kiến/proxy; có người xem xét lại quyết định ảnh hưởng đến cá nhân
- □ LLM: không dán dữ liệu khách; kiểm chứng đầu ra; người quyết định

**Công thức tổng hợp**

| Khái niệm | Công thức | Ghi chú |
|---|---|---|
| Gini nút | $G=2p(1-p)$ | 0 = thuần, 0,5 = lẫn 50/50 |
| Giảm Gini khi tách | $\Delta G=G-\sum_k \frac{n_k}{n}G_k$ | chọn ngưỡng tối đa $\Delta G$ |
| Bias–variance | $E[(y-\hat f)^2]=\text{bias}^2+\text{Var}+\sigma^2$ | σ² không giảm được |
| Ridge | $\hat\beta=(X^\top X+\lambda I)^{-1}X^\top y$ | λ chọn bằng CV |
| Precision, Recall | $\frac{TP}{TP+FP},\ \frac{TP}{TP+FN}$ | |
| F1 | $\frac{2PR}{P+R}$ | trung bình điều hòa |
| FPR | $\frac{FP}{FP+TN}$ | trục hoành ROC |
| AUC | $P(s_+>s_-)$ | thứ hạng, không phụ thuộc ngưỡng |
| Ngưỡng theo chi phí | $p^*=\frac{C}{sV}$ | gửi nếu $p>p^*$ |
| Naive Bayes | $P(y\mid x)\propto P(y)\prod_j P(x_j\mid y)$ | giả định độc lập có điều kiện |
| k-means | $\min\sum_j\sum_{x\in C_j}\|x-\mu_j\|^2$ | Lloyd, k-means++ |
| Silhouette | $s=\frac{b-a}{\max(a,b)}$ | trung bình càng gần 1 càng tách |
| Cosine | $\frac{a\cdot b}{\|a\|\|b\|}$ | đo hướng, không đo độ lớn |
| Dự đoán user-based | $\hat r_{uj}=\frac{\sum_v \text{sim}(u,v)r_{vj}}{\sum_v \text{sim}(u,v)}$ | trên khách đã chấm món $j$ |
| Shapley | $\phi_j=\sum_S\frac{|S|!(d-|S|-1)!}{d!}[v(S\cup j)-v(S)]$ | $f(x)=E[f]+\sum\phi_j$ |
| Lift | $\frac{\text{precision top-}K}{\text{tỉ lệ nền}}$ | |

---

*Tài liệu tham khảo: Samuel (1959), "Some Studies in Machine Learning Using the Game of Checkers", IBM Journal; Cover và Hart (1967), "Nearest Neighbor Pattern Classification", IEEE Trans. Information Theory; MacQueen (1967) và Lloyd (1957/1982) về k-means; Breiman, Friedman, Olshen, Stone (1984), Classification and Regression Trees; Breiman (2001), "Random Forests", Machine Learning; Hoerl và Kennard (1970), "Ridge Regression", Technometrics; Stone (1974), JRSS B (cross-validation); Geman, Bienenstock, Doursat (1992), Neural Computation (bias–variance); Rousseeuw (1987), "Silhouettes", J. Computational and Applied Mathematics; Goldberg et al. (1992), "Using Collaborative Filtering to Weave an Information Tapestry", CACM; Linden, Smith, York (2003), "Amazon.com Recommendations: Item-to-Item Collaborative Filtering", IEEE Internet Computing 7(1):76-80, DOI 10.1109/MIC.2003.1167344; Koren, Bell, Volinsky (2009), "Matrix Factorization Techniques for Recommender Systems", IEEE Computer; Lundberg và Lee (2017), "A Unified Approach to Interpreting Model Predictions", NeurIPS; Shapley (1953); Green và Swets (1966); Chapman et al. (2000), CRISP-DM 1.0; Dastin (10/2018), "Amazon scraps secret AI recruiting tool that showed bias against women", Reuters (đọc qua bản sao thứ cấp); Zillow Group, Form 10-Q Q3/2021 và 10-K 2021 (SEC EDGAR) và các bài báo (Boston.com, Inman, KRDO 11/2021) về việc đóng Zillow Offers (chưa mở trực tiếp báo cáo SEC trong phiên soạn); scikit-learn release notes (scikit-learn.org, tra 22/12/2026). Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP (cần đối chiếu văn bản hiện hành).*
