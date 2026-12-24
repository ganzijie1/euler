# 同一组迹相容系数在整段端点上的最优速度

取 \(0<A<B\)，\(D=2^n\)，把[相容构造](gamma_residue_coherent_zh.md)的正实端点改为 \(x=e^{-t/D}\)，\(A\le t\le B\)。同一组多项式满足
\[
 C_0=1,\quad C_n(X)=C_{n-1}(X^2)+\sum_{j<D,\ j\ {\rm odd}} b_{n,j} X^j,\quad
 b_{n,j}\in17\mathbb Z .
\]
设 \(J_n(t)=\log(1-e^{-t/D})+D^{-1}C_n(e^{-t/D})\)。固定目标 \(c\in\mathbb R\)，记误差 \(E_n=\sup_{[A,B]}|J_n-c|\)，
\[
 \rho=\frac{\sqrt B+\sqrt A}{\sqrt B-\sqrt A}>1 .
\]
以下研究推导给出两种结果。

* 若 \(\max_j|b_{n,j}|=O(n)\)，则没有任何子列使 \(E_n\to0\)。
* 若改为 \(O(n^a)\)，固定 \(a>1\)，则
\[
 \limsup_{n\to\infty}\frac{\log(1/E_n)\log\log n}{\log n}\le a\log\rho .
\]
对每个 \(c\)，可以构造使该式左边为极限且取等的序列。取值范围内包含 0 及 \(\gamma\)，系数按目标选择。

## 线性大小的限制

有 \(\log(1-e^{-t/D})=\log t-n\log2+O_{A,B}(D^{-1})\)。若沿子列 \(E_n\to0\)，则 \(C_n(e^{-t/D})/(nD)\) 一致趋于 \(\log2\)。左边是离散测度
\[
 \mu_n=(nD)^{-1}\sum_{j<D} [X^j]C_n\,\delta_{j/D}
\]
的 Laplace 变换。系数界保证总变差有界，并且任一弱极限的总变差由 Lebesgue 测度的常数倍控制。取弱收敛子列，极限的 Laplace 变换在区间上为常数，因而在整个复平面为常数。由各阶矩及多项式稠密性，极限只能是 \((\log2)\delta_0\)，矛盾。

## 一般速度上界

在 \(t=(A+B)/2+(B-A)\cos\theta/2\) 中，最后一项指 \((B-A)(\cos\theta)/2\)。\(\log t\) 的第 \(k\ge1\) 个余弦系数绝对值是 \(2\rho^{-k}/k\)，由对 \(1+\rho^{-1}e^{i\theta}\) 取对数得到。\(D^{-1}C_n(e^{-t/D})\) 的第 \(k\) 个系数绝对值至多
\[
 O_{A,B}(n^a B^k/k!),
\]
因为所有频率 \(j/D\) 不超过 1，指数函数截取到 \(k-1\) 次所得多项式在此位置的系数为零。令 \(k\sim(a+\epsilon)\log n/\log\log n\)，后者与 \(D^{-1}\) 都是 \(o(\rho^{-k}/k)\)。于是 \(E_n\gg \rho^{-k}/k\)，令 \(\epsilon\downarrow0\) 即得。

## 达到该速度

令 \(T_n(t)=n\log2+c-\log t\)。旧层的贡献是上一层代数项的一半，所以只须用奇次项逼近
\[
 T_n-T_{n-1}/2=\tfrac12(n+1)\log2+\tfrac12(c-\log t).
\]
取 \(k=\lfloor a\log n/\log\log n\rfloor\)。用 \(k\) 次 Chebyshev 截断 \(Q_k\) 逼近 \((c-\log t)/2\)，误差 \(O(\rho^{-k})\)，幂基系数绝对值和至多 \(C^{k+1}\)，后者由 Chebyshev 三项递推和固定仿射换元得到。

在 \([0,1]\) 上找次数不超过 \(2k\) 的实多项式 \(V\)，使它的第 \(j\) 次矩为
\[
 m_j=(-1)^j j![t^j]\left(Q_k(t)+\tfrac12(n+1)\log2\right),
 \quad 0\le j\le 2k.
\]
写 \(\mathcal L(s^j)=m_j\)，\(P_i\) 为移位 Legendre 多项式，归一到 \(P_i(1)=1\)，则
\[
 V(s)=\sum_{i=0}^{2k}(2i+1)\mathcal L(P_i)P_i(s)
\]
满足要求。由于 \(\|P_i\|_\infty=1\)，且各 \(P_i\) 的幂基系数和按绝对值为 \(O(C_1^i)\)，得
\[
 \|V\|_\infty\ll nk^2+k!\exp(O(k))=O(n^a).
\]
此处常数项的 \(n\) 只乘 \(P_i(0)=\pm1\)。最后一等量级估计用 \(\log k=\log\log n-\log\log\log n+O_a(1)\) 得到。故
\(\int_0^1V(s)e^{-st}ds\)
与所求多项式的差至多 \(O(n^a B^{2k+1}/(2k+1)!)=o(\rho^{-k})\)。

在奇数 \(j\) 处取 \(b_{n,j}\) 近似 \(2V(j/D)\)。取整时将前缀和舍入到 17 的最近倍数，再作差。这样单项误差有界，分部求和后对加权和除以 \(D\) 的影响为 \(O(1/D)\)。中点求积误差由 Markov 导数不等式至多为 \(O_{A,B}(k^2 n^a/D)\)。故每层新误差 \(O(\rho^{-k})\)。前层总误差以因子 \(1/2\) 递减，从 \(n/2\) 往前的影响指数小，后半段的 \(k\) 只相差有界量，得到所述极限。
