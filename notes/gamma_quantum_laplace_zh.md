# 贝塞尔张量的普通拉普拉斯变换

沿用 [Fresán、Sabbah、Yu 的公式 (2.13)](https://arxiv.org/pdf/2006.02702#page=10) 的正轴分支。令
\[
 P(x)=\prod_{i=1}^d K_0(2a_i x)\prod_{j=1}^b I_0(2b_j x),
 \quad a_i,b_j\in\mathbb Q_{>0},\qquad
 F(s)=s\int_0^\infty e^{-sx}P(x)\,dx.
\]
对有理 \(s>2\sum b_j\)，\(\pi^b F(s)\) 是普通周期。事实上代入 \(K_0(2a x)=\int_1^\infty e^{-ax(u+1/u)}du/u\) 和 \(I_0(2b x)=\pi^{-1}\int_{-1}^1 e^{2bxv}dv/\sqrt{1-v^2}\)，先对 x 积分，分母为 \(s+\sum a_i(u_i+1/u_i)-2\sum b_jv_j\)。正性及收敛保证换序合法。

## 包含所有阶数的消去

将 \(K_0(2a_i x)\) 在零点写成
\[
 \sum_{l\ge0}\frac{(a_i x)^{2l}}{l!^2}(H_l-\log a_i-\log x-\gamma).
\]
取多重下标的总和为 n。令 \(x=u/s\)，贝塞尔乘积中出现的同一个量 \(-\log u-\gamma\) 的各次幂，经过 u 积分后对应下式在零点的导数：
\[
 \int_0^\infty e^{-u}u^{2n} e^{t(-\log u-\gamma)}du
 =e^{-\gamma t}\Gamma(2n+1-t)
 =\prod_{j=1}^{2n}(j-t)
 \exp\left(\sum_{r\ge2}\frac{\zeta(r)t^r}{r}\right).
\]
因此 \(F(s)\) 按 \(s^{-2n}\) 展开的所有系数都属于
\[
 \mathbb Q[\log s,\log a_1,\ldots,\log a_d,\zeta(2),\ldots,\zeta(d)] .
\]
当 \(s>2(\sum a_i+\sum b_j)\) 时可以直接逐项积分，因为取绝对值后增长至多为同一指数函数乘以固定次幂的 \(1+x+|\log x|\)。所以这里包括整个收敛展开。与 \(\gamma\) 有关的显式项在每阶都相消。

## 改动标记的效果

将每个 K 因子换成 \(K_0(2a_i x)+c_i I_0(2a_i x)\)，上述计算仅使 \(H_l-\log a_i\) 换成 \(H_l-\log a_i+c_i\)。以一个因子、\(a_1=1\) 为例，零点常数预先指定为 \(-q\) 等于取 \(c_1=\gamma-q\)。此时
\[
 F(s)=\frac{s}{\sqrt{s^2-4}}
 \left(\operatorname{arcosh}(s/2)+\gamma-q\right)\qquad(s>2).
\]
可由上面的实积分作有理换元直接求出。若 \(\gamma=q\)，则这是纯对数表达式，与普通周期性质相容。若只允许原来的快速衰减方向，则 \(c_1=0\)，变换中同样没有独立的 \(\gamma\) 项。这个计算没有给出从普通周期关系逆推原始常数的办法。
