# 八阶广义特征值的算术性质

沿用[谱估计](gamma_eight_spectrum_zh.md)的 \(A,B,V_d\)。这些广义特征值均为单根，且都不等于 1。若采用 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 中的主结论，则每个广义特征值在 \(\mathbb Q(\pi)\) 上都超越。这里对预印本的使用是条件性的。

## 单调性

令 \(W(u)=uK(u)\)，则 \(W\) 从 0 严格递增至无穷。事实上用[完全单调性计算](gamma_eight_monotone_zh.md)里的函数 \(A_0(x)=8x\sinh^4(x)\,288K(2x)\)，有 \(W(2x)=A_0(x)/(1152\sinh^4 x)\)。分母在各偶数次 \(m\ge4\) 的系数为正，对应分子系数与分母系数之比在 \(m=4,6,8,10\) 时为零，对偶数 \(m\ge12\) 为
\[
 1+\frac1{1152}\left(9m^2-200m-\frac{159m^2-264m}{2^{m-2}-1}\right).
\]
这些比值严格递增，因为第一个二次式递增而分式递减。对幂级数之商求导，在分子中配对不同次数的两项即得严格递增。两端极限由核的展开得到。

## 特征向量的根

对特征向量 \(f=x(1-x)r(x)\)，令 \(W(-\log \alpha)=\lambda\)。其方程是
\[
 \int_0^1 r(x)h(x)(\alpha-x)\,d\nu(x)=0
 \quad(\deg h\le d-2),
\quad
 d\nu=\frac{x^2(1-x)^2}{-x\log x}
 \frac{W(-\log x)-\lambda}{\alpha-x}\,dx .
\]
这是开区间上的正测度，全部矩有限。所以 \((\alpha-x)r(x)\) 是次数恰为 \(d-1\) 的正交多项式，全部根单且在 \((0,1)\)。这也可直接取变号点的乘积为试验多项式证明。故每个特征空间一维，\(r\) 次数恰为 \(d-2\)，且
\[
 f'(1)\ne0,\qquad f''(1)/f'(1)=2+2r'(1)/r(1)>0.
\]
## 排除 1

写 \(A-B=D+\zeta(2)T\)，其中
\[
 D(f)=\sum C_n[x^n]f^2,\quad
 T(f)=\frac1{288}\sum P(n)[x^n]f^2.
\]
这两个型都有有理系数，因 \(f(1)=0\) 消去 \(\gamma\)。若 1 为特征值，\(\det(D+zT)\) 在超越数 \(\zeta(2)\) 处为零，故恒等为零。但此处核一维，其伴随矩阵是核向量与自身外积的非零倍数，故行列式导数为零要求 \(T(f)=0\)。用 \(\theta=x\,d/dx\) 展开得到
\[
 T(f)=\frac{210}{288} f'(1)(f''(1)+f'(1))>0.
\]
矛盾。

## 素数对数

由 Schanuel 结论应用于 \(2\pi i\) 和全部 \(p\le2d\) 的素数对数，得这些数代数独立。它们的有理线性独立性来自实虚部和唯一分解。若 \(\lambda\ne1\) 在 \(\mathbb Q(\pi)\) 上代数，则
\[
 \det(D+\zeta(2)T+(1-\lambda)B)=0
\]
是素数对数上的多项式关系，因为 \(B(f)=-\sum [x^n]f^2\log n\)。其最高齐次部分为 \((1-\lambda)^{d-1}\det B\)，由正定性知非零，矛盾。

此处对数独立性的应用恰在 \(f(1)=0\) 的空间上，\(\gamma\) 已被消去。这个论证没有推出 \(\gamma\) 的无理性。


