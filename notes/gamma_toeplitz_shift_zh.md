# 一次 Gamma 平移给出的比较反例

取奇数 \(q\)，沿用[阈值的取样点](gamma_toeplitz_zh.md) \(r_j=(q+j)/(2q)\)。令
\[
 J_q=2q\log 2-4q\sum_{j=1}^{q-1}(-1)^j\log r_j .
\]
每个 \(\log r_j\) 都是 \(\log\Gamma(1+r_j)-\log\Gamma(r_j)\)。在 \(q=p^h\) 时也等于对应的局部函数差经替换对数后的实端表达式。由于符号和为零，也可将 \(r_j\) 换成 \(1+j/q\)。

## 实端

取 \(a=e^{-t/q}\)，则
\(\sum_{j=1}^{q-1}(-1)^ja^j=(e^{-t}-a)/(1+a)\)。
由对数积分式得
\[
 J_q=\int_0^\infty(e^{-t}+e^{-2t})
 \frac{2q}{t}\tanh\!\left(\frac{t}{2q}\right)dt
 \longrightarrow\frac32 .
\]
用[相同的外推系数](gamma_toeplitz_accel_zh.md)，把 3 换为任意固定奇素数 \(p\)。有
\[
 \frac32-\sum_j c_j J_{q_j}
 =\int_0^\infty(e^{-t}+e^{-2t})\sum_{h\ge0}
 \frac8{d_h^2}\prod_{j=0}^n\frac{t^2x_j}{d_h^2+t^2 x_j}\,dt .
\]
因此清分母后该正误差依然是 \(\exp(-4n^2\log p+O_p(n\log n))\)。

## 局部端

取 Iwasawa 对数。对 \(p\) 为奇素数，任一非零有理数的对数都在 \(p\mathbb Z_p\)。因此
\[
 J_{p^h,p}\in p^{h+1}\mathbb Z_p,\qquad
 \sum_j c_j J_{q_j,p}\in p^{2n+2}\mathbb Z_p.
\]
它与[唯一连续局部函数](gamma_toeplitz_local_zh.md)的递推公式完全相容。故 \(2J_q\) 在实端趋于 3，在局部端趋于零。对 \(p\ge5\)，即使只传递模 \(p\) 的有理关系也失败。

对原问题，若 \(\gamma=a/b\)，则 \(3b\beta_q-2aJ_q\) 在实端趋于零，在局部端却趋于 \(3b B_p^*\)。上述反例中 Gamma 权重完全消去，而这组新组合仍有权重。需要能利用该方向的额外论证。
