# 正负指数积分的同时短向量与幂次间隔

沿用[两个方向](gamma_laguerre_trace_dual_zh.md)的 \(G_\pm\)。记 \(U_+=\operatorname{Ein}(1),U_-=\operatorname{Ein}(-1)\)。定义
\[
 \mu_\sigma(T)=\min_{(B,D,A)\in\mathbb Z^3\setminus\{0\}}
 \max\left(\frac{|B|}{T},\,T|BG_\sigma-D|,\,
 T|BU_\sigma-e^{-\sigma}D-A|\right),\quad \sigma=\pm1.
\]
这次不加阶乘同余条件。由于
\(BU_\sigma-e^{-\sigma}D-A=B\gamma-A+e^{-\sigma}(BG_\sigma-D)\)，
两个小量与同时逼近 \((G_\sigma,\gamma)\) 的误差在常数因子内等价。

若 \(\gamma=u/v\) 既约，则 \(\mu_\sigma(T)\ll\sqrt v\) 对 \(T\ge\sqrt v\) 成立，取 \(B=vb,\ A=ub\) 并逼近 \(vG_\sigma\) 即可。若 \(\gamma\) 无理，则
\[
 \limsup_{k\to\infty}\frac{\log\max_\sigma\mu_\sigma(2^k)}{k\log 2}
 \ \ge\ \frac1{21}.
\]
否则取 \(0<\alpha<1/21\) 大于该上极限。通过取邻近二的幂，两条最短长度对全部充分大的实 \(T\) 同时为 \(O(T^\alpha)\)。于是可取 \(1\le |B|\ll T^{1+\alpha}\)，使两误差都为 \(O(T^{\alpha-1})\)，两个符号可分别取不同的 \(B\)。从而两对的同时统一指数均至少为 \((1-\alpha)/(1+\alpha)>10/11\)，矛盾。

两种极限行为之间没有中间情形。要从这个判据推出无理性，只需独立得到最短长度的无界性，增长可以任意缓慢。

## 变换辅助量得到更大的间隔

若仅考虑短向量判据，可换成两个辅助量 \(e,e^{-1}\)，令
\[
 \mu_\sigma^*(T)=\min_{(B,D,A)\ne(0,0,0)}
 \max\left(|B|/T,T|Be^\sigma-D|,T|B\gamma-A|\right)
\]
其中仍限整数。若 \(\gamma\) 有理，两者一致有界。若 \(\gamma\) 无理，则至少一个方向的上增长指数为 \(1/9\) 或更大。

事实上同前在收敛分母减一处取高度 \(H\)。若有两式
\(a+b\gamma+ce,\ d+f\gamma+g/e\) 同时小于 \(H^{-w}\)，\(w>5\)，则 \(cg\ne0\)。还必须有 \(bf\ne0\)，否则违反 \(1,e\) 或 \(1,e^{-1}\) 的二元 Shidlovskii 界。消去 \(\gamma\) 得
\[
 af-bd+cf e-bg/e .
\]
由三元 Shidlovskii 界，绝对值至少为 \(c_\epsilon H^{-4-2\epsilon}\)，与 \(O(H^{1-w})\) 矛盾。因此至少一条线性统一指数至多 5，相应同时指数至多 \(4/5\)，从而增长指数至少 \((1-4/5)/(1+4/5)=1/9\)。
