# 用稀疏的有理频率达到全频率极值

[全部频率](gamma_cm_dirichletfull_zh.md)中的常数约为 \(2.82755554\)。给定任意趋于无穷的频率预算 \(B(p)\)，只用至多 \(B(p)\) 个形如 \(k\equiv a/d\bmod p\) 的频率即可逼近此常数。这里 \(a,d\) 是正整数，可以同时要求 \(a,d\le B(p)\)。把大于 \(p/2\) 的代表改为相反数时不改变归一化扭曲。

记 \(\mathbb E_p\) 为奇特征平均。对固定整数 \(R\ge2\) 定义
\[
 T_R=\sum_{2\le a\le R}\Lambda(a)^2/a^2,\qquad
 F_R(\chi)=1-\frac{\gamma}{T_R}\sum_{2\le a\le R}\frac{\Lambda(a)}a\bar\chi(a).
\]
则 \(\mathbb E_p F_R=1,\ \mathbb E_p|F_R|^2=1+\gamma^2/T_R\) 对充分大的 \(p\) 精确成立。由前文投影公式 \(\mathbb E_p F_R U_\chi\to\gamma\)。

取 \(M_y\) 如前文，用 \(G=F_R M_y L(1,\chi)\) 代替 \(F_R\)。对固定的 \(R\)，
\[
 \lim_{y\to\infty}\limsup_p\mathbb E_p |G-F_R|^2=0
\]
因为 \(F_R\) 一致有界。对 \(\mathbb E_p G\) 归一化后，取 \(\alpha_\chi=G/(n\mathbb E_pG)\)。由二次矩上界，配对 \(U_\chi\) 的误差也在上述两重极限中趋零。展开 \(F_R M_y\) 仅用到 \(\bar\chi(a)\chi(d)\)，其中 \(a\le R,d\mid P_y\)。故实仿射组合的支撑最多 \(R\,2^{\pi(y)}\) 项。先固定 \(R,y\)，再令 \(p\) 大到支撑与分子分母上限均不超过预算。用有理系数在同一支撑内任意逼近，最后按 \(R\) 选择 \(y\) 并对角化即得结论。

这里的极值逼近使用了随精度变化的实数目标。若需要实际选择有理系数，可以对固定 \(R,y\) 用调和数极限计算 \(\gamma\) 的任意精度近似，并用有限和计算其余归一化量。
