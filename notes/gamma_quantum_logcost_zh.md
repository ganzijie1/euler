# 同时匹配指数密度的前 k 个对数矩

固定 \(T>4\)。记 \(N_k(T)\) 为所有实函数 \(w\in L^2[0,T]\) 中范数的下确界，条件为
\[
 \int_0^T t^n w(t)\,dt\in\mathbb Z\quad(n\ge0),\qquad
 \int_0^T(\log t)^j w(t)\,dt=\Gamma^{(j)}(1)\quad(0\le j<k).
\]
则
\[
 \log N_k(T)=(\sqrt2+o(1))\sqrt{k\log k}.
\]
结论只涉及平方可积权重，允许有符号。这里没有要求贝塞尔变换在无穷远满足额外的点态衰减。

## 下界

取 \(n=k-1\)，令 \(L_n(u)=\sum_{j=0}^n\binom nj(-u)^j/j!\) 为标准 Laguerre 多项式。由 Rodrigues 公式分部积分得 \(\int_0^\infty L_n(u)^2e^{-u}du=1\)。故
\[
 \sqrt T\|w\|_2\ge\left|\int_0^\infty L_n(\log(T/t))e^{-t}dt\right|.
\]
区间 \([0,T]\) 的贡献一致有界。在 \(t>T\) 时各项为正。取 \(v=\sqrt{n/\log n}\)，只积 \([v,v+1]\)，只留 \(j=\lfloor\sqrt{n\log(v/T)}\rfloor\) 项。此项贡献对数至少为
\[
 -v-1+\log\left(\binom nj\frac{\log(v/T)^j}{j!}\right)
 =2\sqrt{n\log(v/T)}+o(\sqrt{n\log n}).
\]
这给出下界，未使用整数条件。

## 正交基

在 \([0,1]\) 上将 \(1,\log x,\ldots,(\log x)^{k-1},x,x^2,\ldots\) 依次正交化。用下标 \(j=0,1,\ldots\)，前 k 个 \(\lambda_j=0\)，之后依次为正整数。一个归一化基为
\[
 \phi_j(x)=\frac{\sqrt{2\lambda_j+1}}{2\pi i}
 \oint x^z\frac1{z-\lambda_j}
 \prod_{i<j}\frac{z+\lambda_i+1}{z-\lambda_i}\,dz,
\]
围道为正向包围全部非负极点的圆。重极点给出相应的对数幂。先用紧围道使 \(\Re z>-1/2\)，积分后用留数，再对固定 x 扩大围道。对 \(s\ge0\)，在被积式中加上因子 \(1/(s+1+z)\)，由外侧的唯一极点得
\[
 \int_0^1 x^s\phi_j(x)\,dx
 =\frac{\sqrt{2\lambda_j+1}}{s+\lambda_j+1}
 \prod_{i<j}\frac{s-\lambda_i}{s+\lambda_i+1}.
\]
故与前面所有函数正交。对正整数 \(\lambda_j\) 将右边在 \(s=\lambda_j\) 的值乘以留数给出的最高次系数即为 1。零下标块直接展开为 \(L_j(-\log x)\)。

## 构造前段

置 \(r=\sqrt{2k/\log k},\ m=\lfloor r/2\rfloor\)，先匹配前 k 个对数矩以及 \(1\le n\le m\) 的普通矩 \(n!\)。在 \([0,T]\) 上取标准正交基 \(T^{-1/2}\phi_j(t/T)\)。对 \(0\le j<k+m\)，指定其系数为
\[
 T^{-1/2}\int_0^\infty\phi_j(t/T)e^{-t}\,dt .
\]
将这些基向量按指定系数相加即满足全部前段条件。积分中 \(t\le T\) 的贡献一致有界。对于 \(t>T\)，取围道 \(|z|=r\)。每个零参数给出至多 \(1+1/r\) 的因子，正参数不超过 m，每个因子至多 4（充分大的 k）。故系数模长至多
\[
 O_T(1)+O_T(\sqrt r)\exp(k/r+O(r))T^{-r}\Gamma(1+r).
\]
由 \(k/r+r\log r=(\sqrt2+o(1))\sqrt{k\log k}\)，整个前段的范数满足所需上界。

## 保留前段并调整其余普通矩

在第 \(n>m\) 步加一个新的正交基向量的倍数。它在 \(t^n\) 上的积分由前式恰为
\[
 d_n=\frac{T^{n+1/2}}{\sqrt{2n+1}}
 \left(\frac n{n+1}\right)^k
 \prod_{i=1}^{n-1}\frac{n-i}{n+i+1}
 =\frac{T^{n+1/2}}{\sqrt{2n+1}\binom{2n}n}
 \left(\frac n{n+1}\right)^{k-1}.
\]
就近舍入到整数所需的系数不超过
\[
 1/(2d_n)\ll_T (4/T)^n\exp(k/(m+1)).
\]
平方和收敛，且 \(k/(m+1)\le2k/r=\sqrt{2k\log k}\)。因此 \(L^2\) 极限满足全部要求并达到主项上界。有限小 k 可先匹配更多对数矩。

在 \(T=4\) 处，k 至少为 3 时由[二阶差](gamma_quantum_logjets_zh.md)已不可能。k 为 2 时，要使质量 1 的临界权重对数矩为 \(-\gamma\)，由[零频率分类](gamma_quantum_zeromode_zh.md)这与 \(\gamma\) 有理等价。

## 光滑紧支撑时下确界相同

固定 k 和一个满足全部条件的 w。对任意 \(\epsilon>0\)，先取足够大的 N，再用 \(C^\infty_c(0,T)\) 中的函数在 \(L^2\) 范数下以误差 \(\epsilon\) 逼近 w，保持全部 k 个对数矩和前 N 次普通矩。确实，这些泛函的联合像有限维，光滑紧支撑函数在像上稠密，所以满射到该像。在像上选有限多个原像作线性右逆，即可修正任意足够小的有限组误差。

取 \(1<c<T/4\)，采用[区间构造](gamma_quantum_interval_zh.md)中长度为 \(4c\) 的区间与固定卷积核，这次区间紧含于 \((0,T)\)。其第 n 个调整函数 \(Q_n\) 的 n 次矩为 \(2c^n\)。用
\[
 \widetilde Q_n=(-\partial_t(t\,\cdot))^kQ_n .
\]
其 Mellin 变换多出 \(s^k\)，故前 k 个对数矩为零。低于 n 的普通矩仍为零，n 次矩为 \(2n^kc^n\)。每个固定阶导数的范数关于 n 一致有界。顺次将 \(n>N\) 的普通矩舍入到整数，系数绝对值至多 \(1/(4n^kc^n)\)。调整总 \(L^2\) 范数可在一开始选 N 时控制在 \(\epsilon\) 以内，所得级数光滑，支撑紧含于同一开区间。

所以即使要求权重光滑紧支撑，下确界也不变。此时贝塞尔变换在正轴比任何负幂衰减得快。因质量为 1，该变换在零点取值为 1，如需零质量，可减去同一质量的固定变换并相应平移矩数据。

[有理数核验](verify_gamma_quantum_logcost.py)用 Gram 矩阵逐项检查了 192 个幂函数和 78 个对数幂的正交距离平方。
