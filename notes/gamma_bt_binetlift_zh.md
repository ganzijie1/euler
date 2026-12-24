# 上界分母的第二位同余

沿用[素数处的跃升](gamma_bt_binetprime_zh.md)，取 \(p=2n+1\ge5\)，\(P(y)=1-6y+y^2\)。令 \(V_p(z)\) 为偶级数，满足
\[
 (D^2-16)V_p=\frac{1}{\operatorname{arctanh}^2 z}
 -\frac1{z^2}+z^2+24\frac{1+z^2}{1-z^2},
\quad D=(1-z^2)\frac{d}{dz}.
\]
其常数项指定为
\[
 V_p(0)=q_n^\circ-24 b_{n-1}+12 b_{n-2}-1,\quad
 q_n^\circ=[z^{2n}]\left(\sum_{i=0}^{n-1}\frac{z^{2i}}{2i+1}\right)^{-1}.
\]
写 \(V_p(z)=V_p^*(z^2)\)。则
\[
 \frac{B_n}{p^2 A_n}\equiv
 (-1)^n[y^{n-1}]\left(\frac1{(1+y)P(y)}
 +p\frac{(1+y)V_p^*(-y)}{P(y)^2}\right)\pmod{p^2}.
\]
当 \(n\) 偶时，这个量为零模 \(p^2\) 当且仅当 \(v_p(R_n)\le-4\)。此时改变 \(V_p(0)\) 为任意 \(p\) 整常数都不影响判定，因为齐次偶解给出的附加项是第一项的 \(p\) 倍乘一个 \(p\) 整常数，第一项取系数后模 \(p\) 为零。

## 推导

在 \(0\le s<n\) 上令 \(W(z)=\sum p^2 b_{n+s} z^{2s}\)。置 \(f(z)=\cosh(4\operatorname{arctanh}z)\)。有
\[
 W(z)\equiv-f(z)+pV_p(z)\pmod{p^2,z^{2n}}.
\]
常数项由 \(q_n=q_n^\circ-1/p\) 及原递推直接得到。对更高项，令 \(H=1/z-z\)，则 \(D(z^p W)=z^p(D+pH)W\)。在原右端 \(p^2(z+z^{-1}-1/\operatorname{arctanh}z)\) 中，所需高次项来自把 \(\operatorname{arctanh}z\) 中的 \(z^p/p\) 提取一次。取两次最早到 \(z^{2p-3}\)，超过递推需要的最高次 \(2p-5\)。所以除以 \(z^p\) 后从零次到 \(p-5\) 次的右端为 \(p/\operatorname{arctanh}^2 z\bmod p^2\)。低于 \(z^p\) 的原左端系数在乘 \(p^2\) 后均不贡献。代入前篇的 \(W\equiv-f\bmod p\)，利用
\[
 (DH)f+2H Df=z^2-z^{-2}+24(1+z^2)/(1-z^2)
\]
即得所述方程和同余。这里 \(V_p\) 只取到 \(p-3\) 次，所需除数均是 \(p\) 单位。

前篇的反转矩阵在模 \(p^2\) 下仍是下三角 Toeplitz 矩阵，因为低于第 \(n\) 阶的有理矩在 \(p\) 处整。将 \(W\) 代入相同的二项变换、取倒数并换元即得结论。

[直接有理检验](verify_gamma_bt_binetprime.py)检查了 \(5\le p\le509\) 的第一位，且对 \(p<74\) 与原行列式相比较。[第二位检验](verify_gamma_bt_binetlift.py)对 \(5\le p<130\) 比较了两种求逆，并扫描了 \(p\le10000,\ p\equiv1\bmod4\) 的素数，未见指数达到 4。此有限结果不排除更大的例外。
