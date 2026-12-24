# 混合项的统一逼近指数

沿用[实数误差](gamma_quantum_jointlift_zh.md)的原始阶梯。取固定有理数 c，无理实数 g，定义
\[
 A=w-2cu,\quad B=s-cv,\quad
 L=A+(v-2gu)/e,\quad R=B-gA.
\]
当 \(c=\gamma,\ g=eE_1(1)\) 时，L 为前面的 \(\Delta\)，R 为实数替换后 yz 的系数。在欧拉常数有理的假设下，g 无理由[线性独立性](gamma_quantum_pathmeasure_zh.md)得到。

对每个充分大 j 的六项平方同余，令 \(m_j\) 是非零二次型高度至多 \(M_j^\sigma\) 时 \(\max(|L|,|R|)\) 的最小值。对 \(1/2<\sigma<1\)，
\[
 \limsup_j\frac{\log m_j}{\log M_j}=1-\sigma .
\]
允许最小值为零时把对数解释为负无穷。

## 上界

取 \(u=v=0\) 会使 \(L=w\)，故改用 \(w=2cu,\ s=cv\)，使 \(A=B=0\)。令 \(B_*=\operatorname{lcm}_{i=j}^{j+5}M_i,\ T_*=T_{j+5}\)。由面积估计，取 \(1/2<\tau<\sigma\)，有非零整数对满足
\[
 v\equiv 2u T_*\pmod{B_*},\quad
 |u|\le M_j^\tau,\quad |v-2gu|\le 2B_* M_j^{-\tau}.
\]
两组一次同余同时成立，清 c 的分母并乘 \(\operatorname{lcm}(1,\ldots,j+5)^2\) 即满足平方同余，见[二次型构造](gamma_quantum_jointlift_zh.md)。高度和误差只多出 \(M_j^{o(1)}\) 因子，令 \(\tau\uparrow\sigma\)。

## 低误差解的间隔

设 \(0\le\eta<1-\sigma\)，在每个满足 \(m_j\le M_j^\eta\) 的起点选一个解。若 \((A,B)\ne0\)，取此对清固定分母后为 \((U,V)\)。否则取 \((2u,v)\)。无论在哪种情况下都得到
\[
 (U,V)\ne0,\quad |U|+|V|\ll M_j^\sigma,\quad
 |V-gU|\ll M_j^\eta,\quad j!\mid D_j(V-T_j U)
\]
其中 \(D_j=M_j^{o(1)}\) 为正整数。这由两组一次同余相减得到。

任取 \(1<r<1/(\sigma+\eta)\)。在充分大的 \([N,rN]\) 内，任意两对的交叉行列式乘两个 D 后被 \(N!\) 整除，绝对值至多 \((N!)^{r(\sigma+\eta)+o(1)}\)。故所有对彼此成比例。若相邻解的起点比最终都不超过 r，就有固定既约比例 \((U_0,V_0)\)。

因 g 无理，\(V_0\ne gU_0\)，该比例的乘数为 \(O(M_j^\eta)\)。这与[一次高度下界](gamma_cm_dickmanpairmixedbinary_zh.md)矛盾，因 \(\eta<1/2\)。

于是无穷多解的相邻起点比的上极限至少为 \(1/(\sigma+\eta)\)，特别地不能覆盖全部充分大起点。令 \(\eta\uparrow1-\sigma\) 即得下界。

## 欧拉常数有理时的逐点结论

当 \(c=\gamma\in\mathbb Q,\ g=eE_1(1)\)，[任意多对列的插值](gamma_quantum_even_zh.md)给出
\[
 m_j=M_j^{1-\sigma+o(1)}.
\]
事实上取上面的非零整数对 \((U,V)\) 乘以 \(D_j\)，满足模 \(j!\) 的条件，且高度不超过 \((j!)^{\sigma+o(1)}\)。故 \(|V-gU|\ge M_j^{1-\sigma-o(1)}\)。它由 \(m_j\) 乘常数控制，结合原有上界即证。此处可用 \(a=\gamma\) 的关键在于有理性假设。
