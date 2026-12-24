# 临界余弦系数的精确首项

在[临界长度检验](gamma_quantum_critical_zh.md)中，取 \(b\ne0\)。令 \(\widetilde c_n\) 是 \(c_n\) 的居中代表，\(W(t)=\sum_k W_k e^{i\nu_k t}\) 是由周期和确定的函数。若权重存在，则
\[
 (-1)^n n^2\widetilde c_n=\mathcal A(\log n)+o(1),\qquad
 \mathcal A(s)=-4\sum_{k\ne0} W_k\Gamma(2+2i\nu_k)
 \cosh(\pi\nu_k)e^{-2i\nu_k s}.
\]
其中 \(\mathcal A\) 为非零实解析周期函数，周期 \((\log2)/2\)。

## 端点展开

由 \(t=2-2\cos u\) 得对充分大的 n 有
\[
 (-1)^n\widetilde c_n=4\int_0^\pi Q_w(2-2\cos u)\sin u\cos(nu)\,du.
\]
近零时 \(Q_w(t)=W(\log t)\)。函数
\[
 Q_w(2-2\cos u)\sin u-u e^{-u}W(2\log u)
\]
在正半轴按第一项越过 \(\pi\) 后为零来定义。它在零点为 \(O(u^2)\)，一阶导为 \(O(u)\)，二阶导为 \(O(1)\)。这由 \(2-2\cos u=u^2(1+O(u^2))\) 和 W 的有界导数逐次求导可得。二阶导数在整个正轴可积，故两次分部积分和 Riemann–Lebesgue 引理给出余弦积分 \(o(n^{-2})\)。

对剩余的 \(u e^{-u} W(2\log u)\) 逐项积分。写 \(z_k=2+2i\nu_k\)，对应的积分因子为
\[
 \tfrac12\Gamma(z_k)((1+in)^{-z_k}+(1-in)^{-z_k}).
\]
乘 \(n^2\) 后其模由 \(O((1+|\nu_k|)^{3/2})\) 控制，因为辐角至多 \(\pi/2\)，恰由 Gamma 因子的指数衰减抵消。逐项取首项得到公式。W 的系数指数衰减，且至少有一个非零系数，故 \(\mathcal A\) 非零。
## 有理矩的共同分母必须指数增长

进一步假设每个 \(\theta_n\) 都是有理数。记 \(D_N\) 为前 N 项的分母最小公倍数。则
\[
 \liminf_{N\to\infty}\frac{\log D_N}{N}>0.
\]
这一步利用权重的支撑紧含于区间，从而 \(Q_w\) 的支撑包含于某个 \([0,d]\)，其中 \(0<d<4\)。仅从首项也可见，在正比例下标上单个居中系数的既约分母至少为常数乘 \(n^2\)，因为 \(\mathcal A\) 有非零开区间，取对数相位落在其中即可。

### 小整数多项式

存在非零 \(P\in\mathbb Z[t]\) 满足 \(\|P\|_{[0,d]}<1\)。为说明这一点，取次数从 0 到 m 的首一 Chebyshev 基，首项为常数 1，其余第 j 项范数 \(2(d/4)^j\)。在该基坐标下整数多项式格的余体积为 1。各坐标限制在绝对值小于相应范数倒数的 \(1/(2(m+1))\) 倍，得到的对称盒体积对数为
\(\tfrac12m(m+1)\log(4/d)-O(m\log m)\)。由 Minkowski 凸体定理，m 充分大时存在非零格点，对应多项式的范数至多 \(1/2\)。

### 保证积分不消失

记 Q 为 \(Q_w\)，\(A=P^2\)，\(M=\max_{\operatorname{supp}Q}A\)，则 \(0<M<1\)。选取 \(\epsilon>0\) 足够小，使 \(M d^{\epsilon}<1\)（若 d 小于一则用 1 代替 d）。若 \(D_N\) 过小，置 \(l=\lfloor (N-1)/(\deg A+\epsilon)\rfloor\)，则
\[
 \int_0^4 Q(t) A(t)^l t^j\,dt=0,\qquad 0\le j\le\epsilon l.
\]
因为每个积分是 \(1/D_N\) 的整数倍，模长至多 \(\|Q\|_1(M\max(1,d)^\epsilon)^l\)。特别地，只要 \(D_N\le e^{cN}\) 且 c 足够小，以上等式对充分大的 N 都成立。因此在 \(t^j\) 处可代入任何次数至多 \(\epsilon l\) 的实系数多项式。

选 \(t_0\in(0,d)\) 使 \(Q(t_0)\ne0\)，且 \(s_0=A(t_0)\) 从下方充分接近 M。这样的点存在，因为 P 非常数，Q 在正半轴连续。令 \(\alpha=M/s_0-1>0\)，可要求 \(\alpha\deg A<\epsilon/2\)。取 \(\beta>0\) 使 \(2\beta<\epsilon/2\)。代入
\[
 (M-A(t))^{\lfloor\alpha l\rfloor}
 (1-(t-t_0)^2/(1+d)^2)^{\lfloor\beta l\rfloor}.
\]
整个非负权重在 Q 的支撑上取 l 次方根后一致趋于
\(A(M-A)^\alpha(1-(t-t_0)^2/(1+d)^2)^\beta\)。
其中 \(s(M-s)^\alpha\) 在 \(s=s_0\) 唯一取最大值，后一因子在 \(t=t_0\) 唯一取最大值。故乘积在支撑上唯一最大于 \(t_0\)。Q 在其邻域严格同号，该邻域内再取小区间，其权重的 l 次方根下界严格超过邻域外的上界。因此积分对充分大的 l 必非零，矛盾。
### 显式下界

对固定 P 令 \(\epsilon\downarrow0\)，上述估计给出
\[
 \liminf_N N^{-1}\log D_N\ge
 \frac{-\log\|P\|_{[0,d]}}{\deg P}.
\]
在整数多项式格构造中，把盒子的每个半边长再乘 \(e^{-\sigma m}\)，其中 \(0<\sigma<\tfrac12\log(4/d)\)。体积对数仍有正的二次主项，故存在次数至多 m、范数不超过 \(e^{-\sigma m}/2\) 的非零整数多项式。令 \(\sigma\) 趋于上端，得到
\[
 \liminf_N N^{-1}\log D_N\ge\tfrac12\log(4/d).
\]
