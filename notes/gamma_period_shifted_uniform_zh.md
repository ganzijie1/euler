# 调和移位整数基中随分母一致的逼近

沿用[首个不整阶](gamma_laplace_integer_order_zh.md)，\(a,b\) 互素，\(b>0,\ q=a/b,\ \delta=|a-b\gamma|\)。本节推导绝对常数 \(c,C>0\) 给出的
\[
 D_N(a,b)\le (1+C/N)\delta+C/(bN^2)+C b e^{-cN}.
\]
它容许 \(a,b\) 随次数改变，不要求 \(q=\gamma\)。以下论证待独立复核。

## 逐项吸收有理余量

写 \(J=\lfloor N/2\rfloor,\ K=\lfloor N/10000\rfloor,\ y=1-z\)。在拉普拉斯变换端取
\[
 B=z^J\sum_{k<K}b_k y^k,\quad C_0=z^J\sum_{k<K}c_k y^k ,
\]
其中 \(b_0=b,c_0=a,\ b_1=0,c_1=b\)。对 \(2\le k<K\) 置 \(M_k=\lfloor N/(1000k)\rfloor\)，令
\[
 T_k(z)=\left(\frac{1-z^{M_k}}{M_k}\right)^k.
\]
该项从 \(y^k\) 开始，首项系数一。逐次选择 \(|b_k|\le b/2\) 及整数 \(c_k\)，使
\[
 z^{-J}(C_0+(\log z-q)B)\equiv
 \sum_{2\le k<K}\eta_k T_k(z)\pmod{y^K},
 \qquad |\eta_k|\le1/(2b).
\]
事实上，扣除已定的右边各项，左边下一项的可调部分是 \(c_k-qb_k\)，恰遍历 \(b^{-1}\mathbb Z\)。

## 截断与取整的代价

记 \(\|\cdot\|\) 为去掉公共拉普拉斯因子 \(z\) 后逆变换在实轴的绝对值积分。则
\(\|z^J y^k\|\le\binom{J+k}k^{-1/2}\le(k/J)^{k/2}\)，而
\(\|z^JT_k\|\le(2/M_k)^k\)。故完整右端的范数是 \(O(1/(bN^2))\)。对数由 \(-\sum_{l\ge1}y^l/l\) 展开，截断 \(y^k\log z\) 至 \(K-1\) 次的余项是
\[
 -y^K\int_0^1\frac{v^{K-k-1}}{1-vy}dv .
\]
乘 \(z^J\) 后由 \(z/(1-vy)\) 是概率测度的拉普拉斯变换，全部对数尾部代价为 \(O(b e^{-cN})\)。

还需估计 \(T_k\) 在 \(y\) 下被截掉的项。其 \(z\) 次数至多 \(N/1000\)，系数绝对值和至多 1。故 \(l\ge K\) 次项乘 \(z^J\) 后代价至多
\[
 \binom{\lfloor N/1000\rfloor}l(l/J)^{l/2}
 \le (eN/(1000\sqrt{Jl}))^l\le (1/2)^l.
\]
最后把 \(q\) 换回 \(\gamma\)，新增范数至多 \((\delta/b)\|B\|\le\delta(1+O(1/N))\)，用到 \(b_1=0\)。即得所述上界。
