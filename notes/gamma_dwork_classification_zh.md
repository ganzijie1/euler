# Gamma 商负整数样本的连续性分类

固定奇素数 \(p\ge5\)。令
\[
 R(s)=a^s\prod_{u\ge1}\Gamma(1+us)^{c_u},\qquad
 \sum c_u=0,\qquad d=-\sum u c_u
\]
其中 \(a\in\mathbb Q^\times\)，负基数可任取复对数分支，\(c_u\) 为有限支撑整数。以下三个条件等价。

1. \(R(-m)\) 在 \(m\to0\) 的 \(p\) 进拓扑下趋于 1。
2. \(R(-m)\) 能从非负整数 \(m\) 延拓为 \(\mathbb Z_p\) 上的局部解析函数。
3. 对每个 \(p\nmid t\) 有 \(\sum_{j\ge0} c_{p^jt}=0\)。定义有限支撑整数 \(b_u\) 使
\[
 R(s)=a^s\prod_u\left(\Gamma(1+us)/\Gamma(1+pus)\right)^{b_u}.
\]
则 \(B=\sum u b_u=d/(p-1)\)，且 \(a/(-p)^B\in1+p\mathbb Z_p\)。

## 必要性

按[负整数样本赋值](gamma_dwork_interpolation_zh.md)对任意固定正整数 \(n\) 用 \(m=np^k\)，得 \(v_p(a)=d/(p-1)\)，且
\[
 \sum_{p\nmid t} C_t\,s_p(tn)=0,\qquad C_t=\sum_{j\ge0}c_{p^jt}.
\]
若某 \(C_t\ne0\)，取最大的这类下标 \(t_0\)。在 \(n\) 与 \(n-1\) 处作差，利用
\[
 s_p(tn)-s_p(t(n-1))=t-(p-1)\sum_{i=1}^t v_p(t(n-1)+i).
\]
取正整数 \(n\) 使 \(n-1\) 在 \(p\) 进意义下趋于 \(-1/t_0\)，并避开等号。则仅 \(t=t_0,i=1\) 的赋值无界，得到矛盾。故全部 \(C_t=0\)，取 \(b_{p^jt}=\sum_{i=0}^j c_{p^it}\) 即得分解。
## 单位因子和唯一延拓

置 \(\varepsilon=a/(-p)^B\)。由 Morita 定义，恰有
\[
 R(-m)=\varepsilon^{-m}\prod_{u}\Gamma_p(pum)^{b_u}.
\]
因为 \(p\) 为奇素数，\(\Gamma_p(pum)=(-1)^{um}(pum)!/(p^{um}(um)!)\)。取 \(m=p^k\)，每个 Gamma 因子趋于 1，故单位 \(\varepsilon\equiv1\bmod p\)。反过来满足这些条件时，唯一的插值以 \(s=-m\) 为变量写作
\[
 R_p(s)=\varepsilon^s\prod_u\Gamma_p(-pu s)^{b_u}.
\]
由 [Morita Gamma 在零点附近的解析性](https://arxiv.org/pdf/1006.0382) 和单位的二项式展开得所需解析性。

因此两侧的一阶导数服从
\[
 R'(0)=d\gamma+\log a,\qquad R_p'(0)=-pB\,\Gamma_p'(0)+\log_p\varepsilon.
\]
特别地，实部若含非零的 \(\gamma\) 系数，必含 \(B\log p\) 项。即使允许对此类导数作有理线性组合，若对数项的实部抵消，则 \(\gamma\) 的系数也被消去。事实上清分母后对正有理数的乘法等式取 \(v_p\) 即可。

