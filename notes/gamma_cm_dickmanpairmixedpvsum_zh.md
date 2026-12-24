# 两条射线的有限和与有理平移

采用[五列条件](gamma_cm_dickmanpairmixedpv_zh.md)的记号，令 \(L=\operatorname{lcm}(1,\ldots,N)\)，
\[
 J_b=D\sum_{j=0}^N(-b)^j/j!,\quad
 U_0=H_N,\quad U_1=\sum_{1\le i<j\le N}1/(ij),
\]
\[
 R_{b,h}=\sum_{j=1}^{N-1}\frac{(-b)^j(N-j)!}{D j}
 (H_{N-j}+1/j)^h\qquad(h=0,1).
\]
有精确同余
\[
 -\sum_{j=1}^{N-1}\frac{(-b)^j}{j^{1+h}j!}
 -\frac{J_b T_{b,h}}{bD}\equiv U_h-R_{b,h}
 \pmod{L^{-h}\mathbb Z}.
\]

证明中将 \(T_{b,h}\) 写为 \([z^h]\sum_{s<N}(1+z)_s(-b)^{-s}\)。乘积中 \(J_b\) 下标 \(r\le s\) 的部分，常数项为整数，一阶系数属于 \(L^{-1}\mathbb Z\)。对 \(r=s+j+1\) 的部分用
\[
 \sum_{s=0}^{N-j-1}\frac{(1+z)_s}{(s+j+1)!}
 =\frac{1/j!-(1+z)_{N-j}/D}{j-z}.
\]
逐项相减即可验证。乘积中还带 \(-(-b)^j\) 因子。\(j=0\) 对应的商在零点可去，前两项系数正是 \(U_0,U_1\)。其余项给出结论。

## 消掉有理部分后的必要条件

取 \(0\le\lambda<2/5,\ \rho=(2+\lambda)/4\)。定义
\[
 B_h(a)=\frac{6a^{h+1}}{h+1}+\sum_b c_b R_{b,h}.
\]
若 \(a=\gamma\) 且 \(\gamma\) 有理，则对任意 \(1\le k\le D^\lambda\) 和任意整数 \(j_\pm\) 有
\[
 \max\left\{\max_b |j_b|/D,\ 
 \max_{h=0,1}\left\|k B_h(a)+\sum_b j_bT_{b,h}/D\right\|\right\}
 \ge D^{-\rho-o(1)}.
\]
对固定有理 a 无条件成立。事实上取 \(M=L^2,\ k'=Mk,\ l_b=M(k c_b J_b/b+j_b)\)。由于 \(M U_h\) 及同余误差乘 M 后为整数，五列条件中的两项取模误差等于上式相应带符号误差乘 \(-M\) 后取模，另有 \(O(M k/D)\) 的截断误差。另两项误差至多 \(M|j_b|/D+O(M k/D)\)。这里 \(\log M=O(N)\)，且 \(1-\lambda>\rho\)，故若原式突破固定正幂，仍违反五列下界。该下界的证明允许 \(k'\le D^{\lambda+o(1)}\)。

尤其，直接将 \(6a,3a^2\) 两项一起丢弃会得到 a 为零的无条件下界。把 k 限定为某个未知有理分母平方的倍数，再试图只用两个 R 的组合打破下界，这一方案行不通。更一般地若两项平移都可在误差 \(D^{-\rho-\lambda-\epsilon}\) 内用公分母 \(D^{o(1)}\) 的有理数代替，先乘公分母再用 a 为零的下界即可排除固定正幂的突破。此处需要的是极高精度的近似，不能由普通有理逼近自动得到。
