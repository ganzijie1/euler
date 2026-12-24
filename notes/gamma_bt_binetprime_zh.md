# 上界分母在素数 \(2n+1\) 处的跃升

取[有理上界](gamma_bt_binetedge_zh.md) \(R_n\)，若 \(p=2n+1\ge5\) 为素数，则
\[
 p\equiv3\pmod4\Longrightarrow p^2R_n\equiv-2\pmod p,\qquad
 p\equiv1\pmod4\Longrightarrow v_p(R_n)\le-3 .
\]

## 前两段系数

记 \(C(z)=\sum b_jz^{2j+1}\)。由[正矩微分方程](gamma_bt_binetden_zh.md)，\(j<n\) 时 \(b_j\) 在 \(p\) 处整，\(p^2 b_n\equiv -1\)。事实上 \(q_n=[z^{2n}]z/\operatorname{arctanh}z\equiv-1/p\bmod\mathbb Z_p\)，递推左端的系数是 \((p-1)p\)。直到 \(j=2n-1\)，后续递推除数均为单位，右端在乘 \(p^2\) 后模 \(p\) 为零。所以
\[
 p^2 C(z)\equiv-z^p\cosh(4\operatorname{arctanh}z)
 =-z^p\left(1+8\sum_{s\ge1}s z^{2s}\right)
 \pmod{p,z^{4n+1}}.
\]
这里右端作为有理函数展开。该式可由 \(D(z^p)=0\bmod p\) 和递推唯一性检查。

令 \(c_1\) 暂取零，\(c_k=(-1)^{k+1}\Delta^k b_0\) 对 \(k\ge2\)。二项变换给出 \(p^2c_k=0\bmod p\) 对 \(1\le k<n\)，且
\[
 F(x)=\sum_{s=0}^{n-1}p^2 c_{n+s}x^s
 \equiv(-1)^n (1-x)^{-n-1}(1-8x+8x^2)\pmod{p,x^n}.
\]

## 逆矩阵

把 \(p^2(c_{1+i+j})_{0\le i,j<n}\) 的列次序反转，得到模 \(p\) 的下三角 Toeplitz 矩阵，第一列的生成多项式就是 \(F\)。故其反转前的逆矩阵左上角为
\[
 \frac{B_n}{p^2 A_n}\equiv[x^{n-1}]F^{-1}
 =(-1)^n[y^{n-1}]\frac1{(1+y)(1-6y+y^2)}\pmod p,
\]
最后一步用 \(x=y/(1+y)\) 作形式留数代换。

在 \(\mathbb F_{p^2}\) 中置 \(a=(1+\sqrt2)^2,\ b=a^{-1}\)，\(U_j=(a^j-b^j)/(a-b)\)。由部分分式，右侧为
\[
 \frac{(-1)^n}{8}\big((-1)^{n-1}+U_n+U_{n+1}\big).
\]
若 Frobenius 固定 \(\sqrt2\)，则 \(a^n=b^n=1\)，得到 \(U_n=0,\ U_{n+1}=1\)。若 Frobenius 移动它，则 \(a^n=-b,\ b^n=-a\)，得到 \(U_n=1,\ U_{n+1}=0\)。故逆矩阵左上角模 \(p\) 在 \(n\) 奇时为 \(-1/4\)，在 \(n\) 偶时为零。代回 \(R_n=(11/9+A_n/B_n)/2\) 即得。
