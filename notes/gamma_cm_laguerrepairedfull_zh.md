# 两个子式的完整约分公式

取[相邻子式](gamma_cm_laguerrepairedminors_zh.md)的 \(g_N=\gcd(W_N,U_N,D)\)。以下固定素数 \(\ell\le N\)，设 \(a=\lfloor\log_\ell N\rfloor,\ b=\lfloor N/\ell^a\rfloor,\ E=2v_\ell(N!)\)。若 \(\ell\mid N(N-1)\)，则 \(v_\ell(g_N)=0\)。其余情形在 \(j=N-2,N-1\) 中任选一个使 \(\ell\nmid Q_j\)。则
\[
 v_\ell(g_N)=\min\{v_\ell(W_N),\ E,\ E+v_\ell(p_j)\}.
\]
特别地，只要 \(H_b\not\equiv0\bmod\ell\)，就有
\[
 v_\ell(g_N)=\min\{v_\ell(W_N),E-a\}.
\]
这也处理了超过下标的素数幂。对 \(\ell>N/2\) 的情形，只能约掉至多一次。

## 证明

由相邻行列式直接得
\[
 Q_jU_N-P_jW_N=D p_j .
\]
两个相邻 Q 模 \(\ell\) 不会同时为零，因为在剩余类 \(N\bmod\ell\ge2\) 对应的两个小下标上可以把递推倒推至 \(Q_0=1\)。取 Q 为单位的下标即得第一式。

将[正矩公式](gamma_positive_laguerre_zh.md)中 k 换为 \(i+1\)，可化成
\[
 p_j=\frac1{(j+1)^2}+
 \sum_{i=0}^j\binom ji^2 i!(2H_{j-i}-H_i).
\]
因 \(j+1\) 是单位，乘 \(\ell^a\) 后各项均整。模 \(\ell\) 只需考虑 \(i\le j\bmod\ell\)，因为更大下标或者阶乘含 \(\ell\)，或者二项式含 \(\ell\)。这些 i 满足
\(\lfloor(j-i)/\ell^a\rfloor=b\)，从而
\[
 \ell^a p_j\equiv2H_b Q_j\pmod\ell .
\]
当前情形 \(\ell\) 为奇素数，故若 \(H_b\not\equiv0\) 即有 \(v_\ell(p_j)=-a\)，证毕。
