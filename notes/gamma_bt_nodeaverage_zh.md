# 用二项式平均加强节点误差

设 \(f_n\) 比每个负幂都小，Newton 增量满足 \(|c_k|\le e^{-\lambda k+o(k)}\)，其中 \(b=\pi+\arctan b,\ \lambda=\log(1+b^2)\)。则
\[
 \limsup_{n\to\infty} n^{-1}\log|f_n|\le -2\pi-0.9 .
\]
从而[节点唯一性](gamma_bt_noderigidity_zh.md)适用于分母增长指数至多 7 的节点差。

## 截断平均的积分式

置 \(y=n^{-2},\ M=\lfloor(\pi-0.6)n\rfloor\)。对[可变截断](gamma_bt_nodeexponent_zh.md)中的阶数取 \(M+j\)，权重为 \(4^{-n}\binom{2n}{j}\)，其中 \(0\le j\le2n\)。对充分大的 \(n\)，所有阶数均大于 \(n\)。因此
\[
 f_n=\sum_{k\ge n}\frac{c_k}{2\pi i}\oint_{|z|=(b/k)^2}
 \frac{P_k(z)}{z-y}(y/z)^M\left(\frac{1+y/z}{2}\right)^{2n} dz .
\]
事实上 \(P_k(y)=0\)，商是多项式，故各圆半径任意。在半径小于 \(y\) 时展开 \(1/(z-y)\)，直接得到各低次截断和的负值。系数恒等式只使用有限多个阶数，且逐阶绝对收敛。

## 对圆周方向的估计

记 \(t=k/(bn),\ z=(b/k)^2 e^{i\theta},\ w=(1+\cos\theta)/2\)，并令 \(I(t)=t-1-\log t\)。对 \(u\ge0\) 有
\[
 |1-u e^{i\theta}|\le (1+u)\exp(-2uw/(1+u)^2).
\]
商 \(P_k(z)/(z-y)\) 正好删去第 \(n\) 个因子再乘 \(-n^2\)。令 \(u_j=(bj/k)^2\)。由有界变差函数的求和估计，
\[
 \sum_{j\le k,j\ne n}\frac{2u_j}{(1+u_j)^2}
 =\frac{k}{b}\left(\arctan b-\frac{b}{1+b^2}\right)+O(1)
 \ge nt-O(1).
\]
最后一步利用 \(b>4\)，故 \(\arctan b-b/(1+b^2)>1\)。由前篇对负实轴乘积的估计和
\[
 |(1+y/z)/2|^2=t^2(w+\sinh^2(\log t)),
\]
在任意紧区间 \(0<t_0\le t\le t_1\) 上，第 \(k\) 项绝对值至多
\[
 \exp\{n[-2\pi+E(t,w)]+o(n)\},
\quad E=-2\pi I(t)+0.8\log t-tw+\log(w+\sinh^2(\log t)).
\]
误差一致。对 \(t\) 很大，可直接用 \(|c_k|\ll e^{(-\lambda+1/b)k}\) 和 \(w+\sinh^2(\log t)\le t^2\)，得到至多常数倍 \(n^2\exp(n[-(2\pi-1)t+(2\pi+2.8)\log t])\)，故远尾可几何求和。

## 一个显式上界

当 \(1/2\le t\le2\)，由 \(\log X\le X-1\)，得
\[
 E\le -1-2\pi I(t)+0.8\log t+(1-t)w+\sinh^2(\log t).
\]
因为 \(I(t)\ge (t-1)^2/(2\max(1,t))\)，最后一项在 \(t\le1\) 时至多 \(4.5 I(t)\)，在 \(t\ge1\) 时至多 \(2.25 I(t)\)。

* 若 \(t\le1\)，则 \(E\le-1-(2\pi-4.5+0.8)I(t)+0.2(1-t)\le-0.99\)，利用 \(I(t)\ge(1-t)^2/2\)。
* 若 \(t\ge1\)，令 \(v=\log t\)，则 \(I(t)\ge v^2/2\)，故 \(E\le-1-2v^2+0.8v\le-0.92\)。

若 \(t\) 在该区间之外，用 \(\cosh(\log t)\le(5/8)\max(t,1/t)\) 得
\[
 E\le -2\pi I(t)+0.8\log t+2|\log t|+2\log(5/8).
\]
在左侧递增，右侧递减，两个端点的值均小于 \(-0.9\)。合并即得结论。这个估计只处理两列具有相同全阶展开的情形。
