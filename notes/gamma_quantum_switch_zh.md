# 两个起点之间的分数稳定性

在[变阶序列](gamma_quantum_stair_zh.md)中取起点 \(N\le N'\)，各自终点为 \(K,K'\)。假设两段都没有满足 \(1000j^5\) 上界的整数解。固定 \(\epsilon>0\)，若
\[
 \min(\sqrt{2K},\sqrt{2K'})\ \ge\
 N\log N+N'\log N'+(\log 4+\epsilon)(N+N'),
\]
则在 N 充分大且 \(N'/N\) 有界时，[有限见证](gamma_quantum_witness_zh.md)给出的两个有理数相同。

## 分母的交叉消去

由[双向界](gamma_quantum_exclusion_zh.md)，无解时 \(R>(1000-452)/10>50\)。为使用有限见证引理，只需将其中 100 换成 50。因为转移矩阵分子最高项界为 \((8+o(1))j^5\)，对 \(t\le1/2\) 时取整的误差仍小于 1。于是得到两组三元组。第一组满足
\[
 M_N a,\ M_N(c-C_Na)\in\mathbb Z,\quad
 |a|\le e^{O(\sqrt N)},\qquad
 |c-a\gamma|\le e^{-\sqrt{2K}+O(\log K)} .
\]
第二个整数条件由[单阶格](gamma_quantum_stableplane_zh.md)直接给出。第二组同理，参数加撇。

分母相消得到
\[
 M_N M_{N'}\big(ac'-a'c-aa'(C_{N'}-C_N)\big)\in\mathbb Z .
\]
因此 \(D M_N M_{N'}(ac'-a'c)\) 为整数，其中 \(D=\operatorname{den}(C_{N'}-C_N)\)。若 \(N'=N+1\)，D 为 \(O(N^2)\)。一般情形有
\[
 \log D\le N'+o(N'),\qquad
 \log M_N=N\log N+(\log 4-1)N+o(N).
\]
后一式由 \(M_N/A_N\) 只有多项式大小以及 \(A_N=N!\binom{N+h}N,\ h/N\to1\) 得出。

因此更精确的充分条件是
\[
 \min(\sqrt{2K},\sqrt{2K'})\ge
 \log(M_N M_{N'}D)+\epsilon(N+N').
\]
在该条件下，展开 \(ac'-a'c=a(c'-\gamma a')-a'(c-\gamma a)\)，上面整数绝对值严格小于 1，故为零。若某组 \(a=0\)，则 \(M_N c\) 是趋于零的整数，只能为零，剩下 \(b B_j\) 使 b 为整数，违反相对误差界。故比值均存在且相等。
