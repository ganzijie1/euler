# 去伸缩后的既约分母

固定奇素数 p，取[两层组合](gamma_quantum_noscale_zh.md)的 \(Q,A,B\)。对每个固定 \(\epsilon>0\)，除 \(n\le X\) 中 \(O_{p,\epsilon}(X^{1-1/(2p+1)})\) 个例外外，有
\[
 \log\operatorname{den} B(n)\ge(p-1-\epsilon)n .
\]

## 模素数的零点数

设 \(\ell>p\) 是充分大的素数。断言
\[
 \#\{0\le n<\ell: Q(n)=0\bmod\ell\}
 \ll_p\ell^{1-1/(2p+1)}.
\]
对 \(0\le n<\ell\)，定义线性泛函
\[
 F_n(P)=\sum_{m+pl=n}\frac{P(m)}{m!^2 l!^2}
\]
其中两个下标非负。写 \((m)_{\underline p}=m(m-1)\cdots(m-p+1)\)。换下标得到对任意多项式 P 有
\[
 F_n\left(p^2(m)_{\underline p}^2P(m-p)-(n-m)^2P(m)\right)=0 .
\]
令 \(d=2p\)。依次用 \(P=m^j\) 可把任意输入约化为次数小于 d 的多项式，分母只需 p 的幂。记约化为 \(\mathcal R\)，把 n 视作不定元。模 \(\ell\) 的前 d 个矩不可能全为零，因为 \(F_n((m)_{\underline n}^2)=1\)。

对 \(pk\le n\) 有
\[
 p^{2k} F_{n-pk}(1)=F_n(G_k),\qquad
 G_k=\prod_{i=0}^{k-1}(n-m-ip)^2 .
\]
给定 \(0=k_0<k_1<\cdots<k_{d-1}\)，取 \(\mathcal R G_{k_i}\) 的幂系数行列式。它是 n 的多项式，次数为
\(2\sum k_i-d(d-1)/2\)，首项系数为
\(\det[(-1)^j\binom{2k_i}j]_{0\le i,j<d}\)。
确实以 n 和 m 均为一次的总次数看，约化 \(m^d\) 或更高幂的每一步都严格降次。故第 j 列 n 次数至多 \(2k_i-j\)，最高次仅来自 \((n-m)^{2k_i}\)。这个二项式行列式是 Vandermonde 行列式乘非零常数，若 \(2k_{d-1}<\ell\)，则模 \(\ell\) 也非零。

按模 p 的剩余类分别排列所有零点。取各类中相邻 d 个零点，用最大的作 n，其他写作 \(n-pk_i\)。因矩向量非零，行列式在 n 必为零。取 \(L=\lfloor\ell^{1/(d+1)}\rfloor\)。有间距大于 pL 的组至多 \(O_p(\ell/L)\)，其余组的 k 模式至多 \(O_p(L^{d-1})\)，每种至多 \(O_p(L)\) 个根。加上端点即得断言。

## 从零点计数到分母

取 \(n<\ell<pn,\ a=\lfloor pn/\ell\rfloor,\ r=pn-a\ell\)。在 \(Q(pn)\) 中 l 至多为 n，故 \(l!\) 不含 \(\ell\)。凡 \(pl>r\) 的项，其下降阶乘含 \(\ell\)，平方后可消去调和数中的一阶极点，余项逐项模 \(\ell\) 化简得到
\[
 Q(pn)\equiv Q(r),\qquad
 \ell\sum_l f_l(pn)^2(H_{pn-pl}-H_l/p)
 \equiv H_a Q(r)\pmod\ell.
\]
当 \(Q(n),Q(r)\) 均为单位时，\(A(n)\) 在 \(\ell\) 处为整，而
\(\ell B(n)\equiv p^2 H_a/(p-1)^2\not\equiv0\bmod\ell\)，因 \(1\le a<p\)。对固定 \(\ell\)，\(n\mapsto pn\bmod\ell\) 在 \(n<\ell\) 上单射，所以失去的 n 由两倍的零点数控制。

在 \(X/2<n\le X\) 上，对所有 \(\ell\le pX\) 求失去的对数权重，总和至多 \(O_p(X^{2-1/(2p+1)})\)。每个 n 原有 \((p-1+o(1))n\) 的素数对数和，由素数定理得到。除以 \(\epsilon X/4\)，再按二倍区间求和即得结论。
## 加上实数误差

在每个模 p 的剩余类内，[振荡相位](gamma_quantum_saddle_zh.md)去掉整数倍的 \(2\pi\) 后可写成 \(c_1 n^{1/p}+c_2\)，其中 \(c_1>0\)。在 \([X/2,X]\) 上，相位导数与 \(X^{1/p-1}\) 同阶。故 \(|\sin\phi|\le X^{-1/(4p)}\) 的整数至多
\(O_p(X^{1-1/(4p)}+X^{1/p})\) 个，按每个正弦零点附近的区间长度加一求和即可。其余点主项超过余项，误差至少为 \(\exp(-O_p(X^{1/p}))\)。

合并得到，除了 \(O_{p,\epsilon}(X^{1-1/(4p)})\) 个例外外，
\[
 \operatorname{den}B(n)\,|B(n)-\gamma|\ge e^{(p-1-\epsilon)n}.
\]
这里可先将分母结论中的 \(\epsilon\) 减半。特别稀疏的 \(n=p^k\) 仍可能全部落入例外集。
## 把下界常数提高到 p

取任意固定整数 \(K>1\)，纳入 \(n/K<\ell\le n\) 的素数。在 \(m=n,pn\) 两种情况下均有
\[
 Q(m)\equiv Q(m\bmod\ell),\qquad
 \ell A(m)\equiv\frac p{p-1} H_{\lfloor m/\ell\rfloor}\pmod\ell
\]
其中第二式要求 Q 为单位。事实上当 \(l\ge\ell\)，\(f_l(m)\) 中连续 pl 项至少含 \(\lfloor pl/\ell\rfloor\) 个 \(\ell\) 的倍数，减去 \(l!\) 中的 \(\lfloor l/\ell\rfloor\) 仍有正的余量，因为 \(pn<\ell^2\) 对充分大的 n 成立。其余同前。

于是两处均为单位时，
\[
 \ell B(n)\equiv\frac p{(p-1)^2}
 (pH_{\lfloor pn/\ell\rfloor}-H_{\lfloor n/\ell\rfloor})\pmod\ell.
\]
括号内在一个固定的有限正有理数集中。对每个 \(\ell\)，两种剩余类映射的重数均至多 \(K+1\)，同样的例外集估计成立。选 \(1/K<\epsilon/3\)，在上述分母与乘积下界里都可把 \(p-1-\epsilon\) 换成 \(p-\epsilon\)。



