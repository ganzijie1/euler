# 任意整数缩放的素因子与分母估计

沿用[二进极点分解](gamma_moment_poles_zh.md)。固定整数 \(H\ge2\) 和素数 \(p\mid H\)，记 \(e=v_p(H)\)。在 \(N\le n\le2N\) 中，除 \(O_{p,H}(\log N(\log\log N)^2)\) 个例外外，
\[
 v_p(\operatorname{den}Y_{n,H})
 =\begin{cases}
 (2e-1)n+O_{p,H}(\log N\log\log N),&p=2,\\
 (2e+1/(p-1))n+O_{p,H}(\log N\log\log N),&p>2.
 \end{cases}
\]
二进情形见前文。[精确计算](verify_gamma_moment_poles.py)对 \(H=2,4,6,10\) 的前 100 项分别核对了归一化恒等式。以下补充奇素数的推导。

## 极点系数

设 \(p>2\)。幂级数 \(U(X)\) 的第 \(l\) 项系数赋值至少为 \(2el-v_p((3l)!)\ge l/2\)，故 \(U(0)\) 为单位。对 \(j\ge1\)，有
\(v_p(m_j/(j-1)!-1)\ge\lfloor j/p\rfloor\)。
因此 \(U_k\equiv U(k)\bmod p^{\lfloor k/p\rfloor}\)。同样截断时，使用 \(L=\lceil\log_p(2N)\rceil,\ J=\lceil\log_p L\rceil,\ M=1000LJ,\ h=\lceil\log_p M\rceil\)。由于 \(v_p(c_l)=2el-v_p(l!)\ge l\)，仍可用同一 \(F\) 模 \(p^{M-L}\) 代替 \(S_n\)。

简单极点的系数赋值现在是
\[
 W_l=2el-v_p(l!)+v_p(d_l)
 =(2e+1/(p-1))l+O_p(\log(l+2)).
\]
更具体地，由 \(d_l=((2l)!/(2^l l!))^2\)，误差为
\((3s_p(l)-2s_p(2l))/(p-1)\)，其中 \(s_p\) 为 \(p\) 进数位和，对 \(l<M\) 绝对值不超过 \(3(h+1)\)。

## 奇素数下的重合斜率

[奇素数核验](verify_gamma_moment_poles.py)另取 \(H=3,5,7,9,15\) 各 100 项。注意当 \(k<p\) 时 \(U_k\) 未必为单位，例如 \(p=H=7,\ k=3\) 时赋值为 1。单位断言适用于 \(U(0)\) 和 \(k\ge p\) 的 \(U_k\)，截断前的有限和恒等式不要求每个 \(U_k\) 都为单位。

若 \(v_p(n_i-l)=b<h\) 对所有节点成立且 \(l\ge p^b\)，写 \(l=l_0+up^b,\ 0\le l_0<p^b\)。有
\[
 W_l-W_{l_0}\ge(2e+1/(p-1))up^b-s_p(u)/(p-1)>0.
\]
因为 \(s_p(l)=s_p(l_0)+s_p(u)\)，且
\(s_p(2l)\le s_p(2l_0)+2s_p(u)\)。又 \(v_p(n_i-l_0)\ge b\)。故每个普通斜率至多一个下标能达到最小值，余下的下包络论证和差商估计与二进情形一致。若 \(l=n_0\bmod p\)，则 \(W_l\) 有仅依赖于 \(p,H\) 的上界，足够高阶的差商中该项赋值严格为负。最后由
\[
 v_p(d_n H^{2n}/n!)=W_n
\]
和对 \(S_n\) 的估计得到结论。

同一数位和论证在二进时可直接用 \(W_l=(2e-1)l+s_2(l)\)，同样推出严格不等式。
