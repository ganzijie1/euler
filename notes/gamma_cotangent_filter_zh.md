# Euler 变换筛选素数幂倍数的高阶同余

沿用[有限变换](gamma_cotangent_euler_zh.md)，定义 \(\mathcal E(X^j)=\eta(-j)\)。令 \(P\) 为任意次数至多 \(D<L\) 的整数值多项式。对奇素数幂 \(q=p^a\)，有
\[
 \sum_{\substack{1\le i\le L\\q\mid i}}e_{L,i}P(i)
 \equiv\mathcal E(P(qX))\pmod {p^k},\qquad
 k=\max\{0,\lceil(L-D-q+1)/\varphi(q)\rceil\}.
\]
当 \(a=1\) 时 \(k=\lfloor(L-D-1)/(p-1)\rfloor\)。

## 证明

在 \(R=\mathbb Z_p[z]/(z^q-1)\) 中，\(1+z\) 可逆，因其乘上交错几何和等于 2。用二项式基 \(P(X)=\binom Xd\)，把下式中的 \(z\) 换成 \(z(1+u)\)，取 \(u^d z^0\) 系数，\(z\) 的次数先模 \(q\) 化简。
\[
 \sum_{i=1}^L e_{L,i}z^i=\frac z{1+z}\left(1-\left(\frac{1-z}2\right)^L\right).
\]
主项的 \(z^0\) 分量为 \((1+u)^q/(1+(1+u)^q)\)，由有限几何级数可得。其 \(u^d\) 系数即 \(\mathcal E(\binom{qX}d)\)，由 \(u\) 的形式幂级数展开或先取足够长的有限变换可知。误差属于 \((1-z)^{L-d}R\)。

写 \(y=1-z\)。用 \((1-y)^q=1\) 逐步降次，\(y^q\) 替换为 \(y^j\) 时系数的赋值为 \(a-v_p(j)\)，其中 \(1\le j<q\)。由
\[
 (a-v_p(j))\varphi(q)+j\ge q
\]
可知赋给 \(p\) 权重 \(\varphi(q)\)、\(y\) 权重 1 后总权重不减。最终 \(y\) 的次数至多 \(q-1\)，故有声称的整除性。

[精确检验](../check_gamma_cotangent_filter.py)对 \(L\le56\) 的 9638 组素数及二项式基参数做了验证，其中 6051 组恰好达到该赋值。

## 匹配截断

若 \(L=2D\) 且消去全部对数，令 \(F(T)=\mathcal E(P(TX))\)，则对 \(\sqrt{2D}<p\le D\)
\[
 F(p)\equiv A\pmod {p^{\lfloor(D-1)/(p-1)\rfloor}}.
\]
因为这时对数中没有 \(p^2\) 倍数，应用上式于 \(P-2A\) 即可。这些模数的乘积对数为 \(\tfrac12D\log D+O(D)\)，由 \(\sum_{p\le x}(\log p)/p=\log x+O(1)\) 得到。每个素数对应不同的输入，不能直接将乘积算作单个整数的因子。
