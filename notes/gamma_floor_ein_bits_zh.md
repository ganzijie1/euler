# 只用一列伯努利数的二进制判据

设 \(k\ge4,\ m=2^k,\ s=m/2-1,\ r=\lceil\sqrt{2m}\rceil\)，记
\[
 L_n=\operatorname{lcm}(1,\ldots,n),\quad W_m=L_mL_r,\quad
 C_j=(k4^j-k+1)B_{2j}/(2j).
\]
定义
\[
 E=2ks,\qquad A_m=\sum_{j=1}^s (W_m C_j)2^{2k(s-j)},\qquad
 R_m=A_m\bmod 2^E\in[0,2^E).
\]
则 \(\gamma\) 无理当且仅当有无穷多个 \(k\) 使
\[
 R_m\ \ge\ 2^{E-\lfloor 3m/2\rfloor}.
\]
也即从余数的第 \(E-1\) 位向下读 \(3m/2\) 位（最低位编号为零），至少出现一个 1。

## 分母

由 von Staudt–Clausen 定理，若 \(p\) 出现在 \(B_{2j}\) 分母中，它的指数为 1 且 \(p-1\mid 2j\)。若 \(p\mid 2j\) 也成立，则 \(p(p-1)\le2j<m\)，故 \(p\le r\)。这样 \(L_m\) 可清掉 \(2j\)，\(L_r\) 补掉额外因子。若 \(p\nmid 2j\)，则 \(p\le2j+1\le m\)，用 \(L_m\) 即可。因此 \(W_m C_j\) 全为整数，并且 \(W_m\mid W_{2m}\)。

还可精确计算
\[
 v_2(A_m)=k+\lfloor\log_2 r\rfloor-2+v_2(k-1).
\]
这是因为 \(s\) 奇，\(v_2(B_{2s})=-1\)，末项具有所写赋值且小于 \(2k\)，其余项都被 \(2^{2k}\) 整除。

## 有方向的误差

沿用[正测度积分](gamma_floor_ein_project_zero_zh.md)。在 \(X=m^2\) 展开 \(s\) 项，因 \(s\) 奇，得到
\[
 0<D_m-\frac{k+1}{2m}+\frac{A_m}{W_m 2^E}-\gamma
 <\frac{(k2^m-k+1)|B_m|}{m^{m+1}}
 =\exp(-(1+\log\pi+o(1))m).
\]
最后一步用 \(|B_m|=2m!\zeta(m)/(2\pi)^m\) 和 Stirling 公式。由素数定理 \(\log W_m=(1+o(1))m\)。且 \(W_m(D_m-(k+1)/(2m))\) 是整数。若 \(\gamma\) 为有理数，则最终 \(W_m\gamma\) 为整数，所以
\[
 0<R_m/2^E<\exp(-(\log\pi+o(1))m)<2^{-3m/2}.
\]

反向设所有充分大的 \(k\) 都有 \(R_m/2^E<2^{-3m/2}\)。令
\[
 x_m=D_m-\frac{k+1}{2m}+\frac{\lfloor A_m/2^E\rfloor}{W_m}.
\]
则 \(W_m x_m\) 为整数，且
\[
 |x_m-\gamma|\le\exp(-(1+\tfrac32\log 2+o(1))m).
\]
因 \(1+\tfrac32\log 2>2\)，最终 \(|x_m-x_{2m}|<1/W_{2m}\)，相邻值必须相等。故极限 \(\gamma\) 为有理数。

以上同样适用于任意固定的 \(1/\log 2<\lambda<\log_2\pi\)，把所读位数改为 \(\lfloor\lambda m\rfloor\)。判据尚未证明这些位在无穷多个尺度上非零。

[精确与区间检查](verify_gamma_floor_ein_bits.py)核验了 \(4\le k\le12\) 的整性、赋值、余数和有向误差。

## 素数幂之前只读对数位

对每个素数幂 \(d=p^a\)，取 \(n=d-1,\ k=\lfloor\log_2 n\rfloor,\ m=2^k\)，令 \(s\) 为不超过 \(9m/20\) 的最大奇数。将前文的 \(W_m\) 改为 \(U_n=210L_n\)，用这个 \(s\) 和 \(U_n\) 重算 \(E,A,R\)。有
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 2^{\lceil\log_2 p\rceil}R\ge2^E
 \quad\text{对无穷多个 }d=p^a\text{ 成立}.
\]
每次只需读余数开头的 \(\lceil\log_2 p\rceil\) 位。

确实，若 \(q\ge11\) 是出现在 \(B_{2j}\) 分母中的素数，则
\(q^{1+v_q(2j)}\le 2jq/(q-1)\le0.99m\)。其余素数由 210 补一个因子。因此 \(U_n C_j\) 都为整数。误差上界的指数常数成为
\[
 \rho=0.9(1+\log(\pi/0.9))>2.
\]
由于 \(m\le n<2m\)，令 \(Y_n=U_n(D_m-(k+1)/(2m))+A/2^E\)，则
\[
 0<Y_n-U_n\gamma<e^{-c n}
\]
对任意固定 \(0<c<\rho/2-1\) 最终成立，且 \(\{Y_n\}=R/2^E\)。有理性蕴含最终所有测试均失败，因为 \(2^{\lceil\log_2 p\rceil}\le 2(n+1)\)。

反之设测试最终全失败。设 \(d'\) 为下一素数幂，\(n'=d'-1\)，有 \(U_{n'}=pU_n\)。写 \(J_n=\lfloor Y_n\rfloor,\ f_n=\{Y_n\}\)。则
\[
 J_{n'}-pJ_n=p f_n-f_{n'}+O(p e^{-cn}).
\]
这里误差项为 \(Y_{n'}-pY_n\)，最终非正。事实上若前后使用同一 \(m\)，则误差项为零。若 \(m\) 增加，旧截断误差在首个省略项与该项减去下一项之间，两项绝对值之比（后一项除以前一项）趋于 \((0.9/\pi)^2<1\)。因此未乘 \(U_n\) 的误差为 \(\exp(-(\rho+o(1))m)\)，在 \(m\) 翻倍时严格下降。于是整数差小于 \(p f_n<1\)，又因 \(f_{n'}<1/2\) 而大于 \(-1\)。故 \(J_n/U_n\) 沿这些下标最终恒定，其极限为 \(\gamma\)。

同一证明也给出用 \(pR\ge 2^E\) 代替二进制前缀测试的等价判据。此时在测试最终失败的假设下仍有 \(p f_n<1\) 和 \(f_{n'}<1/2\)。
