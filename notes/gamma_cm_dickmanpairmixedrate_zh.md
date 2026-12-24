# 混合矩差商的最佳线性尺度

沿用[五阶证书](gamma_cm_dickmanpairmixed_zh.md)的记号。固定 c，令 \(b/d\to\beta>0\)，置 \(r=(\sqrt\beta+\sqrt{\beta+4})/2,\ z=r^2\)。下界与 \(\gamma\) 的距离记为 \(\Delta_d\)，则
\[
 \lim -d^{-1}\log\Delta_d
 =\log z-1/z-\max\{\log\beta,-\log z-z\}.
\]
最佳比例由
\[
 z-1=e^{-z/2},\qquad \beta=(z-1)^2/z
\]
给出，约为 \(0.1544111\)，指数约为 \(1.5818621\)。

## 分子

对 \(w=\log(x/b)\)，前篇的非负余式等于
\[
 F_d(x)=d b^d\int_0^w (e^{w-u}-1)^d(e^u-1)^{d-1}du .
\]
因两组节点 \(0,\ldots,d\) 和 \(0,\ldots,d-1\) 的指数差商分别是 \((e^w-1)^d/d!\) 和 \((e^w-1)^{d-1}/(d-1)!\)，对两式卷积即得。卷积公式可对正 w 作 Laplace 变换，得到两组节点多项式倒数之积，再解析延拓。

两个括号乘积的最大值为 \((\sqrt{x/b}-1)^2\)，在 \(u=w/2\) 达到。故
\[
 F_d(x)\le d|w||x-b|(\sqrt x-\sqrt b)^{2d-2}.
\]
当 \(x=dt,\ t>0,\ t\ne\beta\) 时，在中点附近限制积分，得到 \(d^{-d}F_d(dt)\) 的对数除以 d 趋向 \(2\log|\sqrt t-\sqrt\beta|\)，在避开 0 和 \(\beta\) 的紧集上一致。尺度密度在无穷远可用 \(e^{-x}\) 乘多项式上下控制，在零点 \(|\log x|\) 可积。由此
\[
 \lim d^{-1}\log(d^{-d}E F_d(X))
 =\sup_{t\ge0}(2\log|\sqrt t-\sqrt\beta|-t)
 =\max\{\log\beta,-\log z-z\}.
\]
这里零点下界可先取任意小的正 t，再令 t 下降到零。尾部由上界中指数衰减统一控制。正侧驻点是 \(t=z\)。

## 分母

\(V\) 是 \(\sum_{k<d}(d-k)\binom dk^2 X^k b^{d-k}\) 的期望。括号内的和至多为 \(d(\sqrt X+\sqrt b)^{2d}\)。当 \(X/d\) 在正紧区间上时，只取 \(\binom dk X^{k/2} b^{(d-k)/2}\) 的最大项并平方即得同指数率下界，因为最大项此时不在 k=d。故
\[
 \lim d^{-1}\log(d^{-d}V)
 =\sup_{t\ge0}(2\log(\sqrt t+\sqrt\beta)-t)
 =\log z-1/z .
\]
这里驻点为 \(1/z\)。最终 \(\Delta_d=E F_d/V\)。两个可能的衰减率分别为 \(2\log z+z-1/z\) 和 \(2\log(z/(z-1))-1/z\)，在 \(z>1\) 上分别严格增、减，故交点给出最优值。

