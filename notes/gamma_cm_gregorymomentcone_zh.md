# 允许原函数变号的正矩判据

沿用[普通积分等距变换](gamma_cm_gregoryisometry_zh.md)的 \(U,F\)。置
\[
 M(z)=\int_0^1 U(t)t^zdt=\frac{zR(z)}{\prod_{i=1}^N(z+i)},\qquad
 R(z)=\sum_{i=1}^N [t^i]F(t)\prod_{1\le j\le N,\ j\ne i}(z+j).
\]
由分部积分得到这个公式。\(\deg R\le N-2\)，因为 \(F(1)=0\)。只要 \(U\ne0\) 且 \(R(k)\ge0\) 对所有正整数 k 成立，则 \(L\gamma+S_N>0\)，假定对数已消去。事实上
\[
 \mathcal C_U(x)=\sum_{k\ge1}M(k)x^{-k-1}>0\qquad(x>1).
\]
所有原函数定号的正例满足此条件，还可允许 F 在靠近 0 的区间为负。

[50 阶证书](verify_gamma_gregorymomentcone.py)中 \(F'(0)<0\)，而 \(R(1+z)\) 的全部系数非负。它给出
\[
 0<48182294004\gamma-27811574870<2.267\cdot10^{-8}.
\]
实际值约为 \(1.01153\cdot10^{-11}\)。[搜索](search_gamma_gregorymomentcone.py)中的筛选只取 \(c_N=0\) 的行。

## 在负整数处读出线性式

在 \(z=-N\) 展开 \(M(z)=\sum_{j=0}^{N-1}q_j/(z+N-j)\)，留数为 L，常数项为 \(-S_N\)。若 \(L\ne0\)，则
\[
 R(-N)=(-1)^N (N-1)!L/N,\qquad
 -S_N/L=R'(-N)/R(-N)-1/N+H_{N-1},
\]
其中 \(H_{N-1}\) 是调和数。若 \(L=S_N=0\)，则 R 被 \((z+N)^2\) 整除。正整数上的定号排除了消去对数后的这种非零多项式。
