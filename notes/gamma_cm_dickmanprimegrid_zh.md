# 对数多项式的有限次数插值

设 k 为奇素数，\(J\in\mathbb Z[t]\) 首一，次数 k，\(k\mid [t^{k-1}]J\)。设 \(n\ge4k,\ n\not\equiv1\bmod k\)。则
\[
 \{(C(P),C(JP)):P\in\mathbb Z[t],\ \deg P\le n\}
 =D_n^{-1}\mathbb Z\times D_{n+k}^{-1}\mathbb Z .
\]

将两行分别乘 \(D_n,D_{n+k}\)。对 \(p\le n+k-1,\ p\ne k\)，取
\[
 i=1+p\lfloor(n-1)/p\rfloor,\quad j=1+p\lfloor(n+k-1)/p\rfloor-k.
\]
两指标在 \([0,n]\) 内，第二个由 \(j+k-1\ge(n+k-1)/2\) 保证。两者模 p 不同。第一行在 i 处首次为单位，第二行在 j 处首次为单位，因为 J 首一。这里第一行若 \(i=1\)，则 \(c_0=0\)。因此满秩。

对 \(p\ge n+k\)，若秩不足则 \(L=a+bJ\) 模 p 非零，\(\sum L_i c_{m+i}=0\) 对 \(0\le m\le n\) 成立。用[微分方程与留数](gamma_cm_dickmanfactor_zh.md)的证明，取 \(s=\deg L,\ M=n+s\ge4s\) 即得矛盾。

对 \(p=k\)，写 \(i=1+pq\)，此时 \(i+1\le n\)。令 \(T_q=(pq)!p^q\)，则
\[
 T_q c_{pq+1}\equiv1,\qquad T_q c_{pq+2}\equiv 2^{q+1}\pmod p .
\]
确实，反演公式中 \(m_{pq+d}(-pq-d-1)\) 乘 \(p^q\) 后，\(d=0,1\) 时仅含 q 个 p 元块和 d 个单点的划分贡献。对奇 p，大于 p 的块不可能在此总大小达到同一分母阶。划分数 \((pq+d)!/((p!)^q q!d!)\) 模 p 为 1，可按连续 p 个因子分组消去 p 倍数。代入[反演公式](gamma_cm_dickmaninverse_zh.md)即得。

将两行改用 p 进赋值相同的 \(T_q,T_{q+1}\) 缩放，在列 \(i,i+1\) 上得到
\[
 \begin{pmatrix}1&2^{q+1}\\1&2^{q+2}\end{pmatrix}\pmod p .
\]
第二行只需考虑 J 最高两项，而次高项系数是 p 的倍数。行列式非零。各素数满秩证明了等式。

## 应用于对数

令 \(H_{k-2}=\sum_{j=1}^{k-2}(-1)^{j-1}(t-1)^j/j\)，取
\[
 M=10^k(k-2)!,\quad J=M H_{k-2}+t^k,\quad H=J/M .
\]
则 H 在 \([0,\beta]\) 严格递增，在 \(\beta=e^\gamma\) 满足
\[
 H(\beta)-\gamma=\int_0^{\beta-1}\frac{x^{k-2}}{1+x}\,dx+\beta^k/M>0 .
\]
因此对任意整数 A,B，总有次数 \(\le4k\) 的整数多项式 P 同时满足 \(C(P)=B,\ C(HP)=A\)。如果另外能做到 \(P\ge0\) 且 \(B>0\)，则
\[
 A-B\gamma=B(H(\beta)-\gamma)+
 \int [H(\beta)-H(\beta v)]P(\beta v)\,d\nu(v)>0.
\]
插值本身没有保证非负性。若令 k 随 B 增长，还需要控制积分以使整个右侧趋零。
[整数矩阵检查](verify_gamma_cm_dickmanprimegrid.py) 对 k 从 3 到 31 的奇素数和 \(4k\le n\le4k+5\) 满足同余条件的 49 组情形核验了满格。

## 非负条件的代价

固定 \(n=4k\)。对所有实系数非负多项式 \(P\ge0\)（非负指在 \([0,\beta]\) 上），且 \(\deg P\le n,\ C(P)>0\)，有
\[
 \inf_P\left(\frac{C(HP)}{C(P)}-\gamma\right)
 \asymp \frac1{k^2\log^2 k}.
\]
令 \(P(\beta)=1\)。由 \(H'\ge 1/\beta\)，积分项至少为 \(\int (1-v)P(\beta v)d\nu(v)\)。在 \([1/2,1-n^{-2}]\) 上，由[端点密度](gamma_cm_dickmanbounds_zh.md)有 \((1-v)F'(v)\gg1/\log^2 n\)。Chebyshev 区间外界说明此段 P 的最大值至少为正常数，Markov 导数界给出长度至少常数倍 \(n^{-2}\) 的区间使其达到最大值的一半。再用 \(0<C(P)\le1\) 得下界。

上界取 \(v=(1+\cos\theta)/2\) 时的
\(P(\beta v)=(\sin(k\theta/2)/(k\sin(\theta/2)))^8\)，次数 \(4(k-1)\)。它在端点为 1，别处趋零，故 \(C(P)\to1\)。在 \(1-v<1/k\) 上 \(H'\) 一致有界，积分至多常数乘
\[
 \frac1{\log^2 k}\int_0^{1/k}\min(1,(k^2 x)^{-4})\,dx
 \ll k^{-2}\log^{-2} k .
\]
这里 \(k\ge3\) 且 \(\beta(1-1/k)>1\)。其余区域 \(P\le k^{-4}\)，H 振幅为 \(O(\log k)\)。截断误差指数小，故得上界。

于是若保持这个次数上限，要求 \(0<A-B\gamma\to0\) 且 P 非负，就必须有 \(B=o(k^2\log^2 k)\)。上界使用实多项式，尚未控制整系数解。
