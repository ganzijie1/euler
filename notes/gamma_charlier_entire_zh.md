# 在全部正整数点记录欧拉常数的整函数

取[极点展开](gamma_charlier_poles_zh.md)的 \(F_0\)。置
\[
 V(z)=\frac{F_0(z)}{\Gamma(1-z)},\qquad
 U(z)=e^{-z\log z}V(z).
\]
则 \(V\) 整，\(U\) 在割平面上全纯。对一切正整数 \(n\)，有
\[
 V(n)=n^n,\qquad V'(n)=n^n(1+A_n-\gamma),\qquad
 U(n)=1,\qquad U'(n)=A_n-\gamma-\log n .
\]
在零点有 \(V(0)=1,\ V'(0)=-\gamma\)。因 \(n^n A_n\) 的分母整除 \(\mathrm{lcm}(1,\ldots,n)\)，若 \(\gamma\) 有理，则 \(V\) 在 \(0,\ldots,n\) 的全部一阶导数共有一个至多指数增长的分母。相应导数的绝对值仍可达 \(n^{n+O(1)}\)。

## 证明

交换求和后有
\[
 F_0(z)=\sum_{\ell\ge0}\frac{z}{z-\ell}\frac{(-z)^\ell}{\ell!}\binom z\ell .
\]
确实，将 \(z/(z-r)\binom{z-r}{\ell-r}\) 改写成 \(z/(z-\ell)\binom{z-r-1}{\ell-r}\)，再对 \(0\le r\le\ell\) 求和即可。零次项为 1，其余项在零点至少二阶消失。

在 \(z=n\) 时，只有 \(\ell=n\) 提供极点，留数为 \(n(-n)^n/n!\)。用 \(\mathrm{FP}\) 记 Laurent 常数项，则
\[
 \frac{\mathrm{FP}_n F_0}{\mathrm{Res}_n F_0}
 =1+\frac1n+H_n+A_n-2H_n .
\]
前三项由 \(\ell=n\) 的分子取对数导数给出，余项来自 \(\ell<n\)，令 \(i=n-\ell\) 后用[单和公式](gamma_charlier_window_zh.md)。所有更高项均在 \(n\) 消失。由 \(1/\Gamma(1-z)=\Gamma(z)\sin(\pi z)/\pi\) 及 \(\psi(n)=H_{n-1}-\gamma\) 即得全部等式。
