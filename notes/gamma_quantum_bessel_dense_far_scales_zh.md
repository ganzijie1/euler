# 在多个整数尺度上同时压缩分母

固定 \(M\ge2,\ B>0\)。沿用[远区间精确调和值](gamma_quantum_bessel_dense_far_exact_zh.md)的参数，增大常数 \(C>B+20\)。取 \(T=\lceil(B+4)d\log d\rceil\)，记 \(L(s)=\operatorname{lcm}(1,\ldots,\lfloor s\rfloor)\)。可以保留该文全部主要结论（支撑上界改为 \(O_M(N)\)），同时使
\[
 A_h(w)=\sum_jw_j H_{hj},\quad 2\le h\le M
\]
的分母整除同一个整数 \(Q=L(T)\exp(O_M(\log N))\)。若 \(r=A_1(w)\) 的分母整除 \(L(T)\)，则也有 \(Qr\in\mathbb Z\)。下文构造的 \(Q\) 与 \(r\) 无关。

## 只留下一个极点

取 \(\mathcal S=\{l/(2h):1\le h\le M,\ 1\le l<2h\}\) 为无重复的集合。对 \(2\le m\le M\) 写 \(a=2m,\ \alpha=1/a\)，置
\[
 P_m(X)=\prod_{\beta\in\mathcal S\setminus\{\alpha\}}(b_\beta X+c_\beta),
 \qquad \beta=c_\beta/b_\beta\text{ 既约}.
\]
在上文 \(V_x\) 内给每个 \(i\) 加乘 \(P_m(i)\)，所得方向记 \(V_{m,x}\)。仍用 \(n=3d\) 阶差分，充分大时 \(n>2d+\deg P_m\)。于是质量、对数和与指定矩仍为零。恒等式
\[
 H_{2h(i+1)}-H_{2hi}-H_{h(i+1)}+H_{hi}
 =\frac1{2h}\sum_{l=1}^{2h}\frac{(-1)^{l+1}}{i+l/(2h)}
\]
中，端点 1 由 \((i+1)^d\) 消去，其余除 \(\alpha\) 外由多项式消去。逐项作多项式除法，得到
\[
 A_h(V_{m,x})=
 \begin{cases}
 (-1)^{h/m+1}(m/h)Q_{m,x},&m\mid h,\\
 0,&m\nmid h,
 \end{cases}
\quad
 Q_{m,x}=\frac{P_m(-1/a)(-(a-1)/a^2)^d(-a)^n n!}
 {\prod_{j=0}^n(a(x+j)+1)}.
\]
特别地第一尺度始终不变。

## 逐个指定其余尺度

从单尺度证明中取精度 \(B+1\) 的解。若当前支撑至多 \(KN\)，令 \(H=MK\)，本步取 \(N\le x\le (H+2)N\)。下一步可用 \(K'=2(H+4)\)。步数固定，所有这些常数只依赖 \(M\)。

记 \(\mathcal P\) 为所有 \(m\) 所用 \(35a(a-1)\) 和有理数 \(P_m(-1/a)\) 的分子分母涉及的素数。取 \(Q\) 为 \(L(T)\) 乘上每个 \(p\in\mathcal P\) 不超过 \(H_{\max}N\) 的最大幂，其中 \(H_{\max}\) 覆盖所有步骤的 \(H\)。如此 \(QA_m(w)\) 在这些素数处整。

在第 \(m\) 步，选择整数 \(z\)，使
\[
 \Delta=z/Q-A_m(w),\qquad v_p(\Delta)\ge c_M d\quad(p\in\mathcal P),
 \qquad |\Delta|\le e^{O_M(d)}/Q .
\]
确实只需对 \(z\) 指定模 \(p^{c_Md+v_p(Q)}\) 的剩余类，再在合并的剩余类中取最近整数。常数 \(c_M\) 取足够大，使其超过所有 \(v_p(35Q_{m,x})/d\)，从上式和阶乘赋值立即可见这样的常数存在。

对 \(p\notin\mathcal P\)，各 \(Q_{m,x}\) 的赋值非正。若 \(p^l\) 为 \(\Delta\) 的分母中的素数幂，则 \(p^l\le HN\)，可取 \(ax+1\equiv0\bmod p^l\)，分母前 \(l\) 层相对 \(n!\) 各多出一个倍数。这就证明 \(\Delta\) 可由所有 \(35Q_{m,x}\) 整线性表示。

按单尺度证明取整，用相邻关系
\[
 (a(x+n+1)+1)\delta_{x+1}-(ax+1)\delta_x.
\]
固定次数的 \(P_m\) 使留数估计只多一个 \(O_M((1+y)^{\deg P_m})\) 因子。又 \(|Q_{m,N}|=n!N^{-n-1}\exp(O_M(d))\) 为双向估计。故本步代价至多
\[
 |\Delta|\exp(2d\log d+O_M(d))
 +O_M(N^2)n!N^{-n-1}\exp(2d\log d+O_M(d))
 =o(d^{-Bd}).
\]
总变差仍为 \(\exp(O_{C,M}(d\log d))\)。这一步使 \(A_m=z/Q\)，以前各尺度的结果均保持。

最后，用 \(m=M\) 并将差分阶改为 \(\lceil C'd\log d\rceil\)，按上式取相邻零关系并乘 35，调节奇下标和。由于 \(P_M(i)\ge1\) 在正整数处成立，两个起点的奇下标和符号相反，原来的大小估计仍成立。这保持全部指定尺度与两条模同余，故有理点分离仍成立。

## 无理性所需的缺口

若 \(\gamma=r\in\mathbb Q\)，则相应的解满足
\[
 |\gamma+\log h-A_h|\le\|K_w\|_*\le d^{-Bd}
\]
（将 Binet 积分中的 \(t\) 换成 \(ht\) 后，正密度减小）。因此这些共同分母给出多个 \(\log h\) 的有理近似。由于 \(\log Q=(B+4+o(1))d\log d\)，现有误差界仍大于 \(1/Q\)。此精度的对数近似本身可通过舍入得到。
