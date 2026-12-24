# 消去对数以后，三次幂分母的精确代价

用[奇矩展开](gamma_odd_tail_zh.md)中的 \(T=2M+1\)，令 \(J=\lfloor\pi (T+1)\rfloor\)。取
\[
 A(T)=H_{T-1}+\frac1{2T}+\sum_{j=1}^J\frac{B_{2j}}{2jT^{2j}} .
\]
则
\[
 |A(T)-\gamma-\log T|\asymp T^{-1/2}e^{-2\pi T}.
\]
上界由前文获得。下界可由[双曲余切展开](https://dlmf.nist.gov/4.36.E3)直接验证。由积分恒等式得
\[
 \gamma+\log T-H_{T-1}-1/(2T)
 =\int_0^\infty e^{-Tu}\left(\tfrac12\coth(u/2)-1/u\right)du
 =\sum_{n\ge1}\int_0^\infty e^{-Tu}\frac{2u}{u^2+(2\pi n)^2}\,du.
\]
每项作几何展开，前 \(J\) 项积分正好给出 Bernoulli 修正。各余项符号均为 \((-1)^J\)。仅取 \(n=1\)，在 \([2\pi,2\pi+1/\sqrt T]\) 上取积分，由 \(J=\pi T+O(1)\)，有
\[
 -Tu+2J\log(u/(2\pi))=-2\pi T+O(1),
\]
即得下界。

现取 \(T=3^k,\ R_k=(k+1)A(T)-kA(3T)\)，两条对数精确抵消。于是
\[
 |R_k-\gamma|\asymp kT^{-1/2}e^{-2\pi T}.
\]
令 \(J'=\lfloor\pi(3T+1)\rfloor\)。由 von Staudt–Clausen 定理，\(v_3(B_{2j})=-1\)。所以 \(A(3T)\) 第 \(j\) 个修正的赋值为 \(-2j(k+1)-1-v_3(j)\)。当 \(k\) 充分大，\(v_3(j)\le\log_3J'<2(k+1)\)，故最后一项严格唯一最小。调和数及 \(1/(6T)\) 的赋值均至少为 \(-(k+1)\)，在 \(R_k\) 中 \(A(T)\) 的贡献也远高于最后一项。因此
\[
 v_3(\operatorname{den}R_k)=2J'(k+1)+1+v_3(J')-v_3(k).
\]
仅这一素数给出的分母对数就达 \((6\pi+o(1))T\log T\)。此逼近给出严格非零的误差，乘上实际分母后趋于无穷。

## 任意固定底数

令 \(B\ge2\) 为固定整数，\(T=B^k\)。前述积分及余项估计对偶数 \(T\) 也成立。允许将截断阶改为 \(J(T)=\pi T+O_B(1)\) 的整数。可固定一个仅依赖 \(B\) 的步长 \(D\)，使取 \(J(T)=D\lfloor\pi T/D\rfloor\) 时
\[
 R_k=(k+1)A(T)-kA(BT),\qquad
 \log\operatorname{den}R_k=2\pi BT\log(BT)+O_B(T).
\]
其中 \(A\) 使用新截断阶，仍有 \(|R_k-\gamma|\asymp_B kT^{-1/2}e^{-2\pi T}\)。

对每个 \(p\mid B\)，置 \(e_p=v_p(B)\)。取固定整数 \(C>2+\max_{p\mid B}\log_p(B)/e_p\)，并令 \(D\) 被所有 \(p-1\) 及 \(p^{\lceil\log_p(C+1)\rceil}\) 整除。在 \(j=J(T)\) 时，\(v_p(B_{2j})=-1\)。若 \(1\le J(T)-j\le C\)，则 \(v_p(j)=v_p(J(T)-j)\le\log_p C\)，故最后一项的赋值严格更低。若 \(J(T)-j>C\)，用 \(v_p(2j)\le k\log_p B+O(1)\) 和 \(v_p(B_{2j})\ge-1\) 得相同结论。故对充分大的 \(k\)，
\[
 v_p(\operatorname{den}R_k)=
 2J(BT)(k+1)e_p+1+v_p(2J(BT))-v_p(k).
\]
求和给出下界。上界由 \(T\mid BT\)，以及调和分母、各 \(2j\) 和 Bernoulli 分母的公倍数可分别取为 \(\operatorname{lcm}(1,\ldots,2J(BT)+2)\) 给出。

这个推广针对特定截断阶的选择。对底数随 \(k\) 增长，或用其他权重改变末项的方案，需要另算赋值。


