# 两条无理逼近的消元与欧拉常数的上界

对正整数 \(m\) 记
\[
 G_m=\gamma+\log m-H_m+\frac1{2m},\qquad
 Z_m=\sum_{j\ge1}\frac1{4^{j+1}m^2+2}.
\]
则有
\[
 Z_m<G_m<
 \frac1{16}\left(\frac1{m^2}+\frac1{4m^2+2}+Z_m\right).
\]
左右两端均无理。事实上 \(Z_m=(4m^2)^{-1}\sum_{j\ge1}(4^j+1/(2m^2))^{-1}\)，可用 Peter Borwein 的无理性定理，见 [Borwein 与 Zhou 的导言](https://www.cecm.sfu.ca/~pborwein/PAPERS/P142.pdf#page=1)。无理性的引用只用于两端。

由[交换积分](gamma_pollaczek_swap_zh.md)，\(G_m=\sum_{j\ge1}J(2^jm)\)。分别取 \(n=3,4\) 时
\[
 \frac{P_3(x)}{r_3(x)}=\frac1{4x^2+2},\qquad
 \frac{P_4(x)}{r_4(x)}=\frac3{16x^2}+\frac1{16(x^2+2)}.
\]
误差一正一负。代入 \(x=2^jm\) 求和，两条级数只差一次移位、常数项和倍数。消除 \(Z_m\) 得
\[
 G_m<C_m=\frac1{15}\left(\frac1{m^2}+\frac1{4m^2+2}\right).
\]
在 \(m=1\) 处为 \(\frac12+Z_1<\gamma<55/96+Z_1/16<26/45\)，其中末式由 \(Z_1<G_1<C_1\) 得到。

对 \(m\to\infty\)，Euler–Maclaurin 公式给出
\[
 C_m-G_m=\left(\frac1{240}-\frac1{252}\right)m^{-6}+O(m^{-8})
 =\frac1{5040m^6}+O(m^{-8}).
\]
所以取 \(m=2^k\)，置 \(V_m=H_m-1/(2m)+C_m\)，有
\[
 (k+1)V_m-kV_{2m}-\gamma\sim\frac{k}{5120m^6}.
\]
有理组合的分母仍然很大。对充分大 \(m\) 及每个 \(m<\ell\le2m\) 的素数，除非 \(\ell\mid(2m^2+1)(8m^2+1)\)，只有 \(H_{2m}\) 贡献负赋值，且 \(\ell\nmid k\)。故既约分母的对数至少 \(m-o(m)\)。
