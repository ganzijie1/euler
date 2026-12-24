# 只看最后一个子式的线性长度判据

在[一致约分估计](gamma_gompertz_fibres_zh.md)中直接取 \(m=0\)。用最后 \(n\) 列定义
\[
 T_n(c)=|\det M(c)_{:,\mathrm{last}\ n}|/g(c),\quad
 Z_n=\min_{\substack{0\le a\le b\le 2^{\lfloor\sqrt n/2\rfloor}\\(a,b)=1}}
 T_n(a/b)/T_n(0).
\]
则
\[
 \gamma\notin\mathbb Q\quad\Longleftrightarrow\quad
 Z_n>2^{-\lfloor 3n\sqrt n/2\rfloor}
 \quad\text{对无穷多个 }n\text{ 成立}.
\]
只用下标 \(O(n)\) 的数列值。最大公因数可以用 Smith 标准形计算。

## 最后一个子式的谱

记 \(h=w-n=4n+O(1)\)。用[紧区间修正](gamma_gompertz_gamma_spectrum_zh.md)表示
\(p_j-\gamma q_j=e^{-1}R_j-T_j\)，此处右端 \(T_j\) 是该篇的紧区间矩。对 \(\deg S<n\)，
\[
 \mathcal Q(t^h S^2)\ge n^h e^{-1}\int_n^\infty S(t)^2 e^{-t}dt.
\]
用平移 Laguerre 多项式展开 \(S\) 得
\[
 \sup_{0\le t\le n/10}|S(t)|^2
 \le n e^{5n}\int_n^\infty S(t)^2e^{-t}dt .
\]
因 \(\mathcal R,\mathcal T\) 的总质量有界，区间 \([0,n/10]\) 上的两项贡献相对于 \(\mathcal Q(t^h S^2)\) 至多 \(O(ne^{5n}10^{-h})\)。在其余区间，紧区间项消失，权重比至多 \(\exp(-(4/\sqrt{10}+o(1))\sqrt n)\)。因此矩阵对 \((p_{h+i+j},q_{h+i+j})\) 的全部广义特征值满足
\[
 |\lambda_i-\gamma|\le e^{-1.2\sqrt n}
\]
对充分大 \(n\) 成立。

## 取整阈值

由约分比较，
\[
 2^{-n}\prod_i\left|\frac{\lambda_i-c}{\lambda_i}\right|
 \le\frac{T_n(c)}{T_n(0)}
 \le (2b)^n\prod_i\left|\frac{\lambda_i-c}{\lambda_i}\right|.
\]
若 \(\gamma\) 有理则取 \(c=\gamma\)，右边至多 \(\exp(-1.2n^{3/2}+O(n))\)。若 \(\gamma\) 无理，沿[收敛分母选出的下标](gamma_gompertz_height_test_zh.md)，取最大 \(n\) 使 \(2^{\lfloor\sqrt n/2\rfloor}<q_{i+1}\)。所有候选均满足
\(|\gamma-c|\ge2^{-\sqrt n-O(1)}\)。于是下界至少为 \(2^{-n^{3/2}-O(n)}\)，即得结论。
