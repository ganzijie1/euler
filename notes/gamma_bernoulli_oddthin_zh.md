# 用素数上的抛物线抽取四分之一检验的样本

在[四分之一阈值](gamma_bernoulli_oddquarter_zh.md)中，每个 \(N\) 原来取 \(T^2\) 对指数，\(T=\lfloor N^{3/5}\rfloor\)。以下固定样本表只需 \(O((\log N)^2(\log\log N)^9)\) 对，完全由 \(N\) 确定。继续使用前篇的曲线周期子空间定理。

取 \(J=\lceil\log\log N\rceil,\ P=\lceil J^4\log N\rceil,\ M=T-J\)，只讨论充分大的 \(N\)。对每个 \(P<p\le2P\) 的素数，每个 \(0\le a<p\)，记 \(b\) 为 \(a^2\) 在 \([0,p)\) 的剩余。取
\[
 (t,u)=(\lfloor Ma/p\rfloor+i,\lfloor Mb/p\rfloor+j),
 \qquad 1\le i,j\le J .
\]
重复按次数计。若 \(P_N^*\) 是这些样本中 \(4b_N D_N(t,u)>\det T_N\) 的比例，则
\[
 \gamma\in\mathbb Q\implies P_N^*=0\text{ 最终成立},\qquad
 \gamma\notin\mathbb Q\implies\limsup P_N^*>0 .
\]
同样适用于保留整数质量、整数调和项且允许实权重的极小值。

## 一致的指数和

写 \(e(x)=\exp(2\pi ix)\)。对 \(\alpha,\beta\in[-1/2,1/2]\)，只要 \(M\max(|\alpha|,|\beta|)>2J\)，就有
\[
 \left|\mathbb E e(t\alpha+u\beta)\right|=O(J^{-1/2}).
\]
若最大模至少为 \(J^{-1/2}\)，用对应平移变量的几何级数即可。否则去掉两个下取整的代价为 \(O(J^{-1/2})\)，平移因子不影响绝对值。设 \(|M\alpha|>2J\)，另一种情况交换两个频率的角色。

在模 \(p\) 的剩余上展开 \(e(M\alpha a/p)\)，其频率 \(k\) 的系数绝对值至多
\[
 \min(1,1/(2\operatorname{dist}(M\alpha-k,p\mathbb Z))).
\]
故系数绝对值和为 \(O(\log p)\)，第二坐标也一样。对每个非零频率对 \((k,l)\)，归一化的 \(\sum_a e((ka+la^2)/p)\) 绝对值至多 \(p^{-1/2}\)。当 \(l\ne0\) 时，平方后按两个下标之差分组，只有差零的一组留下。由此非零频率总贡献 \(O(p^{-1/2}\log^2 p)\)。

零频率项至多 \(1/(2J)\)，除非某个距离 \(M\alpha\) 不超过 \(J\) 的整数被 \(p\) 整除。这些整数均非零，绝对值至多 \(2T\)，各有至多 \(\log(2T)/\log P\) 个大于 \(P\) 的素因子。由素数定理，坏素数所占加权比例为 \(O(J\log T/P)=O(J^{-3})\)，因为各权重正比于 \(p\)。合并即得所需界。样本数为 \(J^2\sum_p p=O(J^2P^2/\log P)\)。

## 代入格上的频率

有理方向直接继承整张表的逐项界。无理方向仍选前篇 \(r\ge c>0\) 的子列。对每个固定非零整数频率 \((k,l)\)，有 \(1\le |q|=|-ks_2+ls_1|\ll_{k,l}N/\sqrt{\log N}\)。取 \(\alpha,\beta\) 为 \(q\log3,q\log5\) 的中心剩余。由[两个对数的同时下界](gamma_bernoulli_oddcover_zh.md)
\[
 M\max(|\alpha|,|\beta|)\gg_{k,l}(\log N)^{3/10}>2J
\]
对充分大的 \(N\) 成立。故新样本在该子列仍给出二维均匀分布，原来的正面积邻域仍有正比例命中。

这减少了需检查的指数对数目。无理方向仍依赖不退化子列，未独立证明有无限次命中。
