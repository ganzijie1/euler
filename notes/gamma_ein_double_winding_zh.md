# 两个绕数在任意多个有限端点上的共同常值

取互不相同的正代数数 \(a_1,\ldots,a_m\)。令
\[
 X_j=e^{a_j},\qquad Y_j=X_j\operatorname{Ein}(a_j),\qquad
 \mathcal K=\overline{\mathbb Q}(X_1,\ldots,X_m,Y_1,\ldots,Y_m).
\]
记 \(\Phi_k\) 为[绕数变换](gamma_ein_winding_zh.md)。若某个 \(R\in\mathcal K\) 在两个不同整数 \(k,l\) 下的像均为常值亚纯函数，则 \(R\in\overline{\mathbb Q}\)。此结论不要求 Schanuel 猜想。

## 端点坐标

取所有 \(a_j\) 生成的加法群的一组整数基 \(\beta_s\)，因而 \(X_j\) 是 \(Z_s=e^{\beta_s}\) 的 Laurent 单项式，反过来 \(Z_s\) 也由 \(X_j\) 的 Laurent 单项式给出。[取值独立性](gamma_ein_value_orbit_zh.md)给出各 \(Z_s,Y_j\) 在代数数上代数独立。因此在实际取值点成立的这些独立变量上的代数系数有理等式都是函数恒等式。

取 \(t=z-1\)，沿 \(\Phi_k\) 的曲线各坐标变为
\[
 Z_s(t)=Z_s e^{\beta_s t},\qquad
 Y_j^{(k)}(t)=Y_j+(\gamma+\log a_j+2\pi i k)X_j(e^{a_jt}-1).
\]
由 \(\operatorname{Ein}(a_jx)=\gamma+\log a_j+\log x+E_1(a_jx)\) 得到上式。两条曲线具有相同的 \(Z(t)\)，其 \(Y\) 坐标之差为
\[
 2\pi i(k-l)\big(X_j(t)-X_j(0)\big)_{j=1}^m.
\]

## 从一条平移推出全部方向

记
\[
 D_r=\sum_{j=1}^m a_j^r X_j\partial_{Y_j}.
\]
归纳证明 \(D_r R=0\) 是有理函数恒等式，对 \(1\le r\le m\) 成立。设对 \(1\le h<r\) 已成立。固定 \(Z\) 时 \(R\) 对这些方向的任意平移不变，因为沿相应直线的导数恒为零。在 \(Z(t)\) 处将两条曲线的差写成
\[
 X_j(t)-X_j(0)=X_j(t)\sum_{h\ge1}\frac{(-1)^{h+1} a_j^h t^h}{h!}.
\]
由已知平移不变性，前 \(r-1\) 项可精确删去。两条曲线上 \(R\) 都恒等于原值，剩余差的 \(t^r\) 项因此为
\[
 2\pi i(k-l)\frac{(-1)^{r+1}}{r!}(D_r R)(Z,Y)=0 .
\]
代数独立性将它提升为有理函数恒等式，归纳完成。此处只有在实际点计算完差值后才使用独立性，故无须对 \(\gamma,\log a_j\) 加任何独立性假设。

Vandermonde 行列式非零，故全部 \(\partial_{Y_j}R=0\)。于是 \(R\) 只依赖 \(Z_s\)。因 \(\beta_s\) 有理线性无关，指数曲线 \(t\mapsto(Z_s e^{\beta_s t})_s\) 在复环面中 Zariski 稠密（不同频率的指数函数线性无关）。故 \(R\) 是常数。

## 对实系数的推论

若使用实代数系数，任一非零绕数的常值条件已足够，因为沿实 \(t\) 取共轭将绕数 \(k\) 换为 \(-k\)。于是所有非零绕数的判据在这个多参数域上自动成立。要由[零绕数的判据](gamma_ein_fixedfield_zh.md)证明无理性，还需要独立控制零绕数本身。
