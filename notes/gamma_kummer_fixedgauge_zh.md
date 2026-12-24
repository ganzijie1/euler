# 固定 Kummer 对象上移动 de Rham 基的极限

[变动纤维的例子](gamma_kummer_limit_zh.md)可加强到单个对象 \(H^1(\mathbb G_m,\{1,5\})\)，条件是允许移动 de Rham 基。固定 Betti 路径与环路。取
\[
 q_N=2\sum_{j=0}^{N-1}\frac{(2/3)^{2j+1}}{2j+1}.
\]
把第二列减去第一列的 \(q_N\) 倍，得到
\[
 P_N=\begin{pmatrix}1&\log 5-q_N\\0&2\pi i\end{pmatrix}.
\]
每个阶段都使用同一 Betti 行，其二进算术作用完全相同。5 处惯性给出全部 \(\mathbb Z_2\) 平移，有限扩域后仍含开子群，见前文的局部计算。基变换同时属于 \({\rm GL}_2(\mathbb Z_2)\)。

实处由反双曲正切级数，有
\[
 0<\log5-q_N\le\frac{18}{5(2N+1)}(2/3)^{2N+1}.
\]
二进处由同一个级数，\(v_2(\log_2 5-q_N)=2N+2\)，因为奇数分母均为单位，尾项赋值严格递增。这里 \(\log_2\) 表示二进对数。有理数 \(q_N\) 的对数高度为 \(O(N)\)，其分母整除 \(3^{2N-1}\operatorname{lcm}(1,\ldots,2N-1)\)。当 \(2N-1=3^k\) 时，末项的 3 进赋值严格最小，故高度至少为 \((2N-1+k)\log 3\)。

因此实、二进两处的对数坐标可以同时指数趋零，同时保留完全固定的算术作用。系数还满足一阶非齐次递推，由上述尾项直接给出。任给有理数 c，把 \(q_N\) 换成 \(q_N-c\) 就能在两处取得同一个极限 c。

这不违反[普通周期的轨道结论](https://github.com/openai/math/blob/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)。实处换基矩阵的极限含 \(\log5\)，不能作为原对象的有理 de Rham 基。即便对每个固定次数的张量幂，取极限仍得到相应的对角矩阵张量幂。因而若用近似对象证明欧拉常数无理，需独立控制极限基的有理结构。

## 所有固定素数同时收敛

若放开递推条件，仍取上面的固定对象，给定任意实数 \(x\) 和各素数处的整元 \(x_p\in\mathbb Z_p\)。令 \(M=\operatorname{lcm}(1,\ldots,N)\)，取 N 与 2N 之间的素数 l 和满足 \(l^a\ge M e^N\) 的最小非负整数 a。用中国剩余定理选取整数 A，使
\[
 A\equiv l^a(\log_p5-x_p)\pmod{p^{v_p(M)}}\quad(p\le N)
\]
并在此剩余类中使 A 离 \(l^a(\log5-x)\) 最近。使用标准支 \(\log_p p=0\)。置 \(q=A/l^a\)，则
\[
 |\log5-q-x|\le e^{-N}/2,\qquad
 |\log_p5-q-x_p|_p\le p^{-\lfloor\log_p N\rfloor}\quad(p\le N).
\]
高度满足 \(h(q)\le\log M+N+O_x(\log N)\)。该构造中每个固定素数处的矩阵最终整，所有局部上三角坐标都可事先指定。分母的素因子随 N 逃往无穷，这个条件不可忽略。若只允许固定有限多个素因子且所有这些局部坐标收敛，则各自分母指数有界，实收敛使有理换基参数最终恒定。
