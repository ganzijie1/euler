# 奇数节点乘积给出的纯有理逼近

取 \(a\) 为大于 \(m\) 的最小奇数，\(C=\sum C_i[n_i]\) 为[奇数节点权重](gamma_bernoulli_odd_zh.md)，\(S=4^m\)。设
\[
 U=2SC-C*C,\quad A_m=\sum_n U_n(H_n-1/(2n)),\qquad D_m=\operatorname{den}(A_m).
\]
其中 \([n]*[l]=[nl]\)。则
\[
 16^m\gamma-A_m\sim \frac{2\cdot16^m}{\pi^2}
 \frac{(m!)^2}{\prod_{i=0}^m n_i^2}
 =\exp(-(\log(27/16)+o(1))m).
\]
这里所有对数精确相消，误差最终为正。[分母下界](gamma_bernoulli_oddsquareden_zh.md)说明清分母后误差发散。[精确分数和区间计算](verify_gamma_bernoulli_oddsquare.py)在 \(m=96\) 时给出误差与主项的比约为 0.9972174，\(\log D_m/m^2\) 约为 9.068094。

## 核在原点附近的界

令 \(F=C/S,\ r_m=(m!)^2/\prod n_i^2\)。写 \(R(n)=\gamma+\log n-f_n\)，线性延拓。由正积分和支配收敛，
\[
 R(F)/r_m\to \int_0^\infty w(t)\frac{\sinh(\pi\sqrt t)}{\pi\sqrt t}dt=1/\pi^2.
\]
对 \(1\le j\le m\)，在 \(|t|=j^2/4\) 上有
\[
 \left|\sum_n\frac{F_n}{n^2+t}\right|
 =r_m\left|\frac{\prod_{l=1}^m(1+t/l^2)}{\prod_{i=0}^m(1+t/n_i^2)}\right|\le r_m e^{3j}.
\]
分子至多 \(e^{\pi j/2}\)，分母倒数至多 \(\exp((m+1)j^2/(2m^2))\)。由 Cauchy 估计，
\[
 |\sum_nF_n n^{-2j}|\le r_m e^{3j}(4/j^2)^{j-1}.
\]

## 卷积项

负次矩在卷积下相乘。对乘积节点的 Binet 核作 \(m\) 项有限几何展开，得到
\[
 |R(F*F)|\le r_m^2\sum_{j=1}^m
 \frac{4(2j-1)!}{(2\pi)^{2j}} e^{6j}(4/j^2)^{2j-2}
 +\|F\|_1^2\frac{4(2m+1)!}{(2\pi)^{2m+2}m^{4m+4}} .
\]
和式的无穷延拓收敛，因第 \(j\) 项的 \(j\) 次根为 \(O(j^{-2})\)。由二项式公式 \(\|F\|_1=e^{O(m)}\)，余项为 \(e^{-2m\log m+O(m)}\)。因此 \(R(F*F)=O(r_m^2)\)。最后 \(U=S^2(2F-F*F)\) 的质量为 \(S^2\)，对数和为零，结论成立。
