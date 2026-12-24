# 两个最近整数与一个实误差

采用[两个方向](gamma_bessel_pair_zh.md)的 \(X_n,Y_n\)，以及[三项修正](gamma_bessel_odd_zh.md)的 \(c_1,I,N\)。取正整数 \(b\)。令 \(k_n,l_n\) 分别为 \(bX_n,bY_n\) 的最近整数，遇到平局固定一种选法。则 \(2b\gamma\in\mathbb Z\) 当且仅当
\[
 D_n l_n-U_n k_n=bV_n^2\quad\text{对所有充分大的 }n,
 \qquad bX_n-k_n-bIc_1/N=o(n^{-2}).
\]
第二个条件只用一个已知的修正项。证明不需要 \(D_n,U_n\) 互素。

## 公因子的上界

记 \(g_n=\gcd(D_n,U_n)\)，\(t=J/I\)。有
\[
 g_n\ll\sqrt{D_n}.
\]
事实上 \(U_n+tD_n=u_n=O(1/n)\)。在[连分数估计](gamma_bessel_block_zh.md)中写 \(I_j=a_j I+b_j J\)。对 \(j\ge1\) 有 \(|b_j|\le C(j-1)!\)，因为递推 \(b_{j+1}=b_{j-1}-jb_j\) 在除以 \(j!\) 后使前两项的归一化最大值至多增大 \(1+1/(j(j-1))\) 倍，对 \(j\ge2\) 这些因子乘积有界。

置 \(Q=D_n/g_n\)，取最小整数 \(k\) 使 \(k!>2eQ\)。由于 \(\log D_n=4n\log n+O(n)\)，有 \(k=O(n)\)。用 \(j=k,k+1\) 中至少一个满足 \(a_jQ-b_jU_n/g_n\ne0\)，得
\[
 1\le Q I_j/I+ |b_j|\,|u_n|/g_n
 <1/2+C k!/(ng_n).
\]
由 \(k!\le2ekQ\) 得到上界。

## 由整数行列式得到同一分数

令 \(B_n=W_n-4H_nD_n,\ C_n=Z_n-4H_nU_n\)，均为整数。两行二阶子式的 Plücker 恒等式及 \([B,C]=-V_n\) 给出
\[
 D_n C_n-U_n B_n=V_n^2 .
\]
这里大写 \(B,C\) 无下标时指[矩泛函](gamma_bessel_basis_zh.md)。由
\(X_n=B_n-2\gamma D_n+e_n,\ Y_n=C_n-2\gamma U_n+e'_n\)，且两误差均趋零，得必要性。

反向假设条件成立，则
\[
 x_n=\frac{bB_n-k_n}{D_n}
     =\frac{bC_n-l_n}{U_n},
 \qquad |x_n-2b\gamma|=o(1/(n^2D_n)).
\]
故分母整除 \(g_n\)。又 \(D_{n+1}/D_n\sim16n^4\)，所以 \(g_ng_{n+1}\ll n^2D_n\)。两相邻分数若不同，间距至少为 \(1/(g_ng_{n+1})\)，与上述小误差矛盾。因此最终 \(x_n=2b\gamma\) 为固定分数。由其分母整除全部充分大 \(D_n\) 及 \(D_n\equiv1\bmod n\)，它为整数。
