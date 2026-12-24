# 欧拉常数对数逼近中权重大小的临界网格

取 \(M=4,\ b=1+\lfloor cN^2\rfloor,\ c>0\) 固定。设 \(D=\operatorname{lcm}(1,\ldots,2N+1)\)，满足[伯努利矩条件](gamma_dwork_logisticshort_zh.md)的整数权重的最小归一化总变差为 V，即最小化 \(\sum |W_n|/D\)。记
\[
 \Phi(c)=2\operatorname{arsinh}\frac{2}{\pi\sqrt c}-\sqrt{\pi^2 c+4}.
\]
则
\[
 V\asymp_c 1+\sqrt N\exp(N\Phi(c)).
\]
对任意固定实数 s，还能在此量级下取得
\[
 \left|\frac1{2D}\sum_{n=1}^b W_n\log(n/4)-s\right|
 \le\exp(-N\log N+O_c(N)).
\]
因此同时取 \(s=-\gamma\) 和有界总变差的临界值为
\[
 c_*=\frac4{\pi^2\sinh^2 u}=0.17801274379\ldots,\qquad u\tanh u=1,\quad u>0.
\]
须 \(c>c_*\)。等号处总变差量级为 \(\sqrt N\)。

## 证明

先考虑实权重。取 \(Y=T^2\)，其中 T 的密度为 \(\pi/(2\cosh^2\pi t)\)，记 \(Z=1+4T^2\)。定义
\(R_j(x)=T_j(2(x-1)/(b-1)-1)\)，右边 \(T_j\) 为 Chebyshev 多项式。实权重最小总变差是泛函 \(P\mapsto\mathbb E P(Z)\) 在格点最大范数下的范数。由[离散上确界证明](gamma_dwork_logisticshort_zh.md)，区间范数至多是格点范数的 \(O_c(1)\) 倍，因为插值阶数可以取充分大的 c 相关常数。对 \(x>b\) 由交错极值性质，次数至多 N 且格点范数不超过 1 的多项式满足 \(|P(x)|\ll_c R_N(x)\)。反向取 \(P=R_N\) 及常数 1。因此实权重最小总变差可比于
\[
 1+I,\qquad I=\mathbb E[1_{Z>b}R_N(Z)] .
\]

写 \(c_N=(b-1)/N^2,\ t=Ny\)，代入区间外 Chebyshev 公式得
\[
 I\asymp N\int_{\sqrt{c_N}/2}^{\infty}
 \exp\{N(2\operatorname{arcosh}(2y/\sqrt{c_N})-2\pi y)\}\,dy.
\]
括号内函数在 \(y=\sqrt{c_N/4+1/\pi^2}\) 有唯一内点最大值 \(\Phi(c_N)\)，二阶导数为负。固定小邻域内用上下二次函数夹住，邻域外紧段有固定指数损失，远尾导数小于 \(-\pi\)，故 \(I\asymp_c\sqrt N e^{N\Phi(c)}\)。这里 \(N|c_N-c|\le1/N\)。解 \(\Phi(c)=0\) 得上述临界值。

## 加入对数项

用区间上 \(\log x\) 的前 N 次 Chebyshev 截断 P，系数绝对值在正次数 j 为 \(2r^j/j\)，其中 \(r=(\sqrt b-1)/(\sqrt b+1)\)。区间误差为 \(O_c(1)\)。在 \(x>b\)，直接估计截断和会多出 \(\log N\)。改用端点值 \(P(b)=O(\log N)\)，写 \(R_j(x)=\cosh(jv)\)，由幂级数知
\[
 0\le R_j(x)-1\le (j/N)^2(R_N(x)-1).
\]
故 \(|P(x)|\ll\log N+R_N(x)\)，外段常数项乘尾概率指数小，得到 \(\mathbb E|P(Z)|=O_c(1+I)\)。所以前节权重的对数值在相同量级内。

对数行到多项式行空间的格点最大范数距离有依赖 c 的正下界，沿用前篇高阶差分证明，只需将 \(3^k\) 换为 \((C/c)^k\)，再按 c 取充分大的固定 k。由对偶可用 \(O_{c,s}(1+I)\) 总变差精确匹配 s。最后按前篇相邻差分逐步舍入，总代价 \(\operatorname{poly}(N)2^N/D=o(1)\)，末项误差至多 \(N!/(b-N-1)^{N+1}\)。这给出同量级的整数权重及所述精度。

## 与次数的区别

当 \(c_*<c<1\)，可同时得到 \(h(C_0)=O_c(\log N)\) 和超指数实精度，而[次数下界](gamma_dwork_logisticresidue_zh.md)仍为 \(\exp((1-\sqrt c+o(1))N)\)。总变差大也未必意味着高度大，因为素数指数可互相抵消。这里求出的临界值针对总变差。
