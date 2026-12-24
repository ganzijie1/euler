# 奇数分母全部约数层的秩

使用[跨素数平均](gamma_toeplitz_mixed_zh.md)中的 \(Y_m(u)\)。设 \(m>1\) 为奇数，\(D=\varphi(m)/2\)，\(\omega(m)\) 为不同素因子数。令
\[
 V_m=\operatorname{span}_{\mathbb Q}\{\log p\ (p\mid m),\quad
 Y_m(u)-Y_m(1)\ ((u,m)=1)\}.
\]
则
\[
 \dim V_m=D-1+\omega(m),\qquad V_m\cap\overline{\mathbb Q}=0.
\]
只要 \(m\) 为合数，全部 \(1<d\mid m\) 的 \(Y_d(u)\) 模有理数后的有理秩就是
\[
 D-1+\omega(m)+\mathbf1_{\gamma\notin\mathbb Q+V_m}.
\]

## 平均值

将正弦对数按既约分母 \(d\) 分组。每组对数之和等于 \(\log\Phi_d(1)\)，仅在 \(d=p^j\) 时非零。于是沿用[素数幂的计算](gamma_toeplitz_prime_trace_zh.md)得到
\[
 \overline Y_m=\gamma-\sum_{p^h\parallel m}
 \left((p+1)\frac{p^h-1}{p-1}-h\right)\log p .
\]
若 \(m\) 含不同素因子 \(p,r\)，则
\(\overline Y_p+\overline Y_r-\overline Y_{pr}=\gamma\)。
若 \(p^2\mid m\)，则前两层的均值也能恢复 \(\gamma\)。再用第一层均值可得到每个 \(\log p\)。

## 非平凡偶特征

以 \(\varphi(m)^{-1}\sum_u\chi(u)Y_m(u)\) 为 Fourier 系数。设 \(\chi\) 由导子 \(f>1\) 的本原偶特征诱导，下文在素数处均取本原特征值。只有 \(f\mid d\mid m\) 的分母组有贡献，每组给出
\[
 -\frac{1}{\varphi(d)}
 \left(\sum_{a\in U_d}\chi(a)\sec^2(\pi a/d)\right)
 \left(\sum_{a\in U_d}\bar\chi(a)\log|1-\zeta_d^a|\right),
 \qquad U_d=(\mathbb Z/d)^\times.
\]
在 \(d=f\) 处第二因子由对数的 Abel 展开等于
\(-\tau(\bar\chi)L(1,\chi)\)，非零。第一因子由正割与余割关系和余割的部分分式展开等于
\(2f^2(4\bar\chi(2)-1)L(2,\chi)/\pi^2\)，也非零。

对一般 \(d\)，第一因子相对 \(f\) 层多出
\((d/f)^2\prod_{p\mid d,p\nmid f}(1-\chi(p)/p^2)\)。
第二因子多出 \(\prod_{p\mid d,p\nmid f}(1-\bar\chi(p))\)。后者由对数的倍乘公式逐层求和得到，每个新素数首次出现时须扣除非单位提升。

因此总系数相对 \(f\) 层乘以以下各项之积。对 \(p^h\parallel m\) 且 \(p^e\parallel f,\ e>0\)，局部项为 \(\sum_{j=0}^{h-e}p^j\)。对 \(p\nmid f\)，设 \(z=\chi(p)\)，局部项为
\[
 1+\frac{p^2}{p-1}(1-z/p^2)(1-\bar z)\sum_{j=0}^{h-1}p^j .
\]
因为 \(\Re((1-z/p^2)(1-\bar z))=(1+p^{-2})(1-\Re z)\ge0\)，每个局部项都非零。

## 为什么下层没有遗漏

和[素数幂的交集论证](gamma_toeplitz_prime_trace_zh.md)一样，在对数底数上作用分圆自同构，并固定代数系数。Baker 定理保证操作良定义。于是层内差值的轨道有全部 \(D-1\) 个非平凡特征，至多又只有 \(D-1\) 维。均值投影把它们消去，保留独立的 \(\log p\)。

对 \(d\mid m\)，把 \(Y_d-\overline Y_d\) 拉回 \(U_m\)。它在每个非平凡偶特征上的系数与 \(Y_m\) 的相应系数之比，若 \(f\nmid d\) 则为零，否则为上述局部乘积之比。比值属于特征值域，且随特征的代数共轭同步变化。把平凡特征的比值也取零，Fourier 反演得到有理系数的平移算子，故下层差值都已在 \(V_m\) 中。由非零代数系数对数形式的超越性即得所述秩公式。

综上，增加任意有限个奇数分母时，可在其最小公倍数层统一分析。全部非平凡特征及素数对数都能分开，平凡特征中共同的 \(\gamma\) 仍需单独处理。
