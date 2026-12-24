# 两点差分以后只剩一次系数

取指数导子 \(\partial\)，令 \(f(x)=\partial\log\Gamma(x)\)，并设它满足[单层增长条件](gamma_cm_kubertunsquare_zh.md)。若对所有充分小的正有理数 \(x,y\)，可在
\[
 \log\Gamma(1+x)-\log\Gamma(1+y)
 =-(x-y)\gamma+\sum_{n\ge2}\frac{(-1)^n}{n}(x^n-y^n)\zeta(n)
\]
中逐项作用 \(\partial\)，即右侧导数级数收敛且与左侧导数相等，则
\[
 f(x)=c(1/2-x),\qquad
 \partial\gamma=c,\qquad
 \partial\zeta(2j+1)=0\quad(j\ge1).
\]
这里 \(f\) 的公式仅断言在给定的小区间成立。事实上固定 \(y\) 后可得局部解析性。具体说若 \(x>y>0\) 时导数差级数收敛，其系数乘 \(x^n\) 有界，在较小半径上绝对收敛。由[两次测试](gamma_cm_kubertcommute_zh.md)得到锯齿形式，再比较一次和高次系数即可。反之这些条件也足够。

在[Long 与 Le Blanc 定理 9.2 的假设](gamma_cm_dirichlet_zh.md)下取 \(\partial=\partial_{-1}/2\)，则 \(c=1\) 且所有奇数阶 zeta 值的导数为零。令 \(R(x)=\log\Gamma(1+x)+\gamma x\)。即使不作任何极限交换，仍有
\[
 \partial(R(x)-R(y))=(x-y)(\partial\gamma-1)
\]
对任意 \(0<x,y<1\) 的有理数成立。故只要一个不同的点对满足导数与无穷和相容，就有 \(\partial\gamma=1\)，从而 \(\gamma\notin\operatorname{ecl}(\varnothing)\)。

这也量化了困难。若 \(\gamma\) 指数代数，则每个不同点对在逐项求导后恰丢掉 \(y-x\)。消去共同的半单位跳跃后仍须独立证明一次项的相容。

