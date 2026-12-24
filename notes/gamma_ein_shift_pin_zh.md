# 保留固定对数坐标时的二进极限

取[周期组](gamma_ein_shift_blocks_zh.md)中的谱投影 \(\Pi_i\)。以下证明对任意素数 \(\ell\)，谱投影的分母都由同一个显式整数 \(m!(a)_m\) 控制。在二进处其对数代价为 \(O(q)\)。

记 \(\rho\) 为 D 的根。由[微分方程](gamma_ein_shift_kummer_zh.md)，对 \(k\ge1\)
\[
 \rho D^{(k+1)}(\rho)=(\rho+a+m-k)D^{(k)}(\rho)
 -(m-k+1)D^{(k-1)}(\rho).
\]
因此 \(\rho^{k-1}D^{(k)}(\rho)/D'(\rho)\) 皆为代数整数。把 D 在 \(\rho\) 处展开并代入 0，得
\[
 \frac{m!D(0)}{\rho D'(\rho)}
 =\sum_{k=1}^m\frac{(-1)^km!}{k!}
 \frac{\rho^{k-1}D^{(k)}(\rho)}{D'(\rho)}
\]
为代数整数。谱投影由 \(\operatorname{adj}(\rho I+P)/D'(\rho)\) 表示，得到所述分母界。特别 \(v_2(m!(a)_m)\le m+q\)。

固定一个早期组的一个坐标 X，令 \(\delta_q=(1+2^{3q})^{-1}\)，
\[
 Z_q=\delta_q X+(1-\delta_q)A_{q,0}.
\]
实处 \(Z_q-\gamma=O(\exp(-q\log2+o(q)))\)。二进处 \(1-\delta_q\) 的赋值为 \(3q\)，新组平移贡献的赋值至少 \(3q-(m+q)\ge q\)。故在[全部分裂域上](gamma_ein_shift_infinite_zh.md)平移函数一致趋于 X 的非零平移。改变 X 可以改变该极限，同时实数极限保持不变。

所以在移动组之外加入一个固定坐标确实能取得一致收敛，但所得极限随固定坐标的选取而变化。这个构造没有确定属于欧拉常数的唯一算术作用。
