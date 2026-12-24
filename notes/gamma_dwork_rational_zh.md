# 有理参数的 Gamma 商与素数平移

设 \(p\) 是任意素数，\(a\in\overline{\mathbb Q}^{\times}\)，固定复对数及延拓到代数闭包的赋值 \(v_p(p)=1\)。取正有理数 \(\alpha_i\)、正整数 \(u_i\) 及整数 \(c_i\)。设
\[
 R(s)=a^s\prod_i\left(\frac{\Gamma(\alpha_i+u_i s)}{\Gamma(\alpha_i)}\right)^{c_i},
 \qquad d=-\sum_i c_i u_i .
\]
每个非负整数 \(m\) 给出代数样本 \(R(m)\)。若 \(v_p(R(m))=o(m)\) 沿任一趋于无穷的下标列成立，特别是若这些样本在 \(p\) 进意义下有某个非零极限，则有
\[
 R'(0)=d\gamma+\beta+\mathcal L,\qquad
 v_p^{\log}(\mathcal L)=d/(p-1).
\]
这里 \(\beta\in\mathbb Q\)，\(\mathcal L\) 是带代数系数的代数数对数线性组合。记号 \(v_p^{\log}\) 把每个 \(\log z\) 换成 \(v_p(z)\)，对系数作线性延拓。它作用在对数线性空间上，与通常对一个数取赋值不同。在有理系数上线性良定性来自指数化。代数系数时用 Baker 对数线性无关定理。对本文显式展开的形式等式无需该定理。

## 两个局部量

写 \(\alpha=r/b>0\) 为既约分数。升阶乘 \((\alpha)_n\) 满足
\[
 v_p((\alpha)_n)=n\lambda_p(\alpha)+O_\alpha(\log(n+2)),\quad
 \lambda_p(\alpha)=
 \begin{cases}1/(p-1)&p\nmid b,\\-v_p(b)&p\mid b.\end{cases}
\]
若 \(p\mid b\)，所有 \(r+jb\) 都是单位。否则对每个 \(p^k\) 统计一个剩余类，求和至 \(p^k\le r+nb\) 即可。故样本条件等价于
\[
 v_p(a)+\sum_i c_i u_i\lambda_p(\alpha_i)=0 .
\]
## 用单位根计算对数方向

先设 \(0<r\le b\)，\(\zeta=e^{2\pi i/b}\)。由 Gauss 公式
\[
 \psi(r/b)+\gamma=-\log b+\sum_{j=1}^{b-1}\zeta^{-rj}\log(1-\zeta^j).
\]
直接证明可以先对 \(0<x<1\) 展开各 \(\log(1-\zeta^j x)\)，用单位根筛得到
\(-b\sum_{k\ge0}x^{r+bk}/(r+bk)-\log(1-x)\)。令 \(x\uparrow1\)，与 \(r=b\) 的情形作差即得公式。一般正有理数通过 \(\psi(z+1)=\psi(z)+1/z\) 只增加有理数。

在 \(p\) 处，非平凡单位根 \(\xi\) 的 \(1-\xi\) 只有当阶为 \(p^k\) 时赋值非零，此时为 \(1/\varphi(p^k)\)。这是由非 \(p\) 部分的单位根约化保持阶，以及分圆多项式在 1 的值为 \(p\) 得到。当 \(p\mid b\) 时 \(p\nmid r\)，故把各 \(p^k\) 阶原根的系数加起来，\(k=1\) 时得到 \(-1\)，更高时为零。于是上面的对数部分在 \(v_p^{\log}\) 下为
\[
 -v_p(b)-\mathbf1_{p\mid b}/(p-1)
 =\lambda_p(\alpha)-1/(p-1).
\]
代回 \(R'(0)=\log a+\sum c_i u_i\psi(\alpha_i)\)，结合样本条件即证。

## 一个代数性推论

设 \(d\ne0\)。若 \(\gamma\) 是代数数，则 \(R'(0)\) 是超越数，因为它的对数部分由上述计算非零，且 Baker 定理给出其超越性。反过来若能独立证明这个导数是代数数，便可推出 \(\gamma\) 超越。这里没有证明这样一个例子。

