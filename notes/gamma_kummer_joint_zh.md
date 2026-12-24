# 两组相邻调和数的同时逼近判据

以下使用 [OpenAI 的整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 推出的 \(\log2,\log3\) 各自的无理性指数 2。取 \(Q_m=2^m\)，定义
\[
 D_p(m)=\min_{1\le d\le Q_m}
 \max\big(\|dH_{p^{3m}}\|,\ \|dH_{p^{3m+1}}\|\big),
 \qquad p=2,3 .
\]
若 \(\gamma\) 有理，则两个 \(D_p(m)\) 都是 \(Q_m^{-1+o(1)}\)。若 \(\gamma\) 无理，则任意 \((\sqrt5-1)/2<w<1\) 下，无穷多个 \(m\) 满足
\[
 \max(D_2(m),D_3(m))>Q_m^{-w}.
\]

## 转为两个固定实数

记 \(\alpha=\log p\)。调和数两行依次为
\(3m\alpha+\gamma+O(Q_m^{-3})\) 和 \((3m+1)\alpha+\gamma+O(Q_m^{-3})\)。对给定 \(d\)，若两行乘 \(d\) 后距整数至多 \(E\)，则
\[
 \max(\|d\alpha\|,\|d\gamma\|)\ll m(E+Q_m^{-2}).
\]
反过来也成立，由二阶整数矩阵的行列式为 \(-1\) 或 \(1\) 得到。若 \(\gamma=a/b\)，取 \(d\) 为 \(b\) 的倍数，再对 \(b\alpha\) 用 Dirichlet 逼近得上界，下界用 \(\alpha\) 的无理性指数。

## 三个相邻的最佳逼近

若对某个 \(p\) 最终总有 \(D_p(m)\le Q_m^{-w}\)，取 \((\sqrt5-1)/2<u<w\)。则对每个充分大的实数 \(T\) 有
\[
 \min_{1\le d\le T}\max(\|d\alpha\|,\|d\gamma\|)\le T^{-u},
\]
由相邻二次幂的比为 2 得到。令 \(d_i\) 为最小值严格下降的分母，\(L_i\) 为对应的误差，\(v_i\) 为将 \(d_i(1,\alpha,\gamma)\) 各坐标舍入得到的整数向量。于是
\[
 d_i^{-1-o(1)}\le L_i\ll d_{i+1}^{-u},\qquad
 d_i\ge d_{i+1}^{u-o(1)}.
\]
将后两列分别减去第一列乘 \(\alpha,\gamma\) 得
\[
 |\det(v_{i-1},v_i,v_{i+1})|
 \ll d_{i+1}L_{i-1}L_i
 \ll d_{i+1}^{1-u-u^2+o(1)}=o(1).
\]
故该整数最终为零。相邻两个向量不成比例，因为分母增大而误差严格减小。于是尾部向量同属一个固定有理平面，推出 \(\gamma\in\mathbb Q+\mathbb Q\log p\)。

两个底数若同时满足该情形，\(\gamma\) 属于两个空间的交。由 \(1,\log2,\log3\) 的有理线性无关性，这个交只有 \(\mathbb Q\)。这里的线性无关性由唯一分解和 Hermite–Lindemann 定理即可得到。

## 有限检验

[整数格检验](../check_gamma_kummer_joint.py)取 \(w=2/3\)，对 \(12\le m\le510\) 的每个 3 的倍数计算两个底数。167 个层数均满足最大值严格超过 \(Q_m^{-2/3}\)。单个底数未超过阈值的仅有 \((2,12),(3,18)\)。

具体取 \(S=2^{3m+20}, R=S Q_m^{-2/3}\)，将两调和数乘 \(S\) 后向下取整，记为 \(a,b\)。用球算术通过 \(H_N=\psi(N+1)+\gamma\) 确定这两个整数。可行分母必使格
\[
 (dR/Q_m, da-iS,db-jS)
\]
在首坐标为正且不超过 \(R\)、其余绝对值不超过 \(R+Q_m\) 的盒中有点。检验对约化基核查整变换行列式为单位，再用有理逆矩阵给出盒中全部坐标范围。留下的候选逐个用球算术判定。有限检验没有排除从更大层数开始永久低于阈值。
