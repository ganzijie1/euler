# 单个分圆塔的最佳线性赋值常数

取 \(N=1,\ p\ge5,\ d=1/(p-1)\)。记
\[
 u_h=p^{h-1}\log_p(1-\zeta_{p^h}),\qquad u=\lim u_h,\qquad
 A_r=r+d-p^{1-r}d\quad(r\ge1).
\]
则对非常数多项式有
\[
 \sup_{P\in\mathbb Q_p[X]}\frac{v_p(P(u))-\min_j v_p([X^j]P)}{\deg P}
 = (1-2d)2d+\sum_{r\ge1}\frac{2}{p^r}A_r.
\]

## 轨道距离

以 \(a\in\mathbb Z_p^\times\) 表示分圆作用。若 \(a\not\equiv\pm1\bmod p\)，则 \(v_p(u^a-u)=2d\)，上标表示作用。事实上第 1 层的对数首项为非零常数乘 \((\zeta_p-1)^2\)，作用后首项乘 \(a^2\)，往后误差赋值大于 \(2d\)。若 \(a\equiv\pm1\bmod p\)，令 \(r=v_p(a\mp1)\)。由取逆不改对数及[惯性公式](gamma_cotangent_inertia_zh.md)，赋值为 \(A_r\)。故在归一化 Haar 测度下，距离赋值的平均为上式右侧 \(C_p\)。这里使用每个 \(r\ge1\) 的概率 \(2/p^r\)。

## 最优性

由 Gauss 范数乘法性和分解为一次因子，非整根的贡献为零。对每个整根 \(\alpha\)，取使 \(v_p(u^b-\alpha)\) 最大的轨道点，紧性保证存在。超度量不等式给出
\[
 v_p(u^a-\alpha)\le v_p(u^a-u^b).
\]
积分即知其平均至多 \(C_p\)。因 \(P\) 的系数在基域中，\(v_p(P(u^a))\) 恒定，得到上界。

取 \(P_h\) 为 \(u_h\) 的首一最小多项式，全部共轭均整。把 \(u_h\) 的各共轭与 \(u\) 的距离赋值平均，就得到 \(v_p(P_h(u))/\deg P_h\)。对每个 \(a\ne\pm1\)，\(v_p(u_h^a-u)\) 最终等于 \(v_p(u^a-u)\)。由非负性和 Fatou 引理，下极限至少为 \(C_p\)，结合上界得到等号。
