# 整数原像的空档与低次项

记 \(a_n=c_n/\binom Nn\in\mathbb Z,\ B=\max_l|w_l|/\binom Nl\)。设所有非零项的次数属于
\([0,d]\cup[N-D,N]\)，且 \(a_d\ne0,\ d\ge1\)。令 \(R=\max(D+1,d)\)，假设 \(3R\le N\)。则
\[
 B\ge (N/(64e R))^d.
\]

由 [Jacobi 展开](gamma_jacobi_log_zh.md) 有
\[
 (-1)^j a_{N-j}=\sum_{i=0}^{N-j}\binom{N+i}i w_{j+i}.
\]
以二项式卷积求逆得
\[
 (-1)^l w_l=\sum_n a_n\binom{N+1}{l+n+1}.
\]
对 \(l>D\)，高次项消失。令
\[
 U(z)=\sum_{n\le d}a_n\prod_{i=0}^{n-1}(N-z-i)
                         \prod_{i=n+2}^{d+1}(z+i).
\]
这是次数至多 \(d\) 的多项式，且
\[
 U(l)=\frac{(-1)^l w_l}{\binom Nl}\frac{\prod_{i=1}^{d+1}(l+i)}{N+1},
 \quad U(-d-1)=a_d\prod_{i=2}^{d+1}(N+i).
\]
在 \(l=R+j\lfloor R/d\rfloor,\ 0\le j\le d\) 取样，\(|U(l)|\le B(4R)^d\)，因为 \(l+1\le N+1\)。在 \(-d-1\) 处 Lagrange 基的绝对值和至多
\[
 (8d)^d 2^d/d!\le(16e)^d.
\]
故 \(N^d\le |U(-d-1)|\le B(64eR)^d\)，即得结论。

## 稀疏整数原像的输出必为零

取 \(\log N\le h\le N/2\)，整数 \(w_l\) 支撑于 \(h\le l\le N-h\)，\(A\) 为整数。若非零单项式个数 \(q=o(N)\)，且 \(B=O(N)\)，则充分大时 \(S=0\)。若另有 \(L=0,\ B=o(N)\)，则也有 \(A=0\)。

由[单项系数界](gamma_jacobi_block_zh.md)知 \(|c_n|\le e^{o(N)}\)。故所有非零项到两端的最小距离的最大值 \(D=o(N)\)，否则 \(\binom Nn\le |c_n|\) 矛盾。若低端仍有项，其中最高次数 \(d\) 满足 \(D\ge d\ge h\)，因为 Jacobi 展开没有低于 \(h\) 的次数。上节给出 \(\log B\ge d\log(N/(64e(D+1)))\)，与 \(B=O(N)\) 矛盾。

剩下的高端项都有 \(n\ge N-D\)。对每个 \(N/2<p\le N-D\)，有 \(pH_n\equiv1\bmod p\)，故 \(S\equiv pA\equiv0\bmod p\)。由素数定理，这些素数的乘积是 \(\exp(N/2+o(N))\)，而 \(|S|\le\sum|c_n|\le e^{o(N)}\)，故 \(S=0\)。如又消去对数并有 \(B=o(N)\)，由积分上界 \(|A|\le B/(N+1)\) 和整性即知 \(A=0\)。

## 固定阶的支撑下界

即使 \(h\ge1\) 固定，当 \(A\) 整数、\(S\ne0,\ B=O(N)\) 时，仍有 \(q\gg_h N^{h/(h+1)}\)。若使用欧氏范数
\[
 B_2=\left(\sum_l|w_l/\binom Nl|^2\right)^{1/2}=O(N),
\]
则 \(q\gg_h N^{2h/(2h+1)}\)。

只需考虑 \(q=o(N)\) 的子列。此时上节的 \(D\) 实际为 \(O(q)\)。由单项系数界有 \(D\log(N/D)\le O(q\log(eN/q))\)，若 \(D/q\to\infty\)，在 \(D\le\sqrt{Nq}\) 时对数比有正常数下界，在 \(D>\sqrt{Nq}\) 时只用 \(\log(N/D)>1\) 也得到矛盾。因高端质量由大素数强制为零（低端项在模 \(p\) 的 \(pA\) 中没有贡献），低端必有项。上节估计还给出 \(d=o(\log N)\)。

取步长 \(t=\lfloor R/d\rfloor\)，同时采用 \(R+b+jt,\ 0\le b<t,\ 0\le j\le d\) 的 \(t\) 组互不相交的取样。此时 \(l\le3R\)，在插值中保留因子 \((l+1)/(N+1)\le4R/N\)，并将其余因子界为 \(5R\)。插值基绝对值之和至多 \((20e)^d\)。故每组至少一个样点满足
\[
 |w_l|/\binom Nl\ge \frac{N}{4R}\left(\frac N{100eR}\right)^d .
\]
这给出第一个下界。第二个下界再乘 \(\sqrt{t}\ge\sqrt{R/(2d)}\)，对 \(d\ge h\) 有 \((N/(100eR))^{d-h}\ge\sqrt{d/h}\)（充分大时底数至少为二），即得。

## 在短区间构造上的应用

设 \(\sqrt N\le h=o(N)\)，采用[局部构造并集](gamma_jacobi_block_zh.md)内的整数原像，且 \(B=O(N)\)。由单项系数界，所有非零项到两端的最小距离均为 \(o(N)\)。在高端只有 \(k=2\) 的 \(2p\) 邻域能达到 \(N-o(N)\)，故可取 \(D=8h+1\)。若低端仍有项，则其中最高次数 \(d\ge h\)，且 \(d=o(N)\)。上界与 \(B\ge(N/(64eR))^d\) 矛盾。

故最终只能保留 \(N-8h-1\le n\le N\) 的项，等价于 \(w_l=0\) 对 \(l>8h+1\) 成立。此时若消去所有对数，则每个非零节点 \(n+1\) 的素因子都不超过 \(8h+1\)，因为更大的素数在该区间至多整除一个节点。只要还用到低次修正项，便不能直接用 \(B=o(N)\) 推出误差趋零。这里没有排除稠密原像或通过积分中的抵消进一步缩小误差。

## 分段权重下固定阶的指数代价

使用[分段权重](gamma_jacobi_bandangle_zh.md)，令
\[
 B_*=\max\left(B,2^{\lfloor cN\rfloor}
 \max_{l>\eta N}|w_l|/\binom Nl\right),\qquad 0<\eta<1.
\]
设 \(A\) 为整数，\(S\ne0\)，\(w\) 为有理数且 \(Mw\) 整，\(M\) 为正整数，\(q=o(N)\)。记 \(H(t)=-t\log t-(1-t)\log(1-t)\)。取 \(0<\delta<1/4\) 使 \(H(\delta)<c\log 2\) 且 \(\delta<1-\eta\)。则
\[
 \liminf N^{-1}\log(MB_*)\ge
 \min\{c\log 2-H(\delta),\ H(\delta),\ 1/2-\delta\}>0.
\]
事实上，若沿子列低于右端一个固定量，则 \(l\ge(1-\delta)N\) 时 \(|Mw_l|<1\)，故这些系数全为零。于是没有 \(n\le\delta N\) 的项。由单项系数界，\(|Mc_n|\le MB_*e^{o(N)}\)，故 \(\delta N<n\le(1-\delta)N\) 也不可能保留。对剩下的高端支撑，\((N/2,(1-\delta)N]\) 的素数全整除 \(MS\)，与 \(0<|MS|\le MB_*e^{o(N)}\) 矛盾。
