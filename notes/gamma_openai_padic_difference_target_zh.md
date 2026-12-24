# (p)-进局部参数的一个可检验识别目标

## 已有的超越性输入

Bharadwaj 的论文 *On (p)-adic Euler constants* 证明了如下事实。若 (F>1) 不是 (p) 的幂，则集合

\[
\{\gamma_p\}\cup
\{\gamma_p(a,F):1\leq a\leq F, (a,F)=1\}
\]

中至多有一个元素是代数的。其证明还给出更直接的差值结论。若剩余类 ([b]) 不等于 ([-a])，则

\[
\gamma_p(a,F)-\gamma_p(b,F)
\]

是超越的。原因是取周期函数

\[
f(n)=1_{n\equiv \pm a\pmod F}-1_{n\equiv \pm b\pmod F}
\]

后，论文把对应的 (p)-进 (L)-值写成

\[
\overline L_p(1,f)=2(\gamma_p(a,F)-\gamma_p(b,F)),
\]

并用 Brumer 型 (p)-进对数线性形式定理证明它超越。原文的 Theorem 3 及其证明见
[Bharadwaj, pp. 297--300](https://cmjpapers.math.cas.cz/full/71/1/cmj71_1_14.pdf#page=16)。

例如 (p=3,F=5,a=1,b=2) 满足 (F) 不是 (p) 的幂，且 (2\not\equiv-1\pmod5)，所以

\[
\gamma_3(1,5)-\gamma_3(2,5)
\]

是 (3)-进超越数。

## 与 filtered-φ 坐标的连接

上一份笔记中的基底不变局部参数是

\[
u_p=\lambda_p+\frac{b_p}{1-p}.
\]

因此一个明确而非循环的局部识别目标是证明存在

\[
c_p\in\overline{\mathbf Q}_p^{\times},
\qquad d_p\in\overline{\mathbf Q}_p
\]

使得

\[
u_p=c_p\bigl(\gamma_p(a,F)-\gamma_p(b,F)\bigr)+d_p,
\]

其中 (F) 不是 (p) 的幂，且 ([b]\ne[-a])。一旦这个公式成立，(u_p) 就是 (p)-进超越数，因为非零代数倍加代数数仍然超越。

这给出了一个比“计算 (b_p\) 并检查它非零”强得多的检验。它要求同时算出滤过项 λ_p，并把方形链与三角快速下降链的总修正识别成一个周期剩余类差。

## 这个目标仍不能直接完成复数问题

即使 (u_p) 被证明超越，也只能说明一个 (p)-进局部扩张参数的性质。要推出复数 γ 的无理性，还必须有一个把所有 (u_p) 与复快速下降周期矩阵相容起来的比较定理。至少需要说明：

1. (M(\gamma)) 的 (p)-进实现确实是同一个指数动机的局部实现。
2. 上式中的 (a,F,c_p,d_p) 由吹起空间和边界数据自然决定，而不是事后选择。
3. 局部参数的超越性可以通过指数周期轨道定理传回复数周期坐标。

所以这份结果把缺口从“任意 Frobenius 非对角元”缩小为一个具体的局部 Fourier 或 rapid-decay 计算，但还没有形成 γ 的无理性证明。
