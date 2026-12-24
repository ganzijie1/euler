# 带符号积分的权重压缩与抵消

取[最小节点上限](gamma_ein_shift_square_zh.md) \(N=P_0^2\)，其中 \(P_0\) 是不超过 \(m/2+1\) 的最大素数。设质量为 1。任意[可达的 T](gamma_ein_shift_mesh_zh.md) 满足 \(|T|\le2\) 时，都有一组同样可行的整数权重，满足
\[
 \log(2+\sum|u_x|)\le (3+o(1))m\log m.
\]

## 约去对数和质量

记 \(\Omega(x)=\sum_p v_p(x)\)，对每个合数 \(x\le N\) 取
\[
 w_x=\delta_x-\sum_{p\mid x}v_p(x)\delta_p+(\Omega(x)-1)\delta_1 .
\]
所有满足对数相消与质量 1 的权重唯一写成
\(\delta_1+\sum z_x w_x\)，其中 \(z_x=u_x\) 取合数坐标。因为对数相消等价于各素数指数和为零，减去右侧后剩余素数坐标与 1 坐标只能是零。

令 \(L=\operatorname{lcm}(1,\ldots,m)\)，\(a_x=Lm!\,T(w_x)\)。这是整数且
\[
 |a_x|\le O(\log N)Lm!\sum_{i=1}^m N^i/i!
 \le \exp((2+o(1))m\log m).
\]
若全部为零，只需将每个 \(z_x\) 按 \(m!\) 取余。否则取 \(|a_y|\) 最大的 y。对每个 \(x\ne y\)，加上整数倍的 \(m!(a_yw_x-a_xw_y)\)，使 \(|z_x|\le m!|a_y|\)。调整保持 T、全部矩整除、对数相消与质量。最后
\[
 |z_y|\le Lm!|T-T(\delta_1)|/|a_y|+\sum_{x\ne y}|z_x|.
\]
由于 \(T(\delta_1)\) 有界，且 \(\|w_x\|_1=O(\log N)\)，得到所述上界。

## 抵消不可忽略

取 \(T=\lfloor b\gamma\rfloor/b\) 或其相邻上方格点，其中 \(1/b\) 为精确步长。故有一个严格非零的带符号误差至多 \(1/b=e^{-m+o(m)}\)。用压缩后的权重实现它。[绝对积分代价](gamma_ein_shift_cost_zh.md)迫使这些表示的绝对积分 E 对每个固定 \(\epsilon>0\) 最终大于 \(e^{-\epsilon m}\)。所以绝对积分与带符号积分绝对值之比至少为 \(e^{m-o(m)}\)。若 \(\gamma\) 有理，充分大的 m 时相邻上方格点仍然能做到上述全部性质。真正需要的是在无限多阶上实现 \(0<b|T-\gamma|=o(1)\)，或找到更小的实际分母并配合严格误差界。

## 大分母对绝对积分的反向限制

如果 T 的最简分母含有 \((m/2,m]\) 中的素数 p，则 \(p\nmid c_p\)，因为只有这一项贡献 p 分母。取第一个 \(j\ge\lceil\sqrt m\rceil\) 且 \(c_j\ne0\)，就有 \(j\le p\)。由[代价证明](gamma_ein_shift_cost_zh.md)末段的局部整除求和，对 \(p/m\le1-\epsilon\) 的情形，
\[
 \log H\ge(1/4-o(1))(m-p)\log m .
\]
若分母为完整 b，取大于 \(m/2\) 的最小素数，得到
\(\log H\ge(1/8-o(1))m\log m\)。
半高区间估计与 Gram 矩阵的粗放大界给出 \(\|F\|_1\ge H e^{-O(m)}\)。因此
\[
 E+\sum |u_x|/x\ge \exp((1/8-o(1))m\log m).
\]
这里未假设同号。该界同时允许 E 与系数绝对值之和中仅一个很大。
