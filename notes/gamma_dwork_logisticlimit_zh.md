# 固定平方网格上负质量有正下界

取[总变差临界值](gamma_dwork_logisticthreshold_zh.md)中的 \(c>c_*,\ b=1+\lfloor cN^2\rfloor\)，令 \(X=2T,\ \sigma=2/\sqrt c\)。记 \(\mathcal F_\sigma\) 为实轴上实值的偶整函数 f，满足
\[
 |f(z)|\le C_f e^{\sigma|\Im z|},\qquad |f(\sqrt j)|\le1\quad(j=0,1,\ldots).
\]
则前篇最小总变差具有极限
\[
 \lim_{N\to\infty} V_N=\sup_{f\in\mathcal F_\sigma}\mathbb E f(X)>1 .
\]
特别地，虽然 \(c\) 可以任意大，只要固定不变，整数格点上的权重负质量都不能趋零。

## 上界

只考虑实权重，整数化由前篇知只增加 \(o(1)\)。记 \(R=\sqrt{b-1}\)。取实权重对偶问题的最优多项式 \(F_N(x)=P_N(1+x^2)\)，次数至多 \(2N\)，在 \([-R,R]\) 一致有界于 \(C_c\)。对 \(|w|\ge1,\ z=R(w+w^{-1})/2\)，由最大模原理
\[
 |F_N(z)|\le C_c |w|^{2N}.
\]
固定紧集上 \(\log|w|=|\Im\arcsin(z/R)|\)，故可沿上极限子列再取子列，局部一致收敛到 \(\mathcal F_\sigma\) 中的函数。区间内由有界收敛，区间外由前篇 \(I=o(1)\)，可将期望传至极限。

## 下界

给定 f 及 \(0<\epsilon<1\)，在 \([-R,R]\) 上将 \(f((1-\epsilon)x)\) 截断为 \(2N\) 次 Chebyshev 多项式。取充分小的固定 \(v>0\)，在 \(|w|=e^v\) 上函数界为 \(C_f\exp((1-\epsilon)\sigma R\sinh v)\)，故截断误差为
\[
 O_{f,v}\big(\exp((1-\epsilon)\sigma R\sinh v-2Nv)\big)=o(1).
\]
截断仍为偶多项式。其期望同样由前篇尾估计收敛至 \(\mathbb E f((1-\epsilon)X)\)。由 Cauchy 估计，f 在实轴的导数一致有界。因 \(\sqrt{j+1}-\sqrt j\to0\)，在充分远处 \(|f|\le1+o(1)\)，而有限个格点在伸缩后值连续，故
\[
 \limsup_{\epsilon\downarrow0}\sup_{j\ge0}|f((1-\epsilon)\sqrt j)|\le1.
\]
缩放至格点范数不超过 1，依次令 N 趋于无穷及 \(\epsilon\) 趋零，得到下界。

## 严格大于 1

若上式右端为 1，格点限制 \(f\mapsto(f(\sqrt j))_j\) 上的期望泛函对所有满足同类增长条件的偶整函数均受格点上确界控制，包括格点限制为零的情形（乘任意实数）。取格点值趋零的子空间，按 Hahn–Banach 延拓到 \(c_0\)，得到 \(\sum|\mu_j|\le1\)，
\[
 \mathbb E f(X)=\sum_j\mu_j f(\sqrt j).
\]
在 \(|u|<\sigma\) 时取 \(f(x)=\cos(ux)(\sin(\delta x)/(\delta x))^2\)，令 \(\delta\downarrow0\)，得到同一邻域内的特征函数恒等式。取 \(u=0\) 知 \(\sum\mu_j=1\)，故各项非负。

令 Y 在 \(\pm\sqrt j\) 等分质量 \(\mu_j\)。对固定 k，\((2\sin(hx/2)/h)^{2k}\) 是频率不超过 \(k|h|\) 的三角多项式，故 h 充分小时在 X 和 Y 的期望相等。令 h 趋零，由 Fatou 引理有 \(\mathbb E Y^{2k}\le\mathbb E X^{2k}\)。X 有指数尾，累加双曲余弦级数即知 Y 也有指数矩。因此特征函数解析延拓后在整个实轴相同，违背 X 连续、Y 离散。证毕。
