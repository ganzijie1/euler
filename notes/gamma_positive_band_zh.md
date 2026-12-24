# 用有理多项式求值的宽度与分母

取[正定矩阵对](gamma_positive_laguerre_zh.md)的两条矩列 \(p_j,Q_j\)。令 \(0<\alpha<1,\ a=\lfloor\alpha n\rfloor,\ l=\lfloor n^{3/4}\rfloor,\ j=n-1-a-l\)。采用广义 Laguerre 多项式
\[
 T_n(x)=x^{a+l}j!L_j^{(2a)}(x).
\]
令 \(T_n^2=\sum b_k x^k\)，写成既约比
\[
 r_n=\frac{\sum b_k p_k}{\sum b_k Q_k}=A_n/B_n .
\]
则
\[
 \log(r_n-\gamma)=-(4\sqrt{2+2\sqrt{1-\alpha^2}}+o(1))\sqrt n .
\]
若 \(\alpha>4/5\)，沿用[五维系统的最小关系界](gamma_ein_hp_uniform_zh.md)还得到
\[
 \log B_n\ge(5\alpha/2-2-o(1))n\log n .
\]

## 误差

以 \(x^{2a}e^{-x}dx\) 为权，正交归一的广义 Laguerre 多项式的三项递推对角为 \(2k+2a+1\)，相邻系数绝对值为 \(\sqrt{(k+1)(k+2a+1)}\)。记
\(b=2+2\sqrt{1-\alpha^2}\)。在 \(k=j+O(1)\) 处，三项递推除以 \(n\) 的三个极限为 \(-\sqrt{1-\alpha^2},2,-\sqrt{1-\alpha^2}\)。因此[右端点矩方法](gamma_gompertz_hankel_zh.md)在此处给出下述结论。归一化的第 \(j\) 个多项式平方乘权在 \([(b-\epsilon)n,\infty)\) 上质量有正下界。具体地，固定高阶矩极限是 \(2-2\sqrt{1-\alpha^2}\cos t\) 在圆周均匀测度下的对应矩，取足够高阶后超过 \((b-\epsilon)^r\)。补乘 \(x^{2l}\) 后，区间 \([0,(b-2\epsilon)n]\) 的含 \(K_0\) 积分除以分母为 \(e^{-\Omega_\epsilon(l)}\) 以内。

紧支撑误差可忽略。在 \([0,1]\) 上 \(|T_n|\le j!\exp(O(n))\)，由显式二项式展开得到。而未补乘 \(x^{2l}\) 前，\(j!L_j^{(2a)}\) 的平方范数是 \(j!(j+2a)!\)。故该部分的比值至多 \(\exp(-2a\log n+O(n))\)。

反向对次数小于 \(n-a\) 的多项式 \(x^l L_j^{(2a)}\)，乘 \(x\) 递推至多 \(\delta n\) 步的算子范数每步至多 \((b+\epsilon/2)n\)，其中 \(\delta>0\) 充分小。用第 \(2\lfloor\delta n\rfloor\) 次矩控制 \([(b+\epsilon)n,100n]\)，再对普通权下的完整 \(T_n\) 使用此前的 \(100n\) 以外尾估计。因而分母在 \([0,(b+\epsilon)n]\) 的比例趋于 1。让 \(\epsilon\to0\) 即得首式。
## 约分后的分母

令 \(m=2a\)，\(F=m!\)。由 Laguerre 多项式的二项式展开
\[
 |b_k|\le e^{O(n)}n^{2n-k},\qquad b_k=0\quad(k<m).
\]
沿二阶递推把 \(Q_k,p_k\) 向起点 \(m\) 表示，得
\[
 \sum b_k Q_k=u Q_m+v m^2 Q_{m-1},\qquad
 \sum b_k p_k=u p_m+v m^2p_{m-1}+z.
\]
其中 \(u,v\) 为整数，\(z\) 的分母整除 \(\operatorname{lcm}(1,\ldots,2n+2)^2\)，三者高度（清分母后）至多 \(e^{O(n)}n^{2n-m}\)。这是因为向前一步两系数分别为 \(O(n)\)、\(O(n^2)\)，第二系数乘隔两项的值，因此从 \(m\) 到 \(k\) 至多损失 \((C n)^{k-m}\) 倍，强迫项有界。

在[五维系统](gamma_ein_hp_uniform_zh.md)中取参数 \(m\)，写 \(P^0_m=p_m-1/(m+1)^2\)。此等式由原始求和换元 \(j=k-1\) 得出。直接有
\[
 (\theta Q)(1)=m^2 Q_{m-1},\qquad
 (\theta P^0)(1)=m^2 P^0_{m-1}-Q_m+1.
\]
故 \(B_n\sum b_k p_k-A_n\sum b_k Q_k=0\) 给出非零整数关系，清分母后的高度至多 \(B_n e^{O(n)} n^{2n-m}\)。非零性来自分母正值使 \(u,v\) 不同时为零。五维系统的关系下界 \(F^{1/4-o(1)}\) 给出结论。
