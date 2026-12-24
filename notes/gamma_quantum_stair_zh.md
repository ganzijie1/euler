# 每一阶都使用多项式大小的整数系数

设 \(h(J)\) 为满足 \((J+h)!\le (J!)^2\) 的最大非负整数 h。充分大时 \(h\le J-1\)。取[显式基](gamma_quantum_exactbasis_zh.md)，参数为 J 和 \(h=h(J)\)，使用原始 t 列，乘上 \(J!\) 后在 1 处取值，称为 \(F_J\)。记 \(H_J=\operatorname{adj}F_J\)，第二行为 \(B_J\)。这里的 H 是矩阵，调和数另记 \(\mathcal H\)。

下列陈述等价。
1. \(\gamma\) 无理。
2. 对任意充分大的 N，存在有限 \(K\ge N\) 与三维整数列 \(v_j\) 使
\[
 \sum_{j=N}^K B_j v_j=1,\qquad
 \|v_j\|_\infty\le 1000j^5\quad(N\le j\le K).
\]
3. 第二项条件对任意大的 N 成立。

## 两个相反的估计

由定义，\(h(J+1)-h(J)\) 为 0 或 1。因为保持 h 时左边比右边增长慢，而把 h 增加 2 会使左边超过界，后者用
\((J+h+1)!>(J!)^2\) 及 \((J+h+2)(J+h+3)>(J+1)^2\)。
由[尺度公式](gamma_quantum_balancedbasis_zh.md)，
\[
 M=(J!)^2/h!,\quad A=(J+h)!/h!,\qquad
 (2J+1)^{-1}<A/M\le1 .
\]
令 \(g=eE_1(1)\)，\(\ell=(1,g,\gamma)\)。因 \(C=2\mathcal H_J+\mathcal H_h\) 的分母整除 \(J!\)，该矩阵的三行全为整数，第三行每项被 M 整除，如[固定参数的证明](gamma_quantum_dualrec_zh.md)所示。

按[两种误差的计算](gamma_quantum_fastrow_zh.md)，有
\[
 \|\ell H_J\|_\infty\ll J^{O(1)} YZ
 \le J^{O(1)}e^{-\sqrt{2J}},\qquad
 \|H_J^{-1}|_{\ker\ell}\|\ll J^{O(1)}(Y+Z)/M
 \le J^{O(1)}e^{-\sqrt{2J}}.
\]
第二式利用 \(H_J^{-1}=-F_J/M\) 且对 \(\ell z=0\)，
\(F_J z=YV(z_2-z_3/e)+ZW z_3\)，这里坐标从 1 开始。故若 \(\gamma\) 有理，则 \(gB_J\) 离整数向量的距离快于任何负幂趋零。第三项将迫使 g 为整数，矛盾。

## 相邻转移的分母

记 \(F_J(x)\) 为保留 x 的矩阵。按[固定参数的无穷远计算](gamma_quantum_dualrec_zh.md)，
\(F_{J+1}(x)F_J(x)^{-1}\) 在零点无极点，因为下一阶的零点余项消失阶数更大。其余有限点也无极点，因为旧行列式为 \(-Mx^{J+h+2}\)。
把第二列换成无穷远形式余项，旧阶第 i 行的次数至多 \(-n-1+i\)，其中 \(n=J-h-1\)，新阶 n 不减。另两列最高次数为 \(J+1\)。故转移矩阵的多项式次数有绝对上界。

为核对分母，只需固定深度的最高系数。首列 \(J-r\) 次系数为
\(\binom Jr^2 (h+r)!/h!\)，第三列减 C 倍首列后还乘
\(2(\mathcal H_{J-r}-\mathcal H_J)+\mathcal H_{h+r}-\mathcal H_h-2\mathcal H_r\)。固定 r 时均为 J、h 的有理函数。对于第二列，用[阶乘同余](gamma_quantum_exactbasis_zh.md)中的生成多项式，令 \(l=n+1+r=J-h+r\)。除以 M 后的负 l 次系数为带符号的
\[
 \frac{l!h!}{J!}\sum_{a=h-r}^h
 (-1)^{J-a}\binom Ja\binom ha\binom l{J-a}.
\]
每个乘积中 \(l!/(J-a)!\) 和 \(h!/a!\) 都只有固定多个因子，其余两项二项式的较短下标也有界。微分变换只多用固定项。下一阶与本阶的 M 比值为 \((J+1)^2\) 或 \((J+1)^2/(h+1)\)。由 Cramer 法则，转移在 1 处的条目及分母皆为 \(J^{O(1)}\)。取伴随得到
\[
 H_{J+1}=H_J P_J/d_J,\qquad P_J\in M_3(\mathbb Z),\
 0<d_J\in\mathbb Z,\quad d_J+\|P_J\|\le J^{O(1)} .
\]

## 显式的系数界

用[固定参数递推中的 W](gamma_quantum_primitive_zh.md)写
\[
 a_J=W(J+1,0,0,-1),\qquad
 b_J=J^2(h+1)W(J,-2/J+1/(h+1)-2,0,0)
 +(0,1,2+(J-h)^2-h^2)^\top e_2^\top .
\]
第二列这里按 \(M x^{1-n}\) 归一化，初始形式余项除以 M 后为
\(-x^{-(J-h)}+((J-h+1)^2-h^2)x^{-(J-h+1)}+\cdots\)。
取 \(\delta=h(J+1)-h(J)\)，
\[
 E=\operatorname{diag}(1,0,1)+(2/(J+1)+\delta/(h+1))e_1e_3^\top,\quad
 F=\operatorname{diag}(0,\delta(J+1)^2/(h+1),0).
\]
旧列归一化下，下一阶的因子为 \(xE+F+O(1/x)\)。由最高两项得到
\[
 P_J/d_J=\operatorname{adj}\left[
 ((a_{J+1}+b_{J+1})E+a_{J+1}F)a_J^{-1}
 -a_{J+1}E a_J^{-1} b_J a_J^{-1}\right].
\]
取 \(d_J=(h+1)^{2\delta}\)。[符号展开与 108 组有理核验](verify_gamma_quantum_stair.py)给出 \(P_J\) 各项是整系数多项式，总次数至多 5，系数绝对值和至多 300。故每次逐项舍入的总误差在每坐标上至多 \(451J^5\)，足以使用 1000 的常数。

## 逐阶取整

若 \(\gamma\) 无理，对任意充分大的 N，如[两端分解](gamma_quantum_smallbezout_zh.md)选
\(y=(a,1,d)^\top\in H_N\mathbb Z^3\) 使
\(|\ell y|<\|\ell H_N\|_\infty\)。取实列 \(w_N\) 使
\(\ell H_Nw_N=\ell y,\ \|w_N\|_\infty\le1\)。由第二个衰减界，取 K 充分大，使
\(w_K=H_K^{-1}(y-H_Nw_N)\) 的范数也不超过 1。于是有一个两端各用有界系数的实解，又有一个只在 N 处非零的整数特解。两个解之差是相邻块
\[
 (P_j t_j,-d_j t_j)
\]
的和，因为这些块保持向量总和且能从右向左消元。将各 \(t_j\) 逐项取到最近整数，就得到每阶改动为 \(j^{O(1)}\) 的整数解。读出第二坐标即得结论。

这里仍使用了无理性来选定 y。要由纯整数条件反推无理性，须不用该假设构造上述有界系数的表示。
