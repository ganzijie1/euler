# 给常数列分配较高次数

沿用[五维微分系统](gamma_ein_hp_uniform_zh.md)的 \(Y=(1,Q,\theta Q,P,\theta P)^t\)，令 \(F=n!\)。固定 \(1/4\le v<1\)。若非零整数行 \(B=(B_0,\ldots,B_4)\) 满足 \(BY(1)=0,\ |B_0|\le F^{v+o(1)}\)，则
\[
 \max_{1\le j\le4}|B_j|\ge F^{(1-v)/3-o(1)} .
\]

## 次数与秩

固定 \(v<\nu<1,\ 0<\lambda<(1-\nu)/3\)，取 \(m_0=\lfloor\nu n\rfloor,\ m=\lfloor\lambda n\rfloor\)。辅助行常数列的次数至多 \(m_0\)，另四列至多 \(m\)。

原文证明中，若 \(pY=0\)，比较系数时改用 \(m_0<j\le n+m\)。清分母的一阶差分多项式次数至多 \(4m+4\)，仍有 \(n+m-m_0-1>4m+4\) 个连续零点。因此原来的有理差分矛盾及反向消元仍给 \(p=0\)。

行递推 \(p_{j+1}=\partial p_j+p_jM\) 不会将常数列混入其余四列，因为 \(M\) 第一行是零。于是第 \(j\) 行的各列次数分别至多 \(m_0+j,m+j,\ldots,m+j\)。按相同的基本矩阵及子式论证，若行轨道秩为 \(d\)，则
\[
 \operatorname{ord}_0 pY\le m_0+(d-1)m+d(d-1)/2.
\]

## 高度和阶乘

固定充分小的 \(\delta>0\)，取 \(L=\lfloor m_0+4m-\delta n\rfloor\)。沿用各次系数乘 \(i!\) 的抽屉原理，由 \(m_0+4m+5\) 个未知数得到非零行，满足 \(pY\) 前 \(L\) 项为零，各坐标除去对应阶乘后的系数为 \(e^{O_{\lambda,\nu,\delta}(n)}\) 以内的整数。由 \(L>m_0+3m+6\) 知轨道秩为 5。前五行的行列式在 1 处至多消失 \(\delta n+11\) 阶，故递推到 \(\delta n+15\) 阶的行在 1 处张成五维空间。

此时每行的常数列至多 \(m_0!\exp(O(n))n^{2\delta n}\)，其余列至多 \(m!\exp(O(n))n^{2\delta n}\)，因为首行零的结构也保留了高度分配。取四行与 \(B\) 组成非零行列式，按原文的整除论证，其模至少为 \(L!\exp(-O(n))\)。设 \(H=\max_{1\le i\le4}|B_i|\)，则
\[
 L!\le \exp(O(n))n^{8\delta n}
 \left(|B_0|(m!)^4+H m_0!(m!)^3\right).
\]
令 \(9\delta<\nu-v\)，第一项不足以达到下界，故 \(\log H/\log F\ge\lambda-9\delta-o(1)\)。依次让 \(\delta\downarrow0,\lambda\uparrow(1-\nu)/3,\nu\downarrow v\) 即得。

## 整数关系的区间

沿用[两个积分关系](gamma_ein_hp_gap_zh.md)的 \(U_n,V_n,\rho_n,M_n\)。如果 \(\gamma=a/b\) 既约，任意非零整数关系 \(xU_n+yV_n+z=0\)，满足高度不超过 \(F^{1/2+o(1)}\)，则代入
\(B=(bz,by-ax,-ay,bx,by)\)
得到 \(\max(|x|,|y|)\ge F^{1/6-o(1)}\)。因 \(|V_n/U_n|=F^{o(1)}\) 且 \(|z/U_n|=o(1)\)，必有 \(|y|\ge F^{1/6-o(1)}\)。

因此前文长区间结论中的 \(\lambda>6\) 可改为 \(\lambda>9/2\)。若整个 \([N,\lfloor\lambda N\rfloor]\) 都满足 \(\rho_n<\sqrt{M_n}/n^3\)，前文叉积论证给共同有理数 \(E/D\)。由 \(D U_n+yJ_n=-q_n z\)，得
\[
 |D|\ge F^{7/6-o(1)},\qquad |DG-E|\le F^{1/2+o(1)}.
\]
后一式用前文的尾项恒等式，\(G=eE_1(1)\)。因而在末端 \(l=\lfloor\lambda N\rfloor\) 有
\(|G-E/D|\le(l!)^{-2/3+o(1)}\)。在起点分母至多为 \((N!)^{3/2+o(1)}\)，有理假设下 \(G\) 的无理性指数为 2，给出下界 \((N!)^{-3-o(1)}\)，与 \(2\lambda/3>3\) 矛盾。
