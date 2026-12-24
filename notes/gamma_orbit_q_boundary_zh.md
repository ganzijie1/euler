# 参数趋于 1 时的常数项

将[等比级数](gamma_orbit_integer_q_zh.md)延拓到实数 \(q>1\)，令 \(t=\log q\)，取 \(z=q-1\)。则
\[
 2S_q(q-1)+\log(t/4)=\gamma+O(\sqrt t).
\]

## 高斯权重

令 \(g(x)=\log(\sinh(x/2)/(x/2))\)。由幂级数比较，\(0\le g(x)\le x^2/24\)，且 \(g\) 在正半轴递增。逐项写成
\[
 S_q(q-1)=\sum_{h\ge1}\frac1h
 \exp\left(-th(h-1)/4-\sum_{i=1}^h(g(it)-g(t))\right).
\]
对 \(h\ge2\)，用均值定理将系数换为 \(e^{-th^2/4}/h\)，总误差至多
\[
 C\sum_{h\ge2}e^{-th^2/8}(t+t^2h^2)=O(\sqrt t).
\]
首项只差 \(O(t)\)。

## 常数的计算

置 \(a=\sqrt t/2\)，则
\[
 \sum_{h\ge1}\frac{e^{-(ah)^2}}h
 =H_{\lfloor1/a\rfloor}
 +\int_0^\infty\frac{e^{-x^2}-{\bf1}_{x\le1}}x\,dx+O(a).
\]
因为积分函数在两段上导数绝对可积，且只有一个有限跳跃，步长为 \(a\) 的求和误差为 \(O(a)\)。积分经 \(u=x^2\) 代换为 \(-\gamma/2\)，可由 \(\Gamma(s)-1/s\) 在 \(s\to0^+\) 的极限得到。因此和等于 \(-\log a+\gamma/2+O(a)\)，即证。

上式使用 \(q\downarrow1\)，此前的分母论证要求 \(q\) 是至少为 2 的整数。这两个范围无交集。即使逐点无理性可以扩大到全部有理 \(q>1\)，仍需控制减去对数项后的极限。
