# 从周期轨道到欧拉常数的有理逼近

**尚未证明欧拉–马歇罗尼常数 \(\gamma\) 无理。** 这份研究笔记记录本次推导、检验与缺口，未经独立审稿，不主张首创。

## 要传递哪一条关系

[OpenAI 的周期轨道预印本](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)使用算术张量几何来研究周期的代数关系。[Fresán 与 Jossen 的第 12.8 节](https://javier.fresan.perso.math.cnrs.fr/expmot.pdf#page=283)给出了欧拉常数对应的非平凡指数动机扩张。在选定基下关注
\[
 P=\begin{pmatrix}1&\gamma\\0&2\pi i\end{pmatrix}.
\]
只要能证明任一有理关系 \(bP_{12}-a=0\) 在某个非零加法平移 \(P_{12}\mapsto P_{12}+u\) 后仍成立，相减就得到 \(bu=0\)。这足以排除 \(b\ne0\)。关键困难是把关系传给这个平移。[适用范围核对](gamma_openai_period_scope_zh.md)中，指数连接的不规则奇点和快速衰减链仍缺少所需的比较论证。

## 两种试验及其局限

**椭圆积分。** [对数 Borel 变换](gamma_cm_laguerreelliptic_zh.md)把一组阶乘级数化为两个互补椭圆积分。实端消除跳跃要求平移量恰为 \(\gamma\)。[反射差的二重零点](gamma_elliptic_double_zh.md)说明模 \(p^3\) 可以读出输入的平移量模 \(p\) 的值。[两个端点的乘积](gamma_elliptic_terminal_zh.md)的一阶对数导数却只剩 \(H_n+2\log2\)，两处的 \(\gamma\) 互相消去。还需要一条独立的算术条件，选出实端无跳跃的那条直线。

**调和数。** 写 \(A_j=\sum_n w_n(H_{jn}-1/(2jn))\)。质量一和零对数和使 \(A_j\) 逼近 \(\gamma+\log j\)。各素数的差分 \(pA_{pn}-A_n\) 可以控制[固定行数的局部可解性](gamma_bt_binetcriterion_zh.md)，共同看不到的变化为 [\(c/n\)](gamma_bt_binetinvisible_zh.md)。当 \(w\) 为整数权重，且 Binet 核绝对积分至多 \(1/8\) 时，[中心差分估计](gamma_bt_binetcentralpoly_zh.md)给出前 \(M\) 个调和值的公分母奇部对数至少为 \(0.841M-O(\log M)\)。[单点权重](gamma_bt_binetfixedden_zh.md)同时满足这个下界和 \(A_1=1/2\)。要检测 \(\gamma\)，需要利用误差趋零时第一行与其他行之间更强的约束。

## 可复核的等价判据

取 \(G(n)=2\sum_{j=1}^n(2j-1)^{-1}\)，并设
\[
 U_k=(k+3)G(2^k)-(k+2)G(2^{k+1}),\qquad
 V_k=\frac{U_k-40U_{k+1}+528U_{k+2}-2560U_{k+3}+4096U_{k+4}}{2025}.
\]
对偶数 \(k\ge2\)，有 \(v_2(V_k)=2k+1\) 及 \(|V_k-\gamma|\le4(k+8)64^{-k}\)。令 \(q=2^{2k+1}\)，检验
\[
 |(1+qt)V_k-qz|\le2/5,\qquad 1\le t\le384q,\quad t,z\in\mathbb Z .
\]
若有无穷多个 \(k\) 通过，假定 \(\gamma=a/b\) 会给出整数 \(a(1+qt)-bqz\) 模 \(q\) 等于 \(a\)，绝对值最终不超过 \(b/2<a\)，产生矛盾。反方向由连分数给出。[完整证明](gamma_bt_binetfinite_zh.md)还证明了从 \(k\ge14\) 开始连续失败的层只能对应同一个有理逼近。

[整数区间程序](verify_gamma_bt_binetfinite.py)对 \(k=2,4,\ldots,18\) 的检验均成功。用[独立的区间计算](verify_gamma_bt_binetfailures.py)逐一检查到 \(k=2000\)，共 998 层成功，\(1104,1350\) 两层失败。辅助筛选中最初混淆了分子和分母，修正后另行绕过筛选重算了全部 1000 层，两次失败还有单独的不等式证书。无穷多次成功仍待证明。上面的无理性归约仅依赖初等调和数估计和有理逼近，读者可以单独核对，不需要先接受多尺度构造或预印本的轨道结论。
