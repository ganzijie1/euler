# 加总后保留的三进分母

沿用[整数加权](gamma_tensor_weighted_zh.md)。取充分小的固定 \(\alpha>0\)，令
\[
 b=3^{\lceil\log_3(2k)\rceil},\qquad d=b\lfloor\alpha n/(bk)\rfloor.
\]
故 \(d\sim\alpha n/k\)。写 \(A=-\mathcal W\mathbb E Q_d(R_a)\)，分母为 \(D\)。下文推导
\[
 v_3(D)=d+v_3(d),\qquad
 D|A-\gamma|\longrightarrow\infty .
\]

## 唯一最低赋值

直接展开得
\[
 -A=\sum_{j=1}^d\frac{3^{-j}}j-H_d+
 \sum_{j=1}^d\frac{(-1)^{j-1}}j\binom dj(2/3)^j T_j .
\]
第一段中 \(j=d\) 唯一使 \(j+v_3(j)\) 取最大值。若 \(0<d-j<b\)，则 \(v_3(j)<v_3(d)\)，否则 \(v_3(j)\le\log_3 d<b\le d-j\)。另一方面，\(T_j\) 的二项式表达及 Legendre 公式给出
\[
 v_3(T_j)\ge j/2-O(k\log n).
\]
故末段每项的赋值至少 \(-d/2-O(k\log n)\)，\(H_d\) 的赋值至少 \(-\log_3 d\)。因 \(k\log n=o(d)\)，得分母等式。

## 两侧余项

令 \(L_d(t)=\sum_{j=1}^d(-1)^{j-1}(t-1)^j/j\)。把 \(|L_d(t)-\log t|\) 限制在 \(t>1\) 和 \(0<t<1\) 上分别记为 \(g_+,g_-\)，区间外取零。前者递增，后者递减。实际带符号的余项为 \((-1)^{d+1}g_++g_-\)。令
\[
 f_\pm(a)=\mathbb E g_\pm(2R_a/3),\qquad Z_a=nR_a/a .
\]
Gamma 变量形状参数每增加一，可加一个独立指数变量，故 \(f_+\) 递增，\(f_-\) 递减。对固定实数 \(u\)，由阶乘商的 Stirling 展开，一致地有
\[
 \frac1d\log\mathbb E Z_a^{ud+O(1)}=\tfrac34\alpha u^2+o(1).
\]
确实 \(X_0\) 的贡献除以 \(d\) 是 \(O(d/n+1/n)\)，另 \(k\) 对变量贡献的二次项为 \(3k(ud)^2/(4n)\)，更高项为 \(O(kd^3/n^2)\)。

对 \(0<t<1\)，有 \(g_-(t)\le (1-t)^{d+1}/((d+1)t)\)。因 \((1-2z/3)z^2\le1/3\) 对所有正 \(z\) 成立，得
\[
 f_-(n)\le 3^{-d}\exp((3\alpha+o(1))d).
\]
而在 \(a=2n\) 处，选固定小 \(\beta>0\)，使得对 \(1\le z\le1+\beta\) 有 \(4z-3\ge z^3\)。由积分余项，
\[
 f_+(2n)\ge \frac{c\,3^{-d}}{d+1}
 \mathbb E\left[Z_{2n}^{3d}{\bf1}_{1\le Z_{2n}\le1+\beta}\right].
\]
完整矩为 \(\exp((27\alpha/4+o(1))d)\)。小于一侧至多贡献 1，大于 \(1+\beta\) 的部分至多为
\((1+\beta)^{-d}\mathbb E Z_{2n}^{4d}=\exp((12\alpha-\log(1+\beta)+o(1))d)\)。取 \(\alpha\) 充分小可忽略两者。

## 加权不会抵消右侧

还有 \(f_+(3n/2+1)\le 4^{-d}\) 对充分小的固定 \(\alpha\) 和充分大的 \(n\) 成立。事实上置 \(a=3n/2+1\)。在 \(Z_a\le 1.1\) 时，积分中 \(t-1\) 至多 \(0.11\)。在余下区域以 \(((1+2/(3n))Z_a)^{d+1}\) 控制积分，乘以 \((Z_a/1.1)^{Bd}\ge1\)，其中 \(B=30\)。矩估计给出的指数除以 \(d\) 后至多 \(-B\log 1.1+3\alpha(1+B)^2/4+o(1)<-\log4\)。

因此与[单矩的差分估计](gamma_tensor_weighted_zh.md)完全一样，
\[
 \mathcal W f_+=(k+O(1)) f_+(2n).
\]
具体地，前半段 \(i\le n/2\) 的总损失至多 \(O(n\log n)4^{-d}\)，后半段差分和至多 \(2 f_+(2n)\)。而 \(|\mathcal W f_-|\le O(n\log n)f_-(n)\)，与主项之比趋零。把 \(\log(3/2)\) 截断的误差至多 \(3^{-d}/d\)，也可忽略。故
\[
 |A-\gamma|\ge 3^{-d}\exp((27\alpha/4-o(1))d).
\]
结合三进分母即得结论。这个下界依赖于所选多项式和指定的次数序列。
