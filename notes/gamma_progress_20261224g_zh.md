# Gregory 轨道、张量幂整性和端点传播

接续[正 Bernstein 表示](gamma_progress_20261224f_zh.md)。令 \(g_n=(-1)^{n-1}\int_0^1\binom un du\)，\(G_n=\sum_{j=1}^n g_j/j,\ V(z)=\sum g_j z^j/j\)，则 \(V(1)=\gamma\)。

## 算术作用

固定奇素数部分，对几乎所有二进分圆作用，单位根 \(\exp(2\pi i P(n)G_n)\) 的[连续块](gamma_gregory_haar_zh.md)乃至所有幂次的[联合块](gamma_gregory_joint_zh.md)均匀分布。但保持实收敛的二进作用[至多可数](gamma_gregory_countable_zh.md)。[有限素数刚性](gamma_gregory_rigid_zh.md)与[全部素数正矩刚性](gamma_gregory_globalrigid_zh.md)区分原嵌入。若 \(\gamma\) 有理，这些结论仍能成立。[共同分母](gamma_gregory_tailden_zh.md)对数为 \(n\log n+o(n)\)。

## 对称幂

[原函数的局部留数](gamma_gregory_branch_zh.md)与[移动多项式](gamma_gregory_movingbranch_zh.md)表明固定一次组合的整性代价很高。对整系数 \(F(z,Y)=\sum_{j=1}^d E_j(z)Y^j\)，要求 \(F(z,V)\) 到 n 次截断全为整数。对固定 d，常数向量的[格不变因子](gamma_gregory_tensorbranch_zh.md)对数为 \(n\log n/(d+1)+O_d(n)\)。[幂次随 n 增长](gamma_gregory_tensorheight_zh.md)时，对数个幂次使所有系数都可以限制在指数规模。对固定 j，令 \(d=\lfloor\log^2 n\rfloor\)，指定仅 \(E_j(0)\) 非零时其最小正值的对数为[ \(2n/j+o(n)\)](gamma_gregory_tensorlocal_zh.md)。

## 实端

[反转多项式](gamma_gregory_tensorjet_zh.md)的区间范数小时，偏导数须消失一段。[格体积](gamma_gregory_tensorbox_zh.md)给出了大量小解，但它们有共同端点因子。甚至只要求各幂相加后的余项一致小，[绕端点的插值](gamma_gregory_tensorrotation_zh.md)也给出了次数下界。若端点只保留一次项，保留非零整数多项式要求实区间余项的上确界至少为 \((n+d+2)^{-O(d)}\)。尚需将之与端点实际误差区分。这些研究推导尚未证明欧拉常数无理。
