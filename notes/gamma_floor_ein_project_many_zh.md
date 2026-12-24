# 有限多个素数的投影

固定非空素数集 \(S\)。取
\[
 m=\prod_{p\in S}p^{k_p},\qquad
 G(z)=\left(1+\sum_{p\in S}k_p\right)F(z)-\sum_{p\in S}k_pF(pz),
\]
其中 \(k_p\ge1\)，若含 2 则 \(k_2\ge2\)。令 \(k_p\log p=(\beta_p+o(1))\log D,\ \beta=\sum\beta_p<1,\ W=D\log D\)。在实数处
\[
 G(m)-\gamma=(1+\sum k_p)E_1(m)-\sum k_pE_1(pm)>0.
\]
在 \(p\in S\) 处，同一幂级数的值记为 \(g_p\)。它收敛，因为分母中 \(j!\) 的赋值不超过 \(j/(p-1)\) 而 \(k_p>1/(p-1)\)。

若高度至多 \(\exp((h+o(1))W)\) 的有理数 \(r_D\)，在实数处逼近 \(G(m)\) 的误差至多 \(\exp((-a+o(1))W)\)，在各 \(p\) 处逼近 \(g_p\) 的误差至多 \(\exp((-b_p+o(1))W)\)，则
\[
 \min(a,2-2\beta)+\sum_{p\in S}\min(b_p,2\beta_p)\le1+h.
\]
这里 \(a,b_p,h\ge0\)。沿用[投影满秩](gamma_floor_ein_project_zh.md)，固定系统取全部 \(F(cz),e^{-cz}\)，其中 \(c\in\{1\}\cup S\)。其有理函数线性独立性可由最短关系得到。若常数及指数函数以外有最少若干个 \(F\) 项构成关系，将一个系数归一化后求导，由最短性其余 \(F\) 的系数都必须为常数，然后由指数函数各系数的极点矛盾排除。齐次投影的 \(w/t\) 仍随齐次次数趋于 2。

在每个有限处，整数行的余项从 \(K\) 开始，其赋值至少
\[
 \min_{j\ge K}\big(j(k_p-1/(p-1))-\log_p j\big)
 \ge K k_p-O_p(K).
\]
用[两处证明](gamma_floor_ein_project_local_zh.md)中的同一个非零整数，将所有 \(p\in S\) 的绝对值同时相乘即可。

若固定 \(r\in\mathbb Q\setminus\{0\}\)，每个 \(\beta_p>0\) 的位置都满足 \(g_p\to0\)，所以 \(b_p=0\)。其余位置本身有 \(2\beta_p=0\)。故分散到有限多个素数并不增加对固定候选可用的有限处贡献。在实数处，若 \(r=\gamma\)，则误差的负对数至多 \(m+\log(m+1)=o(W)\)，同样无法排除。
