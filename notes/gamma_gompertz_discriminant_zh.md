# 约尽公因子后的 Gompertz 行列式仍有阶乘级高度

令 \(F_n(X)=\det(XB_n-A_n)\)，令 \(D_n\) 为全部系数的正最大公因数，\(f_n=F_n/D_n\)。则
\[
 \frac{23}{637}\le
 \liminf_{n\to\infty}\frac{\log H(f_n)}{n^2\log n}
 \le \limsup_{n\to\infty}\frac{\log H(f_n)}{n^2\log n}
 \le\frac35 .
\]
特别地，即使约尽公因子，\(|f_n(G)|\to\infty\)。上下界的证明都不需要假设 \(\gamma\) 的有理性。

## 实数端的单根

按[误差谱](gamma_gompertz_spectrum_zh.md)，每个误差 \(G-\lambda\) 都严格为正，可唯一写成 \(r(y)\)，其中 \(y>0\)。对应矩阵的核维数等于 \(y\operatorname{Id}-J_n\) 的核维数。因三对角矩阵的次对角元全为正，核向量由第一坐标唯一决定，维数至多一。因 \(B_n\) 正定，广义特征值问题可化为实对称特征值问题，故代数重数也是一。这说明整数判别式非零。

## 平移后的低次系数

取[整数公因子](gamma_gompertz_content_zh.md)中的 \(S\)。矩阵 \(SB_n-A_n\) 的第 \(i,j\) 项被 \(((i+j)!)^2\) 整除，尤其含 \((i!j!)^2\)。故任一 \(k\) 阶子式都被
\[
 C(k)=\prod_{i=0}^{k-1}(i!)^4
\]
整除。在 \(F_n(S+X)\) 中，第 \(j\) 项系数是上述矩阵的 \(n-j\) 阶子式与 \(B_n\) 互补子式乘积的带符号和。

取 \(1<t<n\)，令 \(L=C(n-t)/\gcd(C(n-t),D_n)\)。于是 \(f_n(S+X)\) 的前 \(t\) 个系数均被 \(L\) 整除。其与导数的 Sylvester 矩阵用升幂排列输出坐标时，最初的 \(t-1\) 个输出坐标全是 \(L\) 的倍数。故
\[
 L^{t-1}\mid \operatorname{Res}(f_n,f_n').
\]
这里用到首一平移保持结式。结式为非零整数，其绝对值至多 \((2n-1)!(nH(f_n))^{2n-1}\)。

## 比较

置 \(h_n=\log H(f_n)/(n^2\log n)\)。由[高度上界](gamma_gompertz_content_zh.md)知
\(\log D_n=(1-h_n+o(1))n^2\log n\)。取 \(t=\lfloor\alpha n\rfloor\)，得到
\[
 2h_n\ge\alpha(2(1-\alpha)^2-1+h_n)+o(1).
\]
故下极限至少为 \(\alpha(1-4\alpha+2\alpha^2)/(2-\alpha)\)。取 \(\alpha=1/7\)，得 \(23/637\)。上界来自已知的公因子。又
\[
 \log|f_n(G)|=\log H(f_n)-(32/(3\pi)+o(1))n^{3/2},
\]
故绝对值趋于无穷。
