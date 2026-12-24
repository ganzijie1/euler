# 一致保留模 L 权重时的张量次数

取 \(L=L_N=\operatorname{lcm}(1,\ldots,N)\)。存在有限乘积
\[
 Z_N=\prod_i\Gamma(1+r_i)^{a_i},\qquad
 a_i\in L\mathbb Z,\quad a_i r_i\in\mathbb Z,\qquad
 0<r_i\le N^{O(1)}/L ,
\]
各个有理节点分母至多 \(LN^{O(1)}\)，且
\[
 \sum a_ir_i=1,\qquad
 0<\log Z_N+\gamma=\exp(-(2+o(1))N^2),\qquad
 \sum|a_i|=\exp((1+o(1))N).
\]
其权重函数 \(W(v)=\sum a_i\{v r_i\}\) 对所有整数 \(v\) 满足 \(W(v)\equiv v\bmod L\)。

## 求导项

由[多分母网格的加强公式](gamma_polynomial_grids_zh.md)取 \(d=3N\)。设输出节点为 \(x\)，整数权为 \(u_x\)，且 \(xu_x\) 为整数。取节点 \(r=x/L\)，整数权为 \(Lu_x\)。零节点直接删去。由一阶矩及高阶矩，
\[
 \sum Lu_x\log\Gamma(1+x/L)=-\gamma+O(\exp(-(3+o(1))N^2)).
\]
这里节点数、\(x\) 的大小和分母、\(\sum|u_x|\) 都至多为 \(N\) 的固定次幂，余项按对数 Gamma 级数绝对值估计。

## 任意 N 的正误差

取 \(k=\lfloor\log N\rfloor\)。由同一笔记开头的抽屉原理，存在非零整数多项式 \(U\)，系数为 \(0,\pm1\)，次数 \(R=O(k^2\log(2k))\)，且在 1 的实际消失阶 \(s\ge k\)。写 \(N=hs+r\)，\(0\le r<s\)，令
\[
 V(X)=U(X)^h(1-X)^r,\qquad V(X)^2=\sum_j v_jX^j .
\]
则 \(V\) 消失阶恰为 \(N\)，次数至多 \(N^{O(1)}\)，且
\(\log\sum|v_j|\le 2h\log(R+1)+2r\log2=o(N)\)。
加入节点 \(j/L\) 及权 \(L v_j\)，依然忽略零节点。它们的一阶矩为零，且满足两个整除要求。由 Gamma 的积分公式，增加的误差恰为
\[
 E=L\int_0^\infty\frac{V(e^{-t/L})^2}{t(e^t-1)}\,dt>0.
\]
上界由至 \(2N-1\) 次的矩消去得 \(\log E\le-2N\log L+O(N\log N)\)。

对 \(1\le t\le2\)，\(y=1-e^{-t/L}\) 满足 \(1/(2L)\le y\le 2/L\)。在 \(U(1-y)\) 中 \(y^s\) 的系数是非零整数，所有系数绝对值和至多 \((R+1)2^R=\exp(o(N))\)。故 \(|U(1-y)|\ge y^s/2\)，于是 \(|V(e^{-t/L})|\ge2^{-h}(2L)^{-N}\)。这给出 \(\log E\ge-2N\log L-O(N)\)。求导项余量远小于 \(E\)，从而得到所需的双边尺度和正号。

## 张量实现与下界

由[费马曲线公式](gamma_fermat_hodge_zh.md)，所需一阶上同调或对偶的因子数至多为 \(\sum |a_i|\le L\exp(o(N))\)，不计 Tate 因子。对每个共轭嵌入，其 Hodge 指标差为
\[
 D(v)=-2W(v)+\sum a_i .
\]
由权重同余，取 \(v\) 在单位类中模 \(L\) 的像为 \(L/4+1\)，这里 \(8\mid L\) 且充分大的 \(N\) 下每个奇素因子都整除 \(L/4\)。这个单位类可提升到所有节点分母及 \(L\) 的公倍数。则 \(D(v)\equiv -L/2-2\bmod L\)，从而 \(|D(v)|\ge L/2-2\)。任意同时保持这些 Hodge 指标差的曲线一阶上同调张量实现都至少需要 \(L/2-2\) 个因子。故次数的对数主项已最优。

这里对张量次数的限制使用了全部剩余类上的同余。仅要求固定素数处的有限精度时不适用这一指数下界。
