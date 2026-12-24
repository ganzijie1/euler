# 预先指定整数多项式的积分

令 \(n=N+1,\ D=\operatorname{lcm}(1,\ldots,n)\)，\(H=-\tfrac13\log\tfrac13-\tfrac23\log\tfrac23\)。任意分母整除 \(D\) 的有理数 \(a\)，只要
\[
 a\ge n^{5}e^{-Hn}
\]
且 \(n\) 充分大，就存在次数至多 \(N\) 的非负整系数多项式，其积分恰为 \(a\)。这里非负指在 \([0,1]\) 上非负。

考虑 \(x^i(1-x)^{N-i}\) 的积分 \(1/d_i\)，其中 \(d_i=n\binom{n-1}i\)。取连续下标集 \(n/3-1\le i\le2n/3\)。在这个范围内已经有 \(\operatorname{lcm}_i d_i=D\)。事实上
\[
 v_p(d_i)=\sum_{p^j\le n}\mathbf1_{i\bmod p^j\ \ge\ n\bmod p^j}.
\]
令 \(q\) 为不超过 \(n\) 的最大 \(p\) 次幂。若 \(q\le 2n/3\)，在 \([n/3,2n/3]\) 内取 \(q\) 的倍数 \(i+1\)（若 \(q>n/3\)，取 \(q\) 即可）。若 \(q>2n/3\)，同样在该区间取 \(q/p\) 的倍数 \(i+1\)。此时 \(n-q<n/3\)，所以 \(i\ge n-q\)，最后一项也贡献 1。

按连续下标递增次序取最小公倍数 \(D_j\)，则从第二项起 \(D_j/D_{j-1}\le n\)，因为相邻 \(d_i\) 的比为 \((N-i)/(i+1)\)。从最后一项倒推，每步从当前数中减去 \(b_i/d_i\)，取 \(0\le b_i<D_j/D_{j-1}\) 使余数落入 \(D_{j-1}^{-1}\mathbb Z\)，这是有限循环群上的生成元性质。所有减量之和至多 \(n^2/\min d_i\le n^5 e^{-Hn}\)，由 Stirling 公式得到。剩余非负且为第一项的整倍数，命题得证。

结合[最优误差](gamma_cm_factinteger_zh.md)，给定 \(\epsilon>0\)，充分大的 \(N\) 下，任意 \(a\in D^{-1}\mathbb Z\) 满足
\[
 a\ge\gamma+(2+\epsilon)/N^2
 \quad\text{或}\quad
 a\le\gamma-(6+\epsilon)/N^2
\]
时均有相应的整系数单侧证书。通过给最优逼近增加或减去上述非负多项式实现。等号 \(a=\gamma\) 两侧均无法实现。
