# 加回一个对数后的严格下降判据

在[有理矩阵](gamma_bernoulli_oddrational_zh.md)中取质量 \(s\)、调和项 \(a\)，指定 3 的赋值为 \(t\)，其余奇素数赋值为零。记最小二次型为 \(U_N(s,a,t)\)，令
\[
 m_N=\min_{\mathbb Z^3\setminus\{0\}}U_N,\qquad
 b_N=\min_{(s,a)\in\mathbb Z^2\setminus\{0\}}U_N(s,a,0).
\]
两者均可由有理矩阵精确求出。采用 [OpenAI 的曲线周期无理性指数定理及其核验](https://math.mit.edu/~drew/leopoldt/#CurvePeriodApproximation)，下列条件等价。

1. \(\gamma\) 无理。
2. 对无穷多个 \(N\equiv3\bmod6\)，有 \(m_N<b_N\)。
3. 对任意固定 \(0<\theta<3/2\)，存在任意大的 \(M\)，在 \([M,M^2(\log M)^\theta]\) 内每个 \(N\equiv3\bmod6\) 都满足 \(m_N<b_N\)。

## 三元型估计

写 \(\ell=\log3\)。对所有实参数有
\[
 U_N(s,a,t)\asymp
 |s\gamma-a+t\ell|^2+
 N^{-4}\left(s^2+(t\ell-2s\log N)^2\right).
\]
下界来自[三个线性泛函](gamma_bernoulli_oddalltransport_zh.md)的界。为得上界，先取 \(L=3^j\) 为首次达到 \(A\) 的三次幂。用[端点列](gamma_bernoulli_oddendpoint_zh.md)去掉其中用于恢复对数和的最后一个 \(Q_*\) 项，具体取
\[
 [L]+(1-T_3)P,\qquad P=-\sum_{i=0}^{d-1}R_i
\]
其中采用 \(h=1,\ b=A,\ K=\lfloor N/20\rfloor\)，且 \(d\) 最小使 \(3^dL\ge N^2\)。要让总误差范数为 \(O(N^{-2})\)，不能直接对 \(d\) 个端点界相加。这里可用[伸缩分解中的 Fourier 截断估计](gamma_bernoulli_oddgapgram_zh.md)的单项式版本。对次数 \(r_i=(3^iL-A)/2\)，截断误差的范数为
\[
 O\big((1+r_i)^{-1}(\sqrt{1+r_i}/K)^8\big),
\]
零点误差为 \(O((\sqrt{1+r_i}/K)^8)\)。这是将 \(f(\theta)=\cos^{2r_i}(\theta/2)\) 代入同一导数估计，\(r_i=0\) 时误差为零。几何求和给 \(O(N^{-2})\) 和 \(O(1)\)。故此列质量为一，3 的赋值为 \(j+d+O(1)=2\log N/\ell+O(1)\)，其他赋值为零。

再取 \((T_3-1)Q_*\)，它质量为零、3 的赋值为一、范数为 \(O(N^{-2})\)。按目标 \(s,t\) 线性组合两列后，用[有界调和修正](gamma_bernoulli_oddrational_zh.md)精确调整 \(a\)。这也证明了矩阵满秩所需的三个独立方向。

## 严格下降

以上右端的三个线性坐标的行列式绝对值为 \(\ell N^{-4}\)，故由 Minkowski 定理，\(\sqrt{m_N}\ll N^{-4/3}\)。最短向量必满足
\[
 |s|\ll N^{2/3},\qquad |t|\ll N^{2/3}\log N,\qquad
 |s\gamma+t\ell-a|\ll N^{-4/3}.
\]
若 \(\gamma=u/v\) 有理且 \(t\ne0\)，则 \(\|vt\ell\|\ll_v N^{-4/3}\)。而 \(\ell=\int_1^3dx/x\) 为无理实曲线周期，上述定理给出 \(\|q\ell\|\gg q^{-3/2}\) 对所有正整数 \(q\) 成立，矛盾。所以最终所有最短向量满足 \(t=0\)。

反之，若某阶未严格下降，就可选 \(t=0\) 的最短向量，故有
\[
 1\le|s_N|\ll N^{2/3}/\log N,\qquad
 |s_N\gamma-a_N|\ll N^{-4/3}.
\]
假如条件 3 失败，取相应的 \(\theta\)。相邻两个未下降的充分大阶数 \(N<N'\) 满足 \(N'\le(N+6)^2(\log(N+6))^\theta\)。它们的整数行列式绝对值至多
\[
 O\left(\frac{{N'}^{2/3}}{N^{4/3}\log N'}+
 \frac{N^{2/3}}{{N'}^{4/3}\log N}\right)=o(1).
\]
于是这些分数最终相同，极限为 \(\gamma\)，推出有理性。

## 有限样本

[有理矩阵枚举](verify_gamma_bernoulli_oddternary.py)先取二元最小值作上界，配方后对 \(s,t\) 的椭圆作精确整数枚举，对 \(a\) 只需检验上下取整。十个样本全部严格下降。\(N=147\) 时最短向量为 \(\pm(3,27,23)\)，\(m_N/b_N\approx0.00073415\)。这没有验证无穷多阶的严格下降。
