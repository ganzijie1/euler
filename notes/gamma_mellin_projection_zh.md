# 用零阶 Mellin 矩检测短向量空间

采用[素数阶 Jacobi 格](gamma_jacobi_modp_zh.md)，\(h=\lfloor(p-3)/8\rfloor\)。定义 \(V_p\) 为所有 \(J(R)\le1\) 的格向量张成的实空间，取
\[
 M_0(R)=\int_0^1 R(y)\frac{dy}{y}
 =\sum_{m=h}^{p-h}\frac{(-1)^mw_m}{m\binom pm},\qquad
 \rho_p=\sup_{0\ne R\in V_p}\frac{|M_0(R)|}{J(R)} .
\]
空空间取零。若 \(\limsup_{p\to\infty}(\log p)\rho_p=\infty\)，则 \(\gamma\) 无理。

## 一致展开

对整个格的实线性张成空间，一致有
\[
 (p+1)\log^2p\,(S\gamma-A)=M_0(R)+O(J(R)/\log p).
\]
使用 [Mellin 估计](gamma_jacobi_mellin_zh.md) 中的两端截断。端点部分呈指数衰减。在中间部分 \(x=\log((1-y)/y)\) 有界，令 \(v\) 服从密度 \((p+1)v^p\)，令 \(\beta=-\log(1-v)\)。对 \(t>0\)，
\[
 \Pr(\beta-\log p>t)\le 2e^{-t},\qquad
 \Pr(\beta-\log p<-t)\le e^{-e^t}.
\]
于是 \(\mathbb E|\beta-\log p|=O(1)\)。在 \(\beta\ge(\log p)/2\) 上，函数 \(\log^2p/(\pi^2+(\beta-x)^2)\) 对 \(\beta\) 的导数为 \(O(1/\log p)\)，在 \(\beta=\log p\) 时函数值为 \(1+O(1/\log p)\)。余下事件概率至多 \(e^{-\sqrt p}\)。取期望后在中间部分积分，使用 \(\int_\delta^{1-\delta}|R|dy/y\ll_\delta J(R)\)，即得展开。

## 为什么可以用实系数

若 \(\gamma=a/b\)，对充分大的 \(p\)，每个 \(J(R)\le1\) 的格向量都满足 \(|S\gamma-A|<1/b\)，从而 \(S\gamma-A=0\)。同一线性式必在整个 \(V_p\) 上为零，代回展开即得 \(\rho_p=O(1/\log p)\)。这一步省去了对最优实系数取整的要求。

## 可复核的有理数

取独立的短向量 \(R_i\)，令 \(G_{ij}=\langle R_i,R_j\rangle_J\) 以及 \(v_i=M_0(R_i)\)。在这些向量张成的空间上，上确界平方恰为 \(v^{\mathsf T}G^{-1}v\)。所有数据均为有理数。

[检验程序](check_gamma_mellin_projection.py) 仅选 Fourier 系数绝对值和不超过 1 的向量。下列六组均达到整个格的秩，所以所得值就是 \(\rho_p\)。下表显示取近似平方根后的值。

| \(p\) | 实维数 | \(\rho_p\) |
|---:|---:|---:|
|29|14|6.52122|
|43|20|5.98074|
|61|30|6.10929|
|83|41|5.89982|
|101|52|5.99236|
|127|67|6.04409|

有限样本不能判断极限。维数估计本身也不够，单个超平面 \(\ker M_0\) 就能使上确界为零。需要控制实际短向量空间与这个超平面的夹角。
