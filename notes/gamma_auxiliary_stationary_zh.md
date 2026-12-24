# 素数幂高斯和的相容相位和 Jacobi 商

沿用[移动特征](gamma_auxiliary_wild_zh.md)的记号，写 \(p=\ell\)，\(k=m+1\)，固定 \(r\in\mathbb Z_p^\times\)。令
\[
 A=p/\log_p(1+p),\quad z=-rA,\quad
 F(x)=x+rA\log_p x,\quad \Theta(r)=F(z)=rA(\log_p(rA)-1).
\]
高斯和的求和项为 \(\zeta_{p^k}^{F(x)}\)，指数按模 \(p^k\) 读取。取 \(k\ge4\)，有
\[
 G_{k-1}(r)=
 \begin{cases}
 p^d\zeta_{p^k}^{\Theta(r)},&k=2d,\\
 p^d\zeta_{p^k}^{\Theta(r)}
 \displaystyle\sum_{a\bmod p}\zeta_p^{a^2/(2z)},&k=2d+1.
 \end{cases}
\]

## 直接计算

对偶数层按模 \(p^d\) 分组。组内 \(x\mapsto x+p^d b\) 的相位增量模 \(p^{2d}\) 为 \(p^d b(1-z/x)\)。高次项的赋值下界是 \(jd-v_p(j)\ge2d\) 对 \(j\ge2\) 成立。故只有 \(x=z\bmod p^d\) 的组有贡献。

对奇数层按模 \(p^{d+1}\) 分组。线性和要求 \(x=z\bmod p^d\)，余下代表为 \(z+p^da\)。在 \(z\) 展开，首项变化为 \(p^{2d}a^2/(2z)\)，高次项由 \(d\ge2,\ j\ge3\) 时 \(jd-v_p(j)\ge 2d+1\) 消失。公式即得。

## 范数相容

除去上述显式因子后，剩下 \(Y_k(r)=\zeta_{p^k}^{\Theta(r)}\)，相邻层的分圆域范数将 \(Y_{k+1}(r)\) 送至 \(Y_k(r)\)。该相容序列属于单位根的 Tate 模。Jacobi 商对应的指数为
\[
 \Theta(r)+\Theta(s)-\Theta(r+s)
 =A\big(r\log_p r+s\log_p s-(r+s)\log_p(r+s)\big)
\]
其中 \(r,s,r+s\) 均为单位。特别地，线性项 \(Ar(\log_p A-1)\) 严格消去。更换加性特征 \(x\mapsto c x\) 则把 \(\Theta(r)\) 改成 \(\Theta(r)-r A\log_p c\)，这也不改变 Jacobi 商。

取算术作用与移动指标的差，有
\[
 u\Theta(r)-\Theta(ur)=-pur\lambda(u).
\]
这解释了前一笔记的相位。所有这些量的作用都通过 \(p\) 进分圆特征，限制到其核为平凡作用。由[Anderson 一次项](gamma_anderson_zh.md)可知，\(\kappa_p\) 在该核上非零，因此这组相容的单位根无法给出那条 Kummer 平移。

## 给高斯和开根

改在 \(H=G_{\mathbb Q(\mu_{p^\infty})}\) 上对 \(G_{k-1}(r)\) 取 Kummer 特征。由二次高斯和的平方等于 \((-1)^{(p-1)/2}p\)，有
\[
 G_{k-1}(r)^4=p^{2k} Y_k(r)^4 .
\]
所有 \(Y_k\) 的 \(p\) 次幂根均在分圆塔中。由于 \(p\) 为奇素数，在 \(\mathbb Z_p\) 中除以 4 可得
\[
 \kappa_{G_{k-1}(r)}|_H=\frac{k}{2}\kappa_p|_H .
\]
所以相隔两层的商恰给出 \(\kappa_p|_H\)。同时，任取有限组高斯和的整数幂乘积 \(B\)，它的 Kummer 特征和实端绝对值对数满足
\[
 \left(\kappa_B|_H,\log|B|\right)=
 \left(\sum_i n_i k_i/2\right)(\kappa_p|_H,\log p).
\]
尤其是将绝对值归一为 1 会令这个平移为零。若按分圆域范数从每层传至前层，赋值 \(w_k=v_p(B_k)\in\frac12\mathbb Z\) 必须满足 \(w_k=pw_{k+1}\)，所有 \(w_k\) 只能为零。故逐层比值给出的平移没有直接形成一组范数相容的非零赋值。这条结论只用于上述纯高斯和的乘法群。
