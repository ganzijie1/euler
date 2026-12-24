# 两个相邻取值点对完全加性变化的限制

记 \(L_k^d(n)=\sum_{j=-k}^k(-1)^j\binom{2k}{k+j}d(n+j)\)，其中 \(d\) 为至多次指数增长的完全加性函数。令 \(c_k\) 为[精确插值](gamma_bernoulli_tangent_zh.md)中的系数。若对 \(s=1,2\) 都有
\[
 \limsup_{m\to\infty}\left|\sum_{k=1}^m c_k L_k^d(m+s)\right|^{1/m}<3,
\]
则 \(d(n)=C\log n\)。

## 将两行合并

写 \(a_n=\sum_{j=0}^n(-1)^j\binom njd(1+j)\)，\(S\) 为下标后移算子，\(Sa_n=a_{n-1}\)。记 \(T=S^2-S\)，\(b_k=(-1)^kc_k\)。令 \(Y_{2m}\) 为假设中 \(s=1\) 的和，令 \(Y_{2m+1}\) 为 \(s=1\) 的和减去 \(s=2\) 的和。则
\[
 Y_n=\sum_{\ell=0}^{m-1} b_{m-\ell} T^\ell a_n,\qquad m=\lfloor n/2\rfloor.
\]
事实上在 \(d\) 的输入上平移一步等于恒等算子减去前向差分 \(I-E\)，其中 \(Ed(j)=d(j+1)\)。故中心项 \(k=m-\ell\) 对应把 \(a_{2m-2\ell}\) 的下标向前作 \(\ell\) 次差分。这正是 \(T^\ell a_{2m}\)。两行相减多做一次差分，得到奇数式。

## 加权估计

取 \((1+\sqrt5)/2<r<\sqrt3\)，使两个假设中的上极限均小于 \(r^2\)。对充分大 \(n\) 令 \(Z_n=Y_n/b_m\)。由 \(b_m\sim-2h\log(2m)/m\)，有 \(Z_n=O(r^n)\)。取负下标项为零，写
\[
 Z_n=\sum_{\ell\ge0} T^\ell a_n+R_n .
\]
令 \(M_n=\max_{0\le j\le n}|a_j|r^{-j}\)，\(\rho=r^{-1}+r^{-2}<1\)。则
\[
 |R_n|r^{-n}\le M_n\left(\sum_{\ell<m}|b_{m-\ell}/b_m-1|\rho^\ell+
 \sum_{\ell\ge m}\rho^\ell\right)=o(1) M_n .
\]
前半段比值一致有界且固定 \(\ell\) 时趋于 1，后半段至多 \(O(m)\) 并有几何衰减。对上式施加 \(1-T\)，得到
\[
 |a_n|r^{-n}\le O(1)+o(1)M_n.
\]
因此 \(M_n\) 有界。特别地偶阶差分增长率至多 \(r^2<3\)，[完全加性限制](gamma_bernoulli_additive_zh.md)给出结论。
