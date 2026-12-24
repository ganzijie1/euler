# 中心下标的定量分母下界

沿用[中心下标](gamma_quantum_centers_zh.md)中的记号。固定 \(0<\eta<1/2\)，对密度一的 k 有
\[
 \log\operatorname{den}B(p^k)\gg_{p,\eta} k^{3/2-\eta}/\log k .
\]
以下取 \(K/2<k\le K,\ T=K^{1/2-\eta}\)，辅助素数集合为 \(\mathcal L=[T,2T]\cap\mathbb P\)，大小记为 m。

## 控制 Q 的大赋值

对每个 \(\ell\in\mathcal L\)，在 \(a+\ell\mathbb Z_\ell,\ 0\le a<\ell\) 上写
\(Q(a+\ell t)=\sum_j c_j t^j\)。由连续 pl 个因子中至少 \(\lfloor pl/\ell\rfloor\) 个被 \(\ell\) 整除，且每个 t 都带一个 \(\ell\)，得
\[
 v_\ell(c_j)\ge\inf_{l\ge0}
 \big(\max(j,2\lfloor pl/\ell\rfloor)-2l/(\ell-1)\big)
 \ge j/2-2.
\]
最后一步用 \(\ell\) 充分大及 \(p\ge3\)。常数项是正整数 \(Q(a)\le (1+a)(a!)^2\)，赋值至多 \(3\ell\)。

若有 \(D=\lceil10\ell\rceil\) 个不同 k 使 \(p^k\equiv a\bmod\ell\) 且 \(v_\ell(Q(p^k))\ge K\log p/(10\log(2T))\)，则取 \(t_i=(p^{k_i}-a)/\ell\)。各差的赋值至多
\[
 v_\ell(p^{\ell-1}-1)+\log_\ell K\ll_{p,\eta}\ell/\log\ell,
\]
由乘法阶及奇素数的提升公式得到。故通过这些节点的插值多项式在零点的赋值至少为
\(K\log p/(10\log(2T))-O_{p,\eta}(\ell^2/\log\ell)>3\ell\)。

另一方面，对 \(t^j\) 插值等于模首一多项式 \(\prod_i(t-t_i)\) 取余，余式系数均为 \(\ell\) 整数。故插值在零点的误差赋值至少 \(D/2-2>3\ell\)。矛盾。于是每个 \(\ell\) 最多有 \(O(T^2)=o(K)\) 个坏 k，换成 \(p^{k+1}\) 也一样。且 \(GQ\) 的赋值一致有下界 \(-O(1)\)，由[固定素数的展开](gamma_quantum_centers_zh.md)对导数多扣一次 \(\ell\)，对 \(H_l\) 再扣 \(\lfloor\log_\ell l\rfloor\) 即得。因此在其余点，\(s=\lfloor(k+1)\log_\ell p\rfloor\) 满足 \(\ell^s G(p^k),\ell^s G(p^{k+1})\) 均消失模 \(\ell\)。

## 让最高位落在短范围

写 \(\alpha_\ell=\log p/\log\ell\)。对每个固定正整数 h，
\[
 \frac1K\sum_{K/2<k\le K}
 \left|\frac1m\sum_{\ell\in\mathcal L}
   e^{2\pi i h(k+1)\alpha_\ell}\right|^2
 \ll_{p,h}\frac1m+\frac{T\log^3 T}{Km}=o(1).
\]
确实两频率之差至少为 \(c_p|\ell-\ell'|/(T\log^2 T)\)，且乘固定 h 后绝对值小于一半。展开平方再对 k 求几何级数即可。因此除 \(o(K)\) 个 k 外，至少 \(m/10\) 个素数满足
\(0\le\{(k+1)\alpha_\ell\}<1/4\)。这里用一个支撑在该区间内、积分大于 \(1/8\)、值在零与一之间的连续周期函数，取固定精度三角多项式逼近并用上面的二次矩。

## 扣除调和数的零点

除了 \(o(m)\) 个素数，所有 \(1\le h\le T^{1/3}\) 均有
\(\|h\alpha_\ell\|_{\mathbb R/\mathbb Z}\ge T^{-1}\)。
事实上每个 h 至多需考虑 \(O_p(1+h/\log^2 T)\) 个邻近整数，按导数界每个整数至多排除 \(O_p(1+\log^2 T/h)\) 个候选 \(\ell\)。求和为 \(o(T/\log T)\)。

对其余各素数，由 Erdős–Turán 不等式和几何级数，k 区间内小数部分的星差异至多
\(O(T^{-1/3}+T\log T/K)\)。在上一节指定的范围内，\(1\le b=\lfloor\ell^{\{(k+1)\alpha_\ell\}}\rfloor\le(2T)^{1/4}\)。由[调和数最高层的零点计数](gamma_quantum_centers_zh.md)，对应坏 b 的区间总长度为 \(O_p(1/\log T)\)。将每段的差异误差相加也为 \(o(1)\)，故坏 k 的比例一致趋于零。

综合这些估计，坏配对数为 \(o(Km)\)。除 \(o(K)\) 个 k 外，至少 \(m/20\) 个素数满足 \(v_\ell(B(p^k))=-s\)，每个贡献 \(\gg_p K\) 的分母对数。由素数定理，得到下界。
