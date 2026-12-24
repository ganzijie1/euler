# 阶乘和的两列整数向量生成本原子格

令 \(r\ge3\)，\(N_1,\ldots,N_r\) 为任意非负整数。设
\[
 w_j(t)=\frac{\prod_{i=1}^r(N_i-t)_{\underline j}}
                  {\prod_{s=1}^j(s+t)^{r-1}},\qquad
 u_h=\sum_{j\ge0}j^h w_j(0),\quad
 v_h=\sum_{j\ge0}\left.\frac{d}{dt}((j+t)^h w_j(t))\right|_{t=0}
\]
其中 \(0\le h<r\)。两列在第二小参数之后截断。下面给出一个只用初等同余和递推的证明，说明 \(u,v\in\mathbb Z^r\) 且
\[
 \gcd_{i<j}(u_i v_j-u_j v_i)=1.
\]

## 对素数取余

记 \(f_j(X)=X_{\underline j},\ B_i(j)=\binom{N_i}j\)。有
\[
 w_j(0)=j!\prod B_i(j),\qquad
 w'_j(0)=-\sum_i f'_j(N_i)\prod_{l\ne i}B_l(j)
 -(r-1)j!H_j\prod B_i(j).
\]
这给出整性。对任意素数 \(p\)，令 \(N_i=d_i+p e_i,\ 0\le d_i<p\)。当 \(j<p\) 时，取模后就是参数 \(d_i\) 的同一项。若 \(j\ge2p\)，则 \(f_j(X)\) 模 \(p\) 含 \((X^p-X)^2\)，且 \(p\mid j!H_j\)，后者由每个乘积删去一个因子后仍含 \(p\) 可知。故这些项都消失。

令 \(j=p+s,\ 0\le s<p\)。在模 \(p\) 下
\[
 f'_{p+s}(N_i)=-f_s(d_i),\quad
 (p+s)!H_{p+s}=-s!,\quad
 B_i(p+s)=e_i\binom{d_i}s.
\]
分别用 \(f_{p+s}=(X^p-X)f_s\)、Wilson 定理及二项式展开即可。此块对 \(u\) 的贡献为零，对 \(v\) 的贡献恰为小参数的 \(u\) 乘
\[
 C_p=\sum_i\prod_{l\ne i}e_l+(r-1)\prod_i e_i .
\]
故只需证明每个参数均小于 \(p\) 时两列独立。

## 小参数的下降

取 \(t^2=0\)，考虑
\[
 Y(z)=\sum_j w_j(t)z^j,\qquad D_t=\theta+t .
\]
系数递推给出 \(D_t^{r-1}Y=z\prod_i(N_i-D_t)Y\)，零次项由 \(r\ge3\) 保证。可先在有理数上计算，再按整性取模。在 \(z=1\) 处，前 \(r\) 项 \(D_t^hY\) 排成的列即 \(u+tv\)。利用方程将 \(D_t^rY\) 表成低阶项，得到一个只依赖参数、与 \(t\) 无关的整数矩阵 \(T\)，使下一阶列为 \(T(u+tv)\)。

若一个参数为 \(1\le h<p\)，将其减一后的列记为 \(u',v'\)。直接约去下降阶乘的一个因子得
\[
 (hI-T)(u+tv)=(h-t)(u'+tv').
\]
故若左侧原始两列相关，下降后的两列也相关，因为右边仅以可逆三角矩阵作列变换。逐次降到全部参数为零，得到前两个标准基向量，矛盾。于是每个素数处均独立，结论成立。

## 精确公因子

特殊地取 \(N=(n,\ldots,n,m)\)，\(m\ge n\)，令 \(c_0=(r-1)H_n+H_m,\ D=\operatorname{lcm}(1,\ldots,m)\)。则[前文](gamma_cmf_candidate_lattice_zh.md)的 \(U(1)=u,\ V(1)=v+c_0u\)。由本原性，对任意整数 \(a,b\) 有
\[
 \gcd_{\rm 坐标}\big(D(bV(1)-aU(1))\big)=\gcd(bD,bDc_0-aD).
\]
这是因为原始两列模任何素数线性无关，故去掉两系数的公因子后不再有公共素因子。等价地，整数映射 \(x\mapsto(xu,xv)\) 满射到 \(\mathbb Z^2\)。

[精确检验](verify_gamma_cmf_primitive.py)枚举秩 3 至 6、参数从 0 到 10 的全部 12298 个有序不降元组，直接算二阶子式的最大公因子。另检验 324 组误差向量公因子。
