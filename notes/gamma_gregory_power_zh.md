# Gregory 原函数的分数幂代换与有理参数

记 \(s=1-z,\ L=-\log s,\ f_c(z)=1-s^c\)，令
\[
 Z_{c,r}(z)=r+s^{1-c}\big(V(f_c(z))-r\big),\qquad 0<c<1.
\]
这是把[分数幂作用](gamma_gregory_penciltwist_zh.md)应用到原函数并固定常数项所得的族。对固定 r，它满足乘法半群律。由 \(V'=1/z-1/L\) 得
\[
 Z'_{c,r}=\frac{c-1}{s}(Z_{c,r}-r)+\frac c{1-s^c}-\frac1L .
\]
因此最后一个对数项与 c 无关。若 r 为有理数且 c 为有理数，全部 Taylor 系数有理。

## 实处的正性

由[一次矩测度](gamma_gregory_squarecone_zh.md)，用 \(y=t/(1-t)\) 推前 \(d\nu/(1-t)^2\) 得概率测度 \(\lambda\)。于是
\[
 Z_{c,\gamma}(z)=\gamma-\int_0^\infty\frac{s}{1+y s^c}d\lambda(y).
\]
固定 \(y>0\)，函数 \(s/(1+y s^c)\) 在上半平面有正虚部，因分母的辐角在 0 与 \(c\arg s\) 之间。对变量 z，减去该函数所得函数也在上半平面有正虚部。更直接地，令
\[
 K_y(z)=\frac1{1+y}-\frac{s}{1+y s^c}.
\]
则 \(K_y(1/w)\) 在割线外解析，无穷远消失，在 0 至多为 \(|w|^{c-1}\) 量级，在 1 有界。由 Cauchy 公式和边界虚部得
\[
 K_y(z)=z\int_0^1\frac{k_y(t)}{1-tz}\,dt,\quad
 k_y(t)=\frac{\sin(\pi c)}{\pi}
 \frac{y v^{1+c}}{|1+y v^c e^{i\pi c}|^2},\qquad v=(1-t)/t.
\]
这里 \(\int(1+y)^{-1}d\lambda=\gamma\)，故对 y 积分得到 \(Z_{c,\gamma}\) 的正矩表示。沿实轴从左侧趋近 1，\(Z_{c,\gamma}(1)=\gamma\)，且由差商和支配收敛，\(Z'_{c,\gamma}(1)=1\)。

## 端点判据

有恒等式
\[
 Z_{c,r}=Z_{c,\gamma}+(r-\gamma)(1-s^{1-c}).
\]
因此 \(Z_{c,r}\) 的所有正次 Taylor 系数非负当且仅当 \(r\ge\gamma\)。正向必要性由 \(r<\gamma\) 时其导数沿实轴趋向负无穷得到，充分性由正矩表示与二项展开得到。其导数在 1 有限当且仅当 \(r=\gamma\)。若 \(\gamma\) 有理，整个有理 c 族均同时满足正性和端点导数条件。该微分方程本身在每个 r 上成立。
