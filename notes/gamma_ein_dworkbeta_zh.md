# 二进截断的 Beta 平均与指数小的实误差

令 \(b\ge2\) 为整数，\(0<x<2b\)。在[二进截断](gamma_ein_dworktwo_zh.md)中把 a 替换为 \(2xU\)，其中 U 服从参数 \(1/2,b-1/2\) 的 Beta 分布。因 \(\mathbb E U^k=(1/2)_k/(b)_k\)，有
\[
 Q_{m,b}(x)=\mathbb E R_m(2xU)=H_m+\sum_{k=1}^m\frac{\binom mk(-x)^k}{k(b)_k}.
\]
置 \(G_{m,b}(x)=H_{b-1}-Q_{m,b}(x)\)。则
\[
 G_{m,b}(x)-\gamma-\log x=
 \frac{\Gamma(b)}{2\pi i}\int_{b-i\infty}^{b+i\infty}e^t t^{-b}
 \sum_{k>m}\frac{(1-x/t)^k}{k}\,dt .
\]

## 证明

对 \(|1-z|<1\)，
\[
 H_m+\sum_{k=1}^m\binom mk(-z)^k/k
 =-\log z-\sum_{k>m}(1-z)^k/k,
\]
由求导及代入 \(z=1\) 即可。令 \(z=x/t\)，沿积分线有 \(|1-x/t|<1\)。对 \(e^t t^{-b}\) 作竖线积分得到 \(1/\Gamma(b)\)，由 \(y^{b-1}e^{-by}/\Gamma(b)\) 在 \(y=1\) 处的 Fourier 反演直接验证。再对 b 求导时保持积分线固定，就得到 \(\log t\) 项对应 \(\psi(b)=H_{b-1}-\gamma\)。尾和绝对值和不超过 \(-\log(1-|1-x/t|)=O_{b,x}(\log(2+|t|))\)，故可逐项积分。

## 指数界

取 \(b=m=2^h\)，分别令 \(x=b,\ b/2\)。沿 \(t=b(1+iy)\)，置 \(w=|1-x/t|\)。则
\[
 w^2=1-\frac{c}{1+y^2},\quad c=1\ \text{或}\ 3/4,\qquad
 \frac w{\sqrt{1+y^2}}\le\frac1{2\sqrt c}.
\]
这是对二次式 \(u(1-cu)\) 取最大值。尾和至多 \(w^m\log(1/(1-w))\)。保留 \(t^{-b}\) 中归一化后的两次幂以保证可积，其余 \(b-2\) 次用上述最大值。由 Stirling 公式
\[
 |G_{b,b}(x)-\gamma-\log x|
 \ll \sqrt b\,(2\sqrt c)^{-b}.
\]
故有理数
\[
 V_h=hG_{b,b}(b/2)-(h-1)G_{b,b}(b)
\]
满足 \(|V_h-\gamma|\ll h\sqrt b\,3^{-b/2}\)。该平均已改变二进性质，前面为单位 a 证明的二进收敛不能直接移用。
