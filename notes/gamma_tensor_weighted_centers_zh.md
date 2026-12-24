# 改变有理展开中心时的实误差和分母

采用[整数加权](gamma_tensor_weighted_zh.md)。固定既约有理数 \(c=u/v>1\)，令
\[
 Q_{d,c}(t)=\sum_{j=1}^d\frac{(1-1/c)^j-(1-t/c)^j}{j},\qquad
 A=-\mathcal W\mathbb E Q_{d,c}(R_a).
\]
给定充分小的固定 \(\alpha>0\)，取
\[
 b=\prod_{p\mid u}p^{\lceil\log_p(2k)\rceil},\qquad
 d=b\lfloor\alpha n/(bk)\rfloor .
\]
于是 \(d\sim\alpha n/k\)。下面推导对每个这样的固定中心，\(D=\operatorname{den}(A)\) 均满足 \(D|A-\gamma|\to\infty\)。

## 分母

对每个 \(p\mid u\)，有 \(v_p(T_j)\ge j/(p-1)-O_p(k\log n)\)，因为 \(S_j\) 为整数，且二项式系数的赋值至多为数字位数。在常数和 \(\sum_{j=1}^d(1-v/u)^j/j\) 中，\(j=d\) 唯一取得最低赋值，证明同[三进分母](gamma_tensor_weighted_gap_zh.md)。其余项为 \(-H_d\) 及带 \(\binom dj(v/u)^j T_j/j\) 的项，赋值严格更大。故
\[
 v_p(D)=d\,v_p(u)+v_p(d),\qquad u^d\mid D.
\]

## 两个端点的指数

记 \(g_\pm\) 为[两侧余项](gamma_tensor_weighted_gap_zh.md)，本节取 \(f_\pm(a)=\mathbb E g_\pm(R_a/c)\)。若 \(a/n\to t\in[1,2]\)，定义
\[
 J_+(t)=\sup_{te^x>c}\left(\log(te^x/c-1)-\frac{x^2}{3\alpha}\right),
\quad
 J_-(t)=\sup_{te^x<c}\left(\log(1-te^x/c)-\frac{x^2}{3\alpha}\right).
\]
则 \(d^{-1}\log f_\pm(a)\to J_\pm(t)\)。

详细地，令 \(Z=\log(nR_a/a)\)。由前文的矩估计，对每个实 \(s\) 有 \(d^{-1}\log\mathbb E e^{dsZ}\to 3\alpha s^2/4\)。固定 \(x\) 并取 \(s=2x/(3\alpha)\)，在相对密度 \(e^{dsZ}/\mathbb E e^{dsZ}\) 下，\(|Z-x|>\epsilon\) 的概率指数衰减。这由分别用 \(s+\lambda,s-\lambda\) 的矩作 Markov 估计得到，其中 \(\lambda>0\) 充分小。换回原测度，即得区间 \(|Z-x|\le\epsilon\) 的概率对数除以 \(d\) 后介于
\(-x^2/(3\alpha)\pm |s|\epsilon+o(1)\)。

在任意紧区间上，令 \(w=ae^x/(nc)\)，积分余项位于
\[
 \frac{|w-1|^{d+1}}{(d+1)\max(1,w)},\qquad
 \frac{|w-1|^{d+1}}{(d+1)\min(1,w)}
\]
之间。用有限个小区间覆盖求上界，在极大点附近取单个区间求下界。区间跨越 \(w=1\) 时以 \(|w-1|\) 的上确界估计即可。对 \(|Z|>T\) 部分，余项至多 \(e^{O_c(d)+(d+2)|Z|}\)，用 \(s=\pm3\) 的矩给出指数上界 \(O_{c,\alpha}(1)-T\)，再令 \(T\to\infty\)。由此得到所述极限。

## 加权后两个指数都保留

\(J_+\) 严格递增，\(J_-\) 严格递减，直接把较小值处的最大点代入另一式即可。故由前文差分估计
\(\mathcal W f_+=(k+O(1))f_+(2n)\)，因为 \(f_+(3n/2+1)\) 指数级小于 \(f_+(2n)\)。

对递减的 \(f_-\)，\(\mathcal W\) 中 \(i=1\) 给出 \(n(f_-(n)-f_-(n+1))\)。对 \(X_0\) 分部积分，得到
\[
 n(f_-(n)-f_-(n+1))=\mathbb E(1-R_n/c)_+^d .
\]
这项至少为 \(c_0d f_-(n)\)，其中 \(c_0>0\) 可依赖 \(c,\alpha\)。事实上把 \(f_-(n)\) 限制在 \(|Z|\le T\)，由上面的尾部估计，只损失指数小的一部分。在此区间 \(R_n/c\ge e^{-T}/c\)，可用余项上界。其余差分均非负，所以
\[
 \mathcal W f_-\ge(c_0d+1-k) f_-(n).
\]
再用总变差控制上界，说明该项的指数为 \(J_-(1)\)。

## 比较

当 \(\alpha\downarrow0\)，\(J_-(1)\to\log(1-1/c)\)，\(J_+(2)\to\log(2/c-1)\)（若 \(c\ge2\) 则为 \(-\infty\)）。这是因为远离零时二次惩罚趋于无穷。对 \(c\ne3/2\)，二者因而在 \(\alpha\) 充分小时严格分开。对 \(c=3/2\)，前文已经证明正侧占优。又 \(J_-(1)>\log(1-1/c)\)，因目标函数在零处导数为负，而取 \(x=0\) 给出右端。因此常数截断误差也不影响主指数。综上，
\[
 \lim_{k\to\infty}d^{-1}\log |A-\gamma|
 =\max(J_+(2),J_-(1))>\log((u-v)/u)\ge-\log u .
\]
由分母中的 \(u^d\) 得证。

[有限算例](verify_gamma_tensor_weighted.py)另取若干较小次数，检验了整数权重和三个中心。其次数不全满足上述渐近选取条件。比如 \(k=12,d=36,c=3/2\) 的三进赋值为 69，大于 38，显示分母等式不能直接当成任意小样本的恒等式。
