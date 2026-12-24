# 阶乘比平均中欧拉常数系数与逐项分母的关系

设 \(m\asymp n,\ b\asymp n\) 为正整数，考虑[平均公式](gamma_ein_dworkbeta_zh.md)中的矩替换
\[
 M_n(s)=a_n^s\prod_{i=1}^r
 \left(\frac{\Gamma(u_i+d_i s)}{\Gamma(u_i)}\right)^{e_i},
 \qquad S=\sum_i e_i d_i.
\]
其中 \(r,d_i,e_i\) 固定且为整数，\(u_i\) 为正整数，\(u_i\asymp n,\ u_i+d_i m\ge1\)，\(a_n\) 为任意正有理数。假设 \(M_n'(0)=\log n+O(1)\)，以使平均的几何尺度与 b 相当。以下纯算术结论无须假设存在正测度。

一方面
\[
 \gamma+M_n'(0)=(1-S)\gamma+\log a_n+
 \sum_i e_i H_{u_i-1}d_i.
\]
另一方面设 \(D_n\) 为下列各项最简分母的最小公倍数
\[
 T_k=\frac{(-1)^k}{k}\binom mk\frac{M_n(k)}{(b)_k},\qquad 1\le k\le m .
\]
若 \(S\ne1\)，则
\[
 \log D_n\ \ge\ |1-S|m\log n-O(n\log\log n).
\]
当 \(S=1\) 且 \(a_n\) 高度有界时则 \(\log D_n=O(n)\)，但上述目标中的欧拉常数系数为零。

## 证明

由调和数估计 \(\log a_n=(1-S)\log n+O(1)\)。写 \(a_n=A/B\) 既约，\(T_m=(-1)^m a_n^m F/m\)。对 \(p\le Cn\)，Legendre 公式给出
\[
 v_p(F)=(S-1)m/(p-1)+O(1+\log n/\log p).
\]
更大素数的赋值为零，常数 C 足够大。由素数计数上界，所有余项乘 \(\log p\) 后总计 \(O(n)\)。相同公式对 \(k\le m\) 一致成立，只须以 k 替换主项的 m，故 \(S=1\) 且 B 有界时得到上界。

设 \(S\ne1\)。若 \(\log B>K\log n\)，分母 \(B^m\) 最多可被 F 的分子约去 \(\exp(O(n\log n))\)，取足够大的固定 K 即可。余下情形 \(AB\le n^{O(1)}\)。对 \(P=AB\) 有
\[
 \sum_{p\mid P}\frac{\log p}{p-1}=O(\log\log n),
\]
因为 \(p\le\log n\) 部分由 Chebyshev 估计和分部求和控制，其余部分至多 \(O(\log P/\log n)\)。所以这些素数上 F 的赋值绝对值乘对数的总和为 \(O(n\log\log n)\)。

若 \(S>1\)，只考察 \(p\mid B\)，得到 \(\log D_n\ge m\log B-O(n\log\log n)\)，而 \(B\ge1/a_n\)。若 \(S<1\)，只考察 \(p\nmid AB\)，由 \(\log |F|=(S-1)m\log n+O(n)\) 得结论。后一等式直接来自 Stirling 估计，对端点参数等于 1 仍成立。

## 限制

该下界仅用最后一项，不能直接推到和的最简分母。若 \(M_n\) 为随机变量 X 的 Mellin 矩，还需另证平均余项的大小，尤其当 X 超出 \(0<X<2b\) 时。即便 \(S=1\)，也不能由系数消失断定平均公式的其他部分没有隐藏的欧拉常数。

## 多个取值的共同分母

设 \(P_n(X)=\sum_{k=1}^m T_k X^k\)，取整数 \(m\le q\le 2m\)。记 L 为 \(P_n(j/q),\ 0\le j\le m\) 的最简分母的最小公倍数。若 \(S>1\)，或 \(S<1\) 且 \(\gcd(q,A)=1\)，则
\[
 \log L\ge |1-S|m\log n-O(n\log\log n).
\]
由 m 阶差分，\(L m! T_m/q^m\in\mathbb Z\)。当 B 超过上文选取的 \(n^K\) 时，增大 K 一次即可吸收 \(m!\)。否则若 \(S>1\)，只考察 \(p\mid B\)，这些素数对 \(m!\) 的总贡献为 \(O(n\log\log n)\)。若 \(S<1\)，考察所有 \(p\nmid A\)，分母 \(q^m\) 的贡献足以抵消 \(m!\) 的损失，F 在 \(p\mid A\) 的损失仍为 \(O(n\log\log n)\)。这证明了所述界。若 \(A\) 至多多项式大，区间内总能取到与 A 互素的素数 q。

复数取值有更直接的版本。设 \(\xi\) 为 \(m+1\) 次本原单位根，若 \(L P_n(\xi^j)\) 全为代数整数，由离散 Fourier 反演，\((m+1)L T_m\) 为有理整数，原下界仍成立。
