# 二阶差分的整数提升与对偶刚性

对充分大的整数 \(R\)，设 \(f\) 为取值于 \(\mathbb R/\mathbb Z\) 的完全加性函数，\(b,\lambda\in\mathbb R\)。假设
\[
 \|b+f(n)+\lambda U(n)\|\le\eta,\qquad
 R/4\le n\le C R(\log R)^3,\qquad
 \eta\le c(\log R)^{-10}
\]
其中 \(C\) 充分大，\(c\) 充分小，范数是到最近整数的距离。则存在
\[
 t\equiv\lambda\pmod{2L_{2R}},\qquad |t|\ll R^2\eta,\qquad
 \|b+t\gamma\|+\max_{n\le 2R}\|f(n)+t\log n\|\ll\eta\log R.
\]
这里没有预先假定 \(\lambda\) 在小素数处的同余。

## 整数仿射函数

令 \(J=\lceil10\log R\rceil\)。由 \(B_m\) 的四项关系，\(\|\lambda/d_m\|\le4\eta\)。在不同的二进区间上使用[错位插值](gamma_cubic_dual_interpolate_zh.md)，可得对所有 \(R\le n\le 12JR\)
\[
 \|\Delta^2(\lambda/n)\|\le \delta=C_1\eta(\log R)^7
\]
（只取三个下标都在区间内的差分）。选实数 \(F(n)\equiv\lambda/n\bmod1\) 使 \(|\Delta^2 F(n)|\le\delta\)。前两项任取，之后逐项取最近代表。

对 \(1\le a\le J\)，函数
\[
 K_a(n)=aF(an)-F(n)
\]
在有定义处为整数。因步长 \(a\) 的二阶差分是 \(a^2\) 个单位二阶差分之和，\(|\Delta^2 K_a|\le(a^3+1)\delta<1\)。故 \(K_a(n)=A_a n+B_a\)，系数为整数。

比较 \(K_a(n)+aK_2(an)\) 与 \(K_2(n)+2K_a(2n)\)，得到
\[
 3A_a=(a^2-1)A_2,\qquad B_a=(a-1)B_2 .
\]
两边在至少两个连续整数处有定义。取 \(a=3\) 得 \(3\mid A_2\)。把 \(F(n)\) 减去整数仿射函数 \(A_2 n/3+B_2\)，全部 \(K_a\) 同时为零，二阶差分不变。

## 一个共同代表

在 \(R\le n\le4R\) 内，\(F(2n)=F(n)/2,\ F(3n)=F(n)/3\)。由步长 \(n\) 的二阶差分有
\[
 |F(n)|/3=|F(3n)-2F(2n)+F(n)|\le n^2\delta .
\]
对 \(1\le a\le J\)，有 \(nF(n)=anF(an)\equiv\lambda\bmod an\)。于是全部 \(nF(n)\) 模 \(L_J\) 同余，且绝对值为 \(O(R^3\delta)\)。由 \(L_J=R^{10+o(1)}\)，这些实数必为同一个 \(t\)。故 \(\lambda-t\) 被区间内每个 \(n\) 整除。区间覆盖 \(1,\ldots,2R\) 每个整数的两倍的某个倍数，得到 \(2L_{2R}\mid\lambda-t\)。

## 控制代表大小

取 \(v_m=e_m-2e_{2m}+e_{4m}\)，\(\lceil R/4\rceil\le m\le\lfloor R/2\rfloor\)。则 \(\|tU(v_m)\|\le4\eta\)。由
\[
 U(v_m)=-3/(64m^2)+O(m^{-4})
\]
得相邻实数 \(tU(v_m)\) 的差是 \(O(|t|/R^3)=O(\delta)=o(1)\)。最近整数因而恒定。两端的 \(U(v_m)\) 相差 \(\gg R^{-2}\)，故 \(|t|\ll R^2\eta\)。最后用[二次幂论证](gamma_cubic_dual_zh.md)得到另外两项。
