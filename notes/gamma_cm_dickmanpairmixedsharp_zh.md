# 整数关系的最优主项

沿用[三行 Padé 矩阵](gamma_cm_dickmanpairmixedpade_zh.md)，令 \(H_m(b)\) 为
\((1,V_m(b),\theta V_m(b))\) 的非零整数线性关系最小无穷范数。对 \(1\le b\le C m\) 的正整数，一致有
\[
 \frac12 m\log m-m\sum_{p\mid b}\frac{\log p}{p-1}-O_C(m)
 \le\log H_m(b)\le \tfrac12 m\log m+O_C(m).
\]
扣减项一致为 \(o(m\log m)\)，因为小于 \((\log m)^2\) 的素数用全体整数求和至多 \(O((\log\log m)^2)\)，更大素数用 \(\log b\) 控制。特别二次幂时误差为 \(O_C(m)\)。

## 延长系数公式

取 \(N=\lfloor m/2\rfloor\)。前篇的 R 现可能有根大于 m。对 \(N<l\le m+N\)，直接将第 l 项写为
\[
 [x^l](AV_m+B\theta V_m)=
 \frac{m!}{l!(l-1)!(m+N-l)!}
 \sum_{j=0}^N(a_j+(l-j)b_j)T_j(l)\frac{D_N}{D_j}(l).
\]
这里先求多项式商再代入，故 \(l>m+j\) 时对应项为零，括号和仍等于 \(R(l)\)。同一公式用于次数降至 \(N-1\) 时仍覆盖到 \(3N-1\)，因 \(3N-1\le m+N-1\)。所以原行列式论证完整保留，其余的系数估计完全不变。[矩阵复算](verify_gamma_dickmanpairmixedpade.py) 同时覆盖两种 N。

## 上下界

前篇的整数行列式 J 满足 \(b^{3N}\mid (m-1)!J\)。展开替换后的第一列时，取值的幂次至少为 \(3N\)。每个行多项式的 i 次系数绝对值至多 \(m^{N-i}e^{O(m)}\)，包括 C，因为 \(V_m,\theta V_m\) 的 j 次系数至多 \(m^{-j}e^{O(m)}\)。故第一列每项至多
\(m^N e^{O_C(m)}(b/m)^{3N}\)。
于是
\[
 3N\log b-m\sum_{p\mid b}\frac{\log p}{p-1}
 \le\log|J|\le \log\|h\|_\infty+2N\log m+3N\log(b/m)+O_C(m).
\]
这给出下界。另一方面三元组乘 \((m-1)!\) 后为绝对值至多 \(T=m!e^{O_C(m)}\) 的整数。用三个坐标均在 0 到 \(\lceil4\sqrt T\rceil\) 的整数行取内积，必有两个相等，得到上界。

## 更长的下标区间

前篇的权重论证因此适用于 \(m\le d\le m+l\)，其中 \(l\le(1/2-\epsilon)m\)，\(b\le Cm\)，且 \(\max|w_i|\le e^{O(m)}\)。任何非零有理加权输出 \(S=\sum_{i=0}^l w_i V_{m+i}(b)\)（整数权重）都满足
\[
 \log\operatorname{den}S\ge (m/2-l)\log m-m\sum_{p\mid b}\frac{\log p}{p-1}-O_C(m).
\]
事实上先乘最简分母，再作同样的递推展开即可，隐含常数还可依赖权重的指数界。
