# 相邻两阶的积分抵消与精确渐近

令 \(h/p\to\alpha\in(0,1/2)\)，采用[相邻列](gamma_jacobi_primeframe_zh.md)，记 \(E_J\) 为单列的 \(S\gamma-A+L\)。则
\[
 \sum_{J=h+1}^{p-h}|E_J|
 \sim \frac{2}{\alpha(1-\alpha)(1-2\alpha)}
 \frac{1}{p^2\log^3 p\binom ph}.
\]
所以[同余判据](gamma_jacobi_primeshort_zh.md)中允许
\(K=o(p^2\log^3p\binom ph)\)。事实上只需左端乘以 \(K\) 趋零。

## 相邻阶合并

设 \(F(y)=y\omega_p(y)\)，其中 \(\omega_p\) 来自[积分公式](gamma_jacobi_log_zh.md)。按 \(J\) 与 \(J-1\) 的系数组合后，被积函数除去符号为
\(-F(y)(y^{J-1}(1-y)^{p+1-J})'\)。分部积分，端点项为零。令
\[
 t=(1-v)(1-y)/y,\qquad g(x)=\frac{2x}{(\pi^2+x^2)^2}.
\]
由 \(F'(y)=\int_0^1 v^p g(\log t)\,dv/(y(1-y))\)，得
\[
 (-1)^J E_J
 =\frac{p}{(p+1)J(J-1)\binom pJ}\,\mathbb E[g(\log t)] .
\]
这里 \(v,y\) 相互独立，分别服从 \({\rm Beta}(p+1,1)\) 与 \({\rm Beta}(J-1,p-J+1)\)。求导在每个内闭区间上由有界性成立，两重积分绝对收敛。

## 统一控制与求和

除概率 \(O(1/p)\) 的事件外，\(y\in[\alpha/2,1-\alpha/2]\)，由均值和方差可得。另有
\[
 e^{-\sqrt{\log p}}/p\le1-v\le e^{\sqrt{\log p}}/p
\]
除概率 \(O(e^{-\sqrt{\log p}})\) 的事件外成立，由分布函数 \(v^{p+1}\) 得到。故在好事件上 \(\log t=-\log p+O(\sqrt{\log p})\)，坏事件上 \(g\) 有界，得一致渐近 \(\mathbb E[g(\log t)]\sim-2/\log^3p\)。

乘以 \(p^2\log^3p\binom ph\) 后从左端 \(J=h+1+j\) 取定 \(j\ge0\)，极限为 \(2r^{1+j}/\alpha^2\)，其中 \(r=\alpha/(1-\alpha)\)。从右端 \(J=p-h-j\) 得 \(2r^j/(1-\alpha)^2\)。两侧直至距中心固定比例处均有几何级数控制，中间段因二项式系数指数增大而贡献趋零。两级数求和即得首式。

## 有限参数的界

由 \(\|g\|_\infty=9/(8\sqrt3\pi^3)\)，对任意 \(2\le h<p/2\) 均有
\[
 |S\gamma-A|\le
 K\frac{9p}{8\sqrt3\pi^3(p+1)}
 \sum_{J=h+1}^{p-h}\frac1{J(J-1)\binom pJ}
\]
条件是精确消去对数。此式无渐近余项。
