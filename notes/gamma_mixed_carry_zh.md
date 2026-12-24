# 伯努利校正项给出的相邻整数差

记 \(M_n=2\operatorname{lcm}(1,\ldots,n)\)，\(n\) 遍历素数幂，\(k=\lfloor\log_2 n\rfloor,\ m=2^k\)。定义取整及中心余数
\[
 [z]=\lfloor z+1/2\rfloor,\qquad \langle z\rangle=z-[z].
\]
只用一列伯努利数计算
\[
 T_m=\sum_{s=1}^{m-1}\frac{(k4^s-k+1)B_{2s}}{2s\,m^{2s}},\qquad
 f_n=\langle M_nT_m\rangle.
\]
若 \(i<n\) 为相邻素数幂，\(n=\ell^a\)，则
\[
 d_n=[\ell f_i-f_n],\qquad
 \gamma\notin\mathbb Q\ \Longleftrightarrow\
 d_n\ne0\text{ 对无穷多个 }n\text{ 成立}.
\]

## 取整与切换截断点

令 \(g_t=H_t-1/(2t)\)，\(G_m=kg_{m/2}-(k-1)g_m\)。由[双尺度展开](gamma_floor_ein_bits_zh.md)或直接分别取 Euler–Maclaurin 余项，有
\[
 |G_m+T_m-\gamma|\le
 (k4^m+k-1)|B_{2m}|/(2m^{2m+1})
 =\exp(-(2+2\log(\pi/2)+o(1))m).
\]
这里 \(M_n G_m\) 为整数，且 \(M_n\le e^{(2+o(1))m}\)。故
\(u_n=M_nG_m+[M_nT_m]=M_n\gamma-f_n+\epsilon_n\)，
其中 \(|\epsilon_n|\le e^{-0.8m}\) 对充分大 \(n\) 一致成立。于是
\[
 u_n-\ell u_i=\ell f_i-f_n+\epsilon_n-\ell\epsilon_i .
\]
左边为整数，最后两项之差最终小于半格，故整数差正好等于 \(d_n\)。在同一尺度内，差值中的误差项精确抵消。若 \(n\) 为 2 的幂，必须保留相邻两个余数以处理尺度变化。若 \(\gamma\) 有理则 \(u_n=M_n\gamma\) 最终成立，反之若整数差最终为零，则 \(u_n/M_n\) 最终恒定，极限为 \(\gamma\)。

[程序](check_gamma_mixed_carry.py)以有理数求 \(d_n\)，用独立区间计算核对。对从 16 开始到 2048 的 330 次过渡，正数 173 次，负数 145 次，零 12 次。尺度变化点 \(32,64,128,256,512,1024,2048\) 的结果依次为 \(0,1,-1,0,-1,0,0\)。初试取 \(m/2-1\) 项在 \(n=29\) 未达到程序要求的 \(1/100\) 精度，上述结果均用 \(m-1\) 项。

## 恢复完整整数差所需的前缀

设 \(b=\lfloor\log_2\ell\rfloor+2\)，\(P_b(x)=2^{-b}(\lfloor2^bx\rfloor+1/2)\)。对充分大下标，
\[
 d_n=[\ell P_b(f_i)-P_1(f_n)] .
\]
事实上两次取中点引起的总误差最多为
\(\ell/2^{b+1}+1/4\le 1/2-2^{-b-1}\)，余下的 \(2^{-b-1}\) 大于截断误差，因为 \(2^b\le4n\)。因此只需前一个中心余数所在的 \(b\) 位二进制区间及本次余数的符号。程序对 330 次过渡也逐一比较了此公式和完整余数的结果。
