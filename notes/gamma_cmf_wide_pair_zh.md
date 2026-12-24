# 两个小分母参数之间的距离

沿用[大幅约分的必要条件](gamma_cmf_wide_den_zh.md)，记 \(T=n\log n\)。设 \(l<m\)，二者均与 \(T\) 同阶，且 \(h=m-l=O(n)\)。则
\[
 \log q_l+\log q_m\ \ge\ l-\tfrac12 T-h\log n-o(T).
\]
故若两个分母对数都是 \(o(T)\)，则参数距离至少为 \((1/2-o(1))n\)。

## 第一列的整数关系

写 \(U=U_m\)。先证 \(0\ne b\in\mathbb Z^3,\ bU(1)=0\) 蕴涵
\(\log\|b\|_\infty\ge(1/2-o(1))T\)。
取 \(0<\lambda<1/2,\ M=\lfloor\lambda n\rfloor,\ L=\lfloor(3-1/\sqrt{\log n})M\rfloor\)。
构造次数至多 \(M\) 的非零三元行 \(p\)，使 \(pU=O(z^L)\)。第 \(j\) 项用 \(j!\) 乘未知整数，按[宽范围估计](gamma_cmf_wide_den_zh.md)，去掉阶乘后可使整数对数大小为 \(o(T)\)。

用[三阶方程](gamma_cmf_three_flag_zh.md)的矩阵 \(T(z)\) 施行递推 \(p\mapsto z\theta p+zpT(z)\)。前三行在函数域上独立。否则前 \(a\le2\) 行张成稳定行空间，其湮灭子是非零真正的稳定列空间，高度至多 \(aM+\binom a2<n\)（互补子式给出同一高度），与一次齐次空间的分类冲突。
三行的行列式在原点至少消失 \(L\) 阶，因为把第一列替换为与 \(U\) 的配对后行列式乘上 \(Q(z)\)，而 \(Q(0)=1\)。行列式次数至多 \(3M+3\)，所以在 1 处的消失阶为 \(o(n)\)。对外积递推至首次非零，故前 \(o(n)\) 步内有三行在 1 处独立。

特化所得行均整，对数大小至多 \(M\log n+o(T)\)。与 \(U(1)\) 配对后乘 \(\operatorname{lcm}(1,\ldots,2n)\)，所得整数均被 \(L!\) 整除。事实上，原输出第 \(k\) 项系数为若干 \(j!(k-j)!\) 的整数倍之和，且 \(\binom kj\) 整除上述最小公倍数，递推在输出上只施加 \(z\theta\)。选两行与 \(b\) 组成非零整数行列式 \(J\)。由[本原性](gamma_cmf_primitive_zh.md)与伴随矩阵，
\[
 L!\mid \operatorname{lcm}(1,\ldots,2n)J,\qquad
 \log|J|\le\log\|b\|_\infty+2M\log n+o(T).
\]
令 \(\lambda\uparrow1/2\) 即得。

## 转移与公因子

令 \(Y_s=((n-\theta)^iQ_{n,s}(1))_{0\le i\le2}\)，算子在特化前作用。由降参公式及微分方程，
\[
 sY_{s-1}=L_{s-n}Y_s,\qquad
 L_D=\begin{pmatrix}D&1&0\\0&D&1\\ n^2&-2n&1\end{pmatrix}.
\]
记 \(e=(1,0,0),\ w=eL_{l+1-n}\cdots L_{m-n},\ A=m!/l!\)，则 \(wY_m=AQ_{n,l}(1)\)。行 \(w\) 与 \(e\) 独立。第一步后行 \((a,b,c)\) 满足 \(a>0,b>c\ge0\)，由 \(D>2n+1\) 可知右乘保持这些条件。以 \(\operatorname{diag}(1,n,n^2)\) 作基变换，各矩阵元素均为 \(O(m)\)，故 \(\log\max(\|w\|,A)\le h\log n+o(T)\)。

写 \(Q_s=Q_{n,s}(1),\ g=\gcd(Q_l,Q_m)\)。非零行
\[
 (Q_m/g)w-(Q_l/g)Ae
\]
湮灭 \(Y_m\)。从 \(Y_m\) 到 \(U_m(1)\) 的换基只增加 \(O(\log n)\) 的对数大小。因 \(\log Q_s\le T+o(T)\)，由整数关系下界，
\[
 \log g\le T/2+h\log n+o(T).
\]
固定 \(\epsilon>0\)。每个 \(\epsilon l<p\le l\) 的素数，充分大时若不整除 \(q_lq_m\)，就必须同时整除 \(Q_l,Q_m\)。这是因为两个常数项 \(c_l,c_m\) 的分母均含该素数，且 \((R_s-c_s)Q_s\) 为整数。素数定理和 \(\epsilon\downarrow0\) 给出结论。
