# Bernoulli 取值和局部单位

设 \(p\ge5,\ B(z)=-z\zeta(1-z)\)，则 \(B(0)=1,\ B'(0)=-\gamma\)，对正偶数 \(n\) 有 \(B(n)=B_n\)。以下在非负的 \(p-1\) 倍数上插值。与 Kubota–Leopoldt 函数的联系可参阅 [Knospe 的说明和参考文献](https://dmv2019.math.kit.edu/wp-content/uploads/2019/07/Knospe_padicEuler.pdf)。这里按单位平均自行规定归一化。

令
\[
 Z_p(z)=\frac p{p-1}\lim_{k\to\infty}p^{-k}
 \sum_{1\le j<p^k,\ p\nmid j}\exp_p(z\log_p j).
\]
则 \(Z_p(0)=1,\ Z_p'(0)=-\gamma_p\)，且
\[
 Z_p(n)=\frac p{p-1}(1-p^{n-1})B_n.
\]
最后等式从全部幂和中扣除 \(p\) 的倍数后用 Faulhaber 公式得到。为验证前两式的逐项操作，按 \(j=r+pa\) 展开
\(\exp_p(z\log_p r)\sum_{m\ge0}\binom zm(pa/r)^m\)。平均 \(a^m\) 的赋值由幂和多项式除以自变量后的系数下界控制，至少 \(-\lfloor\log_p(m+1)\rfloor\)。因此闭单位盘上一致收敛且允许求导。复端相应函数
\[
 Z_\infty(z)=\frac p{p-1}(1-p^{z-1})B(z)
\]
的一次项恰为 \(-\gamma-\log p/(p-1)\)，与 [Gamma 商](gamma_dwork_branch_zh.md) 一致。

## 有限指数和修正的分类

取 \(E(z)=\sum_{a\ge1}P_a(z)a^z\)，只有有限多个非零有理系数多项式。要求 \(E(n)B_n\) 在全部非负 \(p-1\) 倍数上连续，含零点。充要条件是
\[
 E(z)=(1-p^{z-1})E_0(z),\qquad E_0(z)=\sum_{p\nmid a}P_a(z)a^z.
\]

充分性从 \(Z_p\) 及单位幂的插值得到。必要性取 \(m=n+(p-1)p^k\)。当 \(k\to\infty\)，所有非单位底数的项在 \(E(m)\) 中趋于零；而 \(B_m\) 趋于 \((1-p^{n-1})B_n\)。连续性及 \(B_n\ne0\) 给出每个这样的 \(n\) 上的分解。按正实底数从大到小逐个比较增长率即得指数多项式恒等式。

若再要求 \(E(0)=1\)，则
\[
 (EB)'(0)=-\gamma-\frac{\log p}{p-1}+\frac{E'_0(0)}{E_0(0)}.
\]
末项只含有理数和局部单位的对数，故 \(\log p\) 的系数无法用这些修正抵消。对有限多个素数同时要求连续时，各因子都必须出现，依次剥去后剩下的底数与各素数互素。

