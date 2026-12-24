# 保持正核时可实现的有理区间

令 \(A\) 为[平方根尺度构造](gamma_elliptic_sharp_zh.md)的调和值，\(E=\gamma-A\)。存在绝对常数 \(c>0\)，使 \([A-cE,A+cE]\) 内每个有理数都能由一组有理权重表示，保留前文的总权重、对数条件、全部指定矩、正核与 \(e^{O(s)}\) 的权重上界。还可以只用有理运算给出这样一个区间，其长度与 \(E\) 同阶。

## 加入一个节点

记 \(I=\{k_0,\ldots,k_m\},\ J=I\cup\{m\}\)，注意最小的原节点 \(k_m\sim400m\)。取
\[
 b_i=\frac{i^{2m}}{\prod_{j\in J\setminus\{i\}}(i^2-j^2)},\qquad
 v=\sum_{i\in J} b_i(e_i-e_{2i}).
\]
插值给出全部齐次条件。对原节点有 \(|b_i|=|l_j(0)|/(i^2-m^2)\)，其中 \(k_j=i\)，新增节点则有 \(|b_m|\le m^{-2}\)。因此 \(\ell m^2\|v\|_1\le e^{O(s)}\)。

写 \(R(t)=t^{2m}/\prod_{i\in I}(i^2+t^2)\)，部分分式给出
\[
 K_v(t)=\frac{R(t)}{m^2+t^2}
 \left(1-4\prod_{j\in J}\frac{j^2+t^2}{4j^2+t^2}\right).
\]
原核由[倍增正性](gamma_cm_pair_zh.md)满足
\[
 K(t)\ge \ell R(t)\left(1-\prod_{j\in I}\frac{j^2+t^2}{4j^2+t^2}\right)
 \ge \ell R(t)\frac{3n^2}{4n^2+t^2}.
\]
于是 \(\ell m^2|K_v|\le4 K\)。取 \(|z|\le\ell m^2/8\)，则 \(K+zK_v\ge K/2\)。

## 区间长度

写 \(d\mu=2t\,dt/(e^{2\pi t}-1)\)。对任意固定 \(C>0\)，在 \(t\le Cm\) 上有
\[
 K_v(t)\gg_C R(t)/m^2,\qquad K(t)\ll_C\ell R(t)
\]
对充分大 \(m\) 成立。第一式由于原节点都大于 \(300m\)，乘积一致指数小，第二式由前文上界得到。取足够大的固定 \(C\)，则
\[
 \int_{Cm}^\infty K\,d\mu\le e^{O(s)-2\pi Cm}O(Cm+1)=o(E),
\]
因为 \(E\ge e^{-O(m)}\)，且 \(s=o(m)\)。尾部的 \(K_v\) 用全局比较控制。因此
\[
 -\sum_i v_i h_i=\int K_v\,d\mu\asymp E/(\ell m^2).
\]
取有理 \(z\) 即得结论。特别地，在两个有理端点之间选择分母为二次幂的数，能使最终分母不超过区间长度倒数的两倍。因而能保证分母与误差之积有界。要由此推出无理性，还需要该乘积沿某个子列趋于零。
