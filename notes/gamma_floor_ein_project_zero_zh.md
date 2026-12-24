# 总权重为零时的局部截断

记 \(m=2^k\) 及 \(D_j=H_j-k(H_j-H_{\lfloor j/2\rfloor})\)。存在绝对常数 \(c,C>0\)，使每个分母 \(v\le\exp(c k^2/\log k)\) 的有理数 \(u/v\) 在 \(k\) 充分大时满足
\[
 \left|D_m+u/v-\gamma\right|\ge\exp(-C k^2/\log k).
\]

## 正测度

取 \(h(x)=\log x-\psi(x)-1/(2x)\)。Binet 积分给出
\[
 \gamma-D_m+\frac{k+1}{2m}
 =k h(m/2)-(k-1)h(m)=\int_0^\infty\frac{d\mu_k(t)}{m^2+t},
\]
其中
\[
 d\mu_k(t)=\left(\frac{k}{e^{\pi\sqrt t}-1}-\frac{k-1}{e^{2\pi\sqrt t}-1}\right)dt.
\]
密度严格为正。矩 \(M_j=(k4^{j+1}-(k-1))|B_{2j+2}|/(2j+2)\)，其中 \(B_s\) 为 Bernoulli 数。对 \(0\le j\le2d\)，它们的绝对值及公分母均至多
\(\exp(O(d\log(d+1)+\log k))\)。公分母界直接由 \(B_s=\sum_{i=0}^s(-1)^i i!\,{s\brace i}/(i+1)\) 得到。

## 连续两阶正交多项式

置 \(X=m^2\)，令 \(p_d\) 为首一正交多项式，
\[
 Q_d(X)=p_d(-X),\qquad
 P_d(X)=\int\frac{p_d(-X)-p_d(t)}{X+t}\,d\mu_k(t).
\]
用 Hankel 方程解 \(p_d\)。正定性保证矩阵可逆，清分母后用余子式界，可将 \(P_d,Q_d\) 同乘一个正整数变为整系数，所有系数及乘数至多
\[
 H_d=\exp(O(d^2\log(d+1)+d\log k)).
\]
以下用加帽记号表示放大后多项式。写 \(I=\int d\mu_k/(X+t)\)。把 \(1/(X+t)\) 展开前 \(d\) 项并利用正交性，得到
\[
 |\widehat Q_d(X)I-\widehat P_d(X)|\le
 X^{-d-1}\exp(O(d^2\log(d+1)+d\log k)).
\]
两相邻阶给出的比值必不同。事实上未放大的 \(P_{d+1}Q_d-P_dQ_{d+1}\) 由无穷远处展开是有界多项式，常数项非零，因为
\(\int p_d(t)t^d d\mu_k=\int p_d(t)^2d\mu_k>0\)。

取 \(d=\lfloor\delta k/\log k\rfloor\)，其中 \(\delta>0\) 充分小。再取 \(c>0\) 充分小。对 \(r=u/v+(k+1)/(2m)\)，有 \(\operatorname{den}(r)\le 2mv\)。上式在相邻两阶乘以 \(2mv\) 后均小于 \(1/2\)。至少一阶满足 \(2mv|\widehat Q_d(X)r-\widehat P_d(X)|\ge1\)。减去误差并用 \(|\widehat Q_d(X)|\le(d+1)H_d X^d\) 即得开头结论。

## 应用到相邻截断

在[截断比](gamma_floor_ein_project_ratio_zh.md)的分子分母中，同时对截断位置 \(m+i,\ |i|\le w\) 作相同的整系数组合，系数和为零、最大绝对值为 \(H\)，组合后分母非零。若
\[
 w\log m+\log H=o(k^2/\log k),
\]
则所得比值不可能给出分母乘误差趋零的序列。因为消掉公共前缀后，除以第 \(m-w\) 项的 \(m^{m-w}/(m-w)!\)，剩下的权重共有一个大小至多 \(\exp(O(w\log m))\) 的分母，各 \(D_{m+i}-D_m\) 也有此界的公共分母。故所得比值是 \(D_m+u/v\)，其中 \(\log v=O(w\log m+\log H)\)。而对每个 \(m/2<p<m\) 的素数，\(D_m=(1-k)H_m+kH_{m/2}\) 的分母均含 \(p\)。添加 \(u/v\) 至多消去乘积不超过 \(v\) 的这些素数，故最终分母至少为 \(\exp((1/2-o(1))m)\)。与开头下界合用即得。
