# 带局部条件的一重分母界

[Zudilin 的行列式判据](https://pure.mpg.de/pubman/item/item_3118128_2/component/file_3118129/Zudilin_A%2Bdeterminantal%2Bapproach_oa_2017.pdf#page=2)给出常数 \(4e^{-3/2}\)，见[紧支撑版本](gamma_eight_rigid_zh.md)。下面增加一项关于大素数的条件。

仍记 \(a_n=r_{n+1}-r_{n+2}\)，\(D L_n r_n\in\mathbb Z\)。对充分大的素数 \(p\)，设存在首项与末项均为 \(p\) 进单位的整系数多项式 \(Q_p\)，次数 \(o(p)\)。假定对任意固定 \(C>0\)，有
\[
 0\le n\le Cp,\quad \operatorname{dist}(n,p\mathbb Z)>\epsilon_p p
 \quad\Longrightarrow\quad (Q_p(E)a)_n\in\mathbb Z_p ,
\]
其中 \(E\) 是前移，\(\epsilon_p\to0\) 可依赖于 \(C\)。例如调和数差分允许 \(Q_p=1\)。则在 \(r_n=t+\int_I x^n f(x)dx\) 的假设下，区间长度只要小于 1，就有 \(f=0\) 几乎处处。

## 大素数秩

固定小量 \(\eta>0\)。当 \(\eta m<p\le2m\)，令 \(A=(p a_{i+j})_{0\le i,j<m}\bmod p\)。令 \(m=kp+b,\ 0\le b<p\)。对矩阵各行用 \(Q_p(E)\) 做变换，最后 \(\deg Q_p\) 行保持原样，得到可逆变换。此前的行只有 \(i+j\) 在模 \(p\) 意义下靠近零时才可能有非零元。
取 \(i\bmod p<b\) 的行，有 \((k+1)b\) 个。其可用列的剩余类在 \(-[0,b-1]\) 的 \(\epsilon_p p\) 邻域内。故可用列数至多
\[
 kb+\max(0,2b-p)+O_\eta(1+\epsilon_p p).
\]
因为每个类有 \(k\) 列，额外的一列只在 \([0,b-1]\) 内出现。加上未经处理的 \(o(p)\) 行和其余各行，
\[
 \operatorname{rank} A\le m-\min(b,p-b)+o_\eta(p).
\]
模 \(p\) 消元后至少有秩亏数那么多行被 \(p\) 整除，所以 \(\Delta_m=\det(a_{i+j})\) 的分母指数不超过该秩。

## 与 Hilbert 矩阵比较

对 \(H=(1/(i+j+1))_{0\le i,j<m}\)，由 Cauchy 行列式公式
\[
 (\det H)^{-1}=\prod_{i=0}^{m-1}(2i+1)\binom{2i}i^2 .
\]
在上述大素数处 \(p^2>2m\)，故其赋值为 \(m-\min(b,p-b)\)。事实上每个完整的 \(p\) 项给出 \(p\)，剩余 \(b\) 项给出 \(\max(0,2b-p)\)。因此这些素数贡献的分母对数至多
\[
 \log(\det H)^{-1}+o_\eta(m^2)=(\log4+o_\eta(1))m^2 .
\]
小素数按行清分母，代价至多 \((\eta+o(1))m^2\)。取 \(\eta\downarrow0\) 得 \(\log\operatorname{den}\Delta_m\le(\log4+o(1))m^2\)。[紧支撑证明](gamma_eight_rigid_zh.md)的实上界遂对长度小于 1 的区间保证所有充分大行列式为零，其余论证不变。

新加的条件并未由单纯的分母整除推出，也没有证明原始对数项满足它。


