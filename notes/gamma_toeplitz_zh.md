# Gamma 对称取样的正定阈值

对 \(q>0,b\in\mathbb R\)，令
\[
 f(k)=q\log\Gamma(1+|k|/q)+b|k|,\qquad
 a(k)=f(k-1)+f(k+1)-2f(k).
\]
所有有限矩阵 \((a(i-j))_{0\le i,j<h}\) 半正定恰当 \(b\ge\beta_q\)，其中
\[
 \beta_q=\gamma-\int_0^\infty
 \frac{t-2q\tanh(t/(2q))}{t(e^t-1)}\,dt.
\]
等价地，所有尺寸的最小特征值的下确界恰为 \(2(b-\beta_q)\)。

## 证明

由对数 Gamma 积分公式，\(f\) 是 \((b-\gamma)|k|\) 加上
\[
 q\int_0^\infty\frac{e^{-|k|t/q}-1+|k|t/q}{t(e^t-1)}\,dt .
\]
记 \(r=e^{-t/q}\)。取中心二阶差分后，积分项对应的 Fourier 密度的分子为
\[
 2t-2q(1-\cos\theta)\frac{1-r^2}{1-2r\cos\theta+r^2}.
\]
因为 \(u/((1-r)^2+2ru)\) 随 \(u\ge0\) 增加，最小值在 \(\theta=\pi\) 取得，等于 \(2t-4q\tanh(t/(2q))>0\)。此密度非负，积分平均对应 \(k=0\)，由原式在 \(k=1\) 的收敛性知可积，故可交换积分。再加上常数密度 \(2(b-\gamma)\) 即得 \(a\) 的 Fourier 密度。它在 \(\pi\) 附近连续，因为分子在小 \(t\) 时一致为 \(O_q(t^3)\)。每个有限向量的 Rayleigh 商都至少为密度的最小值，取交错向量 \(((-1)^j)_{j<h}/\sqrt h\) 后由 Fejér 核在 \(\pi\) 处的收敛知下界可逼近。

## 不依赖未知常数的表示

由三 Gamma 函数的正性和递减性，\(a(k)\) 在正整数上递减至零。交错向量因而给出
\[
 \beta_q=-q\log\Gamma(1+1/q)-
 \sum_{k\ge1}(-1)^k q\log\frac{\Gamma(1+(k+1)/q)\Gamma(1+(k-1)/q)}
 {\Gamma(1+k/q)^2}.
\]
特别地 \(\beta_1=\log(\pi/2)\) 由 Wallis 乘积得到。阈值严格递增到 \(\gamma\)，由 \(y-\tanh y\le y^3/3\) 及控制收敛可得
\[
 \gamma-\beta_q\sim\frac{\zeta(3)}{6q^2}.
\]
在有理候选 \(b=\gamma\) 下，每个有限 \(q\) 的矩阵都正定，谱下界以 \(q^{-2}\) 趋于零。

## 奇数层的精确公式

对奇正整数 \(q\)，有
\[
 \beta_q=q\log\pi-\log 2+
 4q\sum_{j=1}^{q-1}(-1)^j\log\Gamma((q+j)/(2q)).
\]
令 \(y=e^{-t/q}\)，则 \(\tanh(t/(2q))/(e^t-1)=y^q(1-y)/((1+y)(1-y^q))\)。展开系数为周期 \(2q\) 的数列，其一周期内非零项是
\(h_q=1,\ h_{q+j}=2(-1)^j\ (1\le j<q),\ h_{2q}=-1\)。
记 \(H(s)=(2q)^{-s}\sum_{i=1}^{2q}h_i\zeta(s,i/(2q))\)。那么
\[
 \gamma-\beta_q=\lim_{s\to0}\left(\Gamma(1+s)\zeta(1+s)-2q\Gamma(s)q^s H(s)\right).
\]
这是先对收敛积分乘 \(t^s\)，在 \(\Re s>1\) 分项计算再延拓所得。由 \(H(0)=1/(2q)\) 及第一项在 0 的常数项为零，有 \(\beta_q=\log q+2q H'(0)\)。代入 [Hurwitz ζ 的导数公式](https://dlmf.nist.gov/25.11.E18) 得结论。

## 不同素数层的独立性

在 [Long 与 Le Blanc 定理 9.2](https://hexagonmath.org/pdf/2612.01535v1#page=25) 的全部假设下，所有奇素数 \(p\) 的 \(\beta_p\) 在 \(E=\operatorname{ecl}(\varnothing)\) 上联合指数代数独立，也可同时加入奇数阶 ζ 值。

事实上 \(e^{\beta_p}\) 在 \(E^\times\) 因子之外有投影权重
\[
 W_p(v)=4p\sum_{j=1}^{p-1}(-1)^j\{v(p+j)/(2p)\}.
\]
其中 \(W_p(1)=p-1,\ W_p(-1)=1-p\)。对每个有限素数集，取 \(v\) 在一个 \(2p\) 层为 \(-1\)，其余层为 1，权重差矩阵便为非零对角阵。再用[单项式的补基论证](gamma_auxiliary_weights_zh.md)即可。
