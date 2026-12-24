# 二阶积分倒数的二次扩张条件

记 \(\mathcal E\) 为 E 函数在代数点的值环，\(K=\operatorname{Frac}(\mathcal E)\)。用[两条实射线](gamma_cm_dickmanpairmixedpv_zh.md)和[取值轨道](gamma_ein_jetorbit_zh.md)中的
\[
 U=5E_1(1)+E_1(-1),\quad V=5E_2(1)+E_2(-1),\quad
 G_0=U-6\gamma,\quad G_1=V-3\gamma^2 .
\]
则
\[
 1/G_1\in\mathcal E \ \Longrightarrow\
 \gamma^2\in K,\qquad [K(\gamma):K]=2 .
\]
特别地，两个倒数不能同时属于 \(\mathcal E\)。更强地，\(1/G_1\in\mathcal E\) 与 \(G_0\in K\) 不能同时成立。

## 将有限个关系变为多项式恒等式

给定包含 V 的有限组 E 值及它们上的有限组代数系数多项式关系，可以将每个值 \(\xi\) 替换成一个 \(p_\xi(t)\in\mathbb C[t]\)，使各关系恒成立，并满足
\[
 p_\xi(0)=\xi,\quad p_V(t)=V+t.
\]
若包含 U，也可保持 U 不动。

证明取前篇的自同构，固定指数和 L，仅将对应 \(E_2(-x)\) 的第二层原函数平移 1。把它提升到包含全部 E 函数和所有关系除以 \(x-1\) 后的 E 函数的有限 Picard–Vessiot 合成域。用[一阶取值论证](gamma_ein_value_orbit_zh.md)中的除法与普通点性质，提升后的自同构的每个非负整数次幂作用后再在 1 取值，所有关系仍成立。

对每个 E 函数，群作用在其方程有限维解空间上由可逆常矩阵给出，故第 n 次幂后的值为有限和 \(\sum_\lambda P_\lambda(n)\lambda^n\)，各 \(\lambda\ne0\)。这样的表示按互异底数合并后唯一，因为移位算子减 \(\lambda\) 反复作用能消去该底数的项，在别的底数块上可逆。于是映射
\[
 \sum_\lambda P_\lambda(n)\lambda^n\longmapsto\sum_\lambda P_\lambda(t)
\]
保留加法和乘法，包括不同底数乘积相同的情形。它在零点保留原值，且将 \(V+n\) 送到 \(V+t\)。这就得到所需替换。每个原来非零的分母都会变成非零多项式。

## 次数论证

设 \(B=1/G_1\in\mathcal E\)，则 \(\gamma^2=(V-1/B)/3\in K\)。若 \(\gamma=P/Q\)，其中 \(P,Q\in\mathcal E,\ Q\ne0\)，则
\[
 B(VQ^2-3P^2)=Q^2.
\]
应用上述替换得
\[
 3(p_P/p_Q)^2=V+t-1/p_B(t).
\]
因为 \(p_B(0)\ne0\)，右边在无穷远有一阶极点。左边的极点阶只能是偶数，矛盾。这也给出一般结论，任意 \(B\in\mathcal E\setminus\{0\}\) 的 \(V-1/B\) 在 K 中都不是 d 次幂，\(d\ge2\)。即使将 V 换成任一具有上述平移的 E 值也成立。

尚未建立 \(1/G_1\) 的 E 值表示。上述结果也没有证明 \(\gamma\) 属于或不属于 K。
