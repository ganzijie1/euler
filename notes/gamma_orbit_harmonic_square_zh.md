# 所有正整数点的同一组欧拉常数近似

取 \(h_0(T)=\log T-\psi(T)-1/(2T)\)，令
\[
 F(T)=2h_0(T)-h_0(T^2).
\]
对每个正整数 \(m\)，有
\[
 F(m)=\gamma-D_m,\qquad D_m=2H_m-H_{m^2}-1/m+1/(2m^2).
\]
虽然 \(F\) 延拓后对数的多值性已经消失，以下两种下界仍然成立。

## 算术端

对固定 \(d\)，取 \(A(T,Y)=\sum_{i=0}^d Q_i(T)Y^i\ne0\)，\(\deg Q_i\le n\)。有
\[
 \operatorname{ord}_{1/T} A(T,\widehat F(T))\le dn+O_d(\log(n+2)).
\]
当 \(Q_i\) 均为整数值多项式且消失阶至少为 \(h+1,\ 0\le h\le dn\) 时，
\[
 \log\delta(A)\le\frac{dn-h}{d+1}\log n+O_d(n).
\]
证明沿用[微分行列式](gamma_orbit_harmonic_connection_zh.md)。将 \(p\widehat h_0'\) 的有理近似 \(r(T)\) 换成 \(2r(T)-2Tr(T^2)\)，分母次数仍为 \(O(pb)\)，误差仍被 \(p^b\) 整除。其模 \(p\) 的约化为
\[
 \frac{2}{T^p-T}-\frac{2T}{T^{2p}-T^2}.
\]
对奇素数，第一项在 1 的留数为 \(-2\)，第二项连同负号为 \(1\)，总留数 \(-1\)。故前篇留数比较在 \(T=1\) 进行，取 \(X=T-1\) 即可。级数系数的分母损失仍为 \(O(\log_p n+1)\)，其余次数计算不变。

## 实数端

置 \(M=\max_{i,j}n^j|[T^j]Q_i|\)，设 \(n\ge1\)。存在仅依赖 \(d\) 的常数 \(C,K\)，使对充分大的 \(n\) 有
\[
 \max_{Cn\le m\le2Cn,\ m\in\mathbb Z}|A(m,F(m))|\ge M e^{-Kn}.
\]
用 \(S(T)=\sum_{j=1}^{n}B_{2j}/(2jT^{4j})\)。Binet 有限展开对 \(T\ge n\) 给出
\[
 |h_0(T^2)-S(T)|\le e^{-2n\log n+O(n)}.
\]
取 \(N=(4d+1)n\)，令
\[
 B(T,Y)=(T/N)^{4nd}A(T,2Y-S(T)).
\]
它是 \(T\) 次数至多 \(N\) 的多项式。在 \(|T|=N\) 上 \(|S(T)|=O(1)\)，因而由逆代换 \(Y\mapsto(Y+S(T))/2\) 与 Cauchy 系数估计，
\[
 \max_{i,j}N^j|[T^jY^i]B|\ge M/O_d(N+1).
\]
应用[复延拓下界](gamma_orbit_harmonic_monodromy_zh.md)于 \(B(T,h_0(T))\)，得到固定倍数窗口内一点模至少 \(Me^{-O_d(n)}\)。去掉前因子只损失 \(e^{O_d(n)}\)。以 \(h_0(T^2)\) 替换 \(S(T)\) 的误差至多 \(Me^{-2n\log n+O_d(n)}\)，故结论成立。

## 对整数线性形式的限制

若实际 \(T\) 次数为 \(n\)，且满足上述整数值及消失阶条件，则 \(M\ge n^n/\delta(A)\)，故窗口内某点有
\[
 \log|A(m,\gamma-D_m)|\ge\frac{n+h}{d+1}\log n-O_d(n).
\]
另一方面 \(\log\operatorname{den}(D_m)=(1+o(1))m^2\)，因为固定 \(J\) 后 \(m^2/J<p<m^2\) 中的素数只在 \(H_{m^2}\) 中贡献，模 \(p\) 对应 \(H_{\lfloor m^2/p\rfloor}\ne0\)，再令 \(J\to\infty\)。上下界使用素数定理。该窗口下界没有排除指定单点的额外约分。
