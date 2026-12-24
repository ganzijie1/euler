# 有理极限也满足调和数余项的三组下界

固定任意有理数 \(r\)，记 \(L_j=\operatorname{lcm}(1,\ldots,j)\)，\(m(n)=\lfloor n/\log n\rfloor\)（只考虑充分大的 \(n\)）。构造有理数
\[
 C_n=\frac{\operatorname{round}((r-\gamma)L_{m(n)})}{L_{m(n)}},\qquad
 K_n=H_n+C_n .
\]
由素数定理
\[
 K_n-\log n-r=R_n+O(e^{-(1+o(1))n/\log n}).
\]
因此 \(K_n-\log n\to r\)，且余项具有与原式相同的所有固定阶渐近系数。

## 保留的算术条件

\(L_nK_n\) 仍为整数。对每个 \(m(n)<p\le n\) 的素数，\(pK_n\equiv pH_n\pmod p\)。事实上 \(p^2>n\)，且 \(C_n\) 在 \(p\) 处整。于是下列三个既约分母的对数依次渐近于 \(n,2n,n^2\)：
\[
 K_n,\qquad (k+1)K_n-kK_{2n}\ (n=2^k),\qquad 2K_n-K_{n^2}.
\]
这是因为每个分母证明只用到大于最大下标除以固定 \(J\) 的素数，修正项均在这些素数处整。

## 保留的逼近条件

[原余项](gamma_harmonic_pade_gap_zh.md)、[二进组合](gamma_harmonic_dyadic_gap_zh.md)、[稀疏例外集](gamma_harmonic_sparse_gap_zh.md)、[平方截断](gamma_harmonic_square_gap_zh.md)中的结论在 \(H,\gamma\) 同时换成 \(K,r\) 时仍成立，必要时将下界常数减半。事实上每次代换引入的误差乘 \(q\) 后至多为 \(O(q\log n\, e^{-n/(2\log n)})\)，这在任意固定 \(\delta<1,\ q\le\exp(n^\delta)\) 内都是 \(o(1/(nq^{1+\epsilon}))\)。

## 失去的精确关系

\(K_{n+1}-K_n-1/(n+1)=C_{n+1}-C_n\)。右边在 \(m(n)\) 未跨过素数幂时为零，所以例外下标的自然密度为零。若从某项起右边恒为零，则 \(r-\gamma\) 是最终固定的有理数。反过来，若 \(\gamma\) 有理，\(L_{m(n)}\) 最终清掉 \(r-\gamma\) 的分母，故右边最终恒为零。

此构造只说明所列下界、分母渐近和大素数同余允许有理极限。要利用精确递推，还需要控制那些可能出现修正的下标。

## 保留指定大素数同余时的精度界线

固定 \(0<c<1\)。要求 \(L_nK_n\) 为整数，且 \(cn<p\le n\) 的素数上 \(p(K_n-H_n)\equiv0\bmod p\)。则修正量 \(C_n=K_n-H_n\) 的分母整除
\[
 M_n=\prod_{p\le cn}p^{\lfloor\log_p n\rfloor}.
\]
这里 \(n\) 充分大时被排除的素数平方都大于 \(n\)。有 \(M_n\mid M_{n+1}\)，且 \(\log M_n=cn+o(n)\)，因为二次及以上素数幂的总贡献为 \(O(\sqrt n\log n)\)。

对任意实数 \(x\)，取 \(C_n=\operatorname{round}(xM_n)/M_n\)，则误差至多 \(1/(2M_n)\)。反过来，若某组允许的 \(C_n\) 满足
\[
 |C_n-x|\le e^{-(c+\eta)n}\quad(\eta>0),
\]
则 \(M_{n+1}(C_{n+1}-C_n)\) 是趋于零的整数。故 \(C_n\) 最终恒为 \(x\)，尤其 \(x\) 有理。对于有理数 \(x\) 反向成立，因为分母最终整除 \(M_n\)。

相同论证对 \(c=1\) 也成立。此时 \(M_n=L_n\)，无需大素数同余。因此在没有附加条件时，任意给定的极限偏移都可由分母整除 \(L_n\) 的有理修正实现到 \(e^{-n+o(n)}\) 精度。若要把精度推进到 \(e^{-(1+\eta)n}\)，取 \(x=r-\gamma\) 时就已经要求 \(\gamma\) 有理。

## 临界误差下的无理偏移

固定任意 \(A>0\)，即使要求
\[
 |C_n-x|\le e^{-cn-A\sqrt n}
\]
对所有充分大的 \(n\) 成立，仍有不可数多个无理偏移 \(x\) 能实现。

记 \(\psi(t)=\sum_{p^a\le t}\log p\)。由 [Platt 与 Trudgian 引述的 Littlewood 振荡定理，式 (2)](https://research-information.bris.ac.uk/files/70486800/Skewestheta8.pdf#page=1)，
\(\psi(t)-t=\Omega_+(\sqrt t\log\log\log t)\)。
因 \(\log M_n\ge\psi(cn)\)，取 \(n=\lceil t/c\rceil\) 可见存在无穷多 \(n_j\) 使
\[
 M_{n_j}\ge 4\exp(cn_j+A\sqrt {n_j}).
\]
再抽稀使 \(M_{n_{j+1}}\ge 4M_{n_j}\)。对任意二进序列 \(\epsilon_j\)，设
\[
 x=\sum_j\epsilon_j/M_{n_j},\qquad
 C_n=\sum_{n_j\le n}\epsilon_j/M_{n_j}.
\]
分母条件由整除链得到。对 \(n_j\le n<n_{j+1}\)，余尾至多 \(4/(3M_{n_{j+1}})\)，满足所列上界。首个不同位的贡献超过所有后续项之和，故表示单射。若有无穷多个非零位，\(x\) 不可能为有理数，否则其分母最终整除 \(M_{n_j}\)，从而严格介于 0 与 1 之间的 \(M_{n_j}(x-C_{n_j})\) 为整数，矛盾。

这只给出某些无理偏移，不能指定为 \(r-\gamma\)。
