# 中心分母对数接近二次的下界

设 \(K/2<k\le K,\ T=K/\log K\)。对密度一的 k 有
\[
 \log\operatorname{den}B(p^k)\gg_p k^2/(\log k)^2 .
\]
使用[定量证明](gamma_quantum_center_rate_zh.md)的记号，以下说明需要改动的步骤。

## 排除大赋值集中的剩余类

对 \(\ell\in[T,2T]\) 记 \(o=\operatorname{ord}_\ell(p)\)。除 \(o(T/\log T)\) 个例外素数，均有 \(o\ge T^{0.47}\)，因为乘法阶更小的素数均整除 \(\prod_{i\le T^{0.47}}(p^i-1)\)，其对数为 \(O_p(T^{0.94})\)。置
\[
 H=\left\lceil \frac{T\sqrt{\log T}}o\right\rceil .
\]
在 \(1\le a<\ell\) 中，满足 \(v_\ell Q(a)>C_p H\) 的 a 只有 \(o(o)\) 个，即个数除以乘法阶趋于零。为证此点，先舍去 \(a<T^{1/4}\)。把其余下标分成二倍区间 \([U,2U)\)，每段再切成长度至多 \(\min(H,U^{3/5})\) 的小段。

每个小段中按模 p 的剩余类分组。若 d 个同类下标都有大赋值，取其中最大者为参数，应用[一致非消失](gamma_quantum_uniformdet_zh.md)。对应各行与矩向量相乘都被 \(\ell^{\lfloor C_p H\rfloor}\) 整除，因为所有下标都小于 \(\ell\)，阶乘是单位。矩向量至少有一个分量为单位，乘伴随矩阵表明行列式也有这么大的赋值。它非零且清分母后对数高度为 \(O_p(H\log T)\)，取 \(C_p\) 足够大即矛盾。故总例外数至多
\[
 O_p(T^{1/4}+T/H+T^{2/5}+\log T)=o(o).
\]

## 轨道上的插值

在每个保留下来的剩余类，用[原插值步骤](gamma_quantum_center_rate_zh.md)的 \(D=\lceil 4C_p H+10\rceil\) 个点。两节点之差的赋值上界改善为
\[
 v_\ell(p^o-1)+\log_\ell K\ll_p o/\log T+1 .
\]
插值损失至多 \(O_p(Ho/\log T)=O_p(T/\sqrt{\log T})=o(K/\log T)\)，而 \(C_p H=o(K/\log T)\)。故每个保留类里的坏 k 少于 D 个。总计 \(O_p(oH)=o(K)\)，舍去的剩余类只占轨道的趋零比例，也只产生 \(o(K)\) 个 k。对 \(p^{k+1}\) 一样。

## 最高位的计数

原二次矩估计仍为 \(o(1)\)。对非零频率 \(h\le T^{1/3}\)，把模一间距阈值改为 \(T^{-1/2}\)。需排除的素数个数至多
\[
 O_p\left(\sum_{h\le T^{1/3}}
 (1+h/\log^2T)(1+T^{1/2}\log^2T/h)\right)=o(T/\log T).
\]
因此星差异至多 \(O(T^{-1/3}+T^{1/2}\log T/K)\)。乘以 \(O(T^{1/4})\) 仍趋于零。其余计数照旧，全部成功素数带来的分母对数合计至少为 \(K T/\log T\) 的固定正倍数。

