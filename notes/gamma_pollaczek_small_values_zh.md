# 整数轨道上多项式取小值的阈值

设 \(m\to\infty\) 的素因子均在一个固定有限集合中。取固定不同正整数 \(d_1,\ldots,d_l\)，以及非零整数多项式 \(P_m\)，总次数至多 \(D\)，系数对数大小 \(o(m)\)。定义
\[
 V_m=P_m(G(d_1m),\ldots,G(d_lm)),\quad
 G(n)=\gamma+\log n-H_n+1/(2n).
\]
令 \(h\) 为这些 \(d_i\) 和 \(m\) 涉及的固定素数总数，\(R=\binom{D+h}h,\ d_*=\max d_i\)。在[曲线周期子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L170-L186)的前提下，
\[
 \gamma\in\mathbb Q\quad\Longrightarrow\quad
 \log|V_m|\ge -R Dd_*m-o(m).
\]

## 证明

由[精确关系下界](gamma_pollaczek_height_zh.md)的调和数部分，\(V_m\) 最终非零。这里仅需固定集合内的素数对数及 \(\gamma\) 充当常数，乘上大小为 \(O(\log m)\) 的指数，故无需限制 \(m\) 为 2 的幂。

令 \(\gamma=a/b\)，\(Q=(2b\operatorname{lcm}(1,\ldots,d_*m))^D\)。则 \(QV_m\) 为至多 \(R\) 个固定曲线周期（素数对数的单项式）的整数线性组合，系数至多 \(Qe^{o(m)}\)。在这些周期的有理线性包中取基 \(\beta\) 并清固定分母，得到非零 \(x\cdot\beta\)，其系数高度 \(H\le Qe^{o(m)}\)。

若基长为 \(r\)，则 \(|x\cdot\beta|\ge H^{1-r-o(1)}\) 在 \(H\to\infty\) 时成立。事实上将这一线性型用 \(r-1\) 个坐标型补全，若违背下界则子空间定理给出固定较低维有理子空间中的无穷子列。对该子空间取整格基重新应用论证，因 \(\beta\) 的有理线性独立性，限制后的各基方向取值仍独立，降至一维即矛盾。系数有界的情形直接取有限最小值。除回 \(Q\) 并用素数定理得结论。

## 一次关系的两种阈值

只取 \(G(m),\,m=2^k\) 时，对数项至多有 \(\log 2\)，阈值为 \(2m+o(m)\)。例如只需无穷次构造整数 \(a_m,b_m\) 满足 \(b_m\ne0,\ \log\max(|a_m|,|b_m|)=o(m)\) 以及
\[
 |b_m G(m)-a_m|<e^{-(2+\epsilon)m}.
\]
若一次组合精确消去全部对数项，则可直接用非零有理数的分母，阈值改为 \(d_*m+o(m)\)。在两种情形中，系数只按 \(m\) 的固定次幂增长时还须考虑[形式展开下界](gamma_pollaczek_orbit_zh.md)。
