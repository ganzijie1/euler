# 正则化积分与相邻精度的 Kummer 路径

沿用[切向积分](gamma_tangent_kummer_zh.md)的记号，
\[
 \lim_{\epsilon\downarrow0}
 \left(\int_\epsilon^\infty e^{-t}\frac{dt}{t}+\log\epsilon\right)
 =-\gamma .
\]
尝试将左边实现为一列正实代数端点的普通对数路径极限。下述限制只要求相邻两项在给定精度相容，无须预先指定一个极限余循环。

## 相邻项不等式

取紧区间 \(I\subset(0,\infty)\)，正实代数数 \(u,v\in I\)，取包含二者的数域 \(K\)，令 \(D=[K:\mathbb Q]\)，\(k=2^m\)。假设 \(u,v\) 在 \(H^1(G_K,\mu_k)\) 中的 Kummer 类相同。若 \(u\ne v\)，则绝对对数高度满足
\[
 h(u)+h(v)\ \gg\ \frac{k}{D(\log(2D))^3},\qquad
 h(u)+h(v)\ \ge\
 k\left(\frac{\log k-O_I(1)}D-\log2\right).
\]
由 Kummer 正合列 \(v/u=w^k\)，其中 \(w\in K\) 不是单位根。第一式由 \(kh(w)\le h(u)+h(v)\) 与 [Voutier 的高度下界](https://arxiv.org/abs/1211.3110) 得出，次数一、二用固定次数的正高度下界。第二式无需假定 \(K\) 是实数域。令 \(K_0=\mathbb Q(v/u)\)，\(d=[K_0:\mathbb Q]\)，\(e=[K:K_0]\)。若 \(e>k\)，第二式右端取适当常数后非正。否则取 \(y=\pm N_{K/K_0}(w)\) 为正。所有共轭根的绝对值相同，所以 \(y=(v/u)^{e/k}\)，且 \(|y-1|\ll_I e/k\)。因 \(y^k=(v/u)^e\)，有 \(h(y)=e h(w)\)，故
\[
 \log k-\log e-O_I(1)\le d h(y-1)\le D h(w)+d\log 2.
\]
代入 \(\log e\le (D-d)\log2\) 即得。

## 应用于连续精度

令 \(u_m\) 为正实代数数，\(\log u_m\to-\gamma\)。假定相邻端点在 \(K_m\supset\mathbb Q(u_m,u_{m+1})\) 中的 Kummer 类模 \(2^m\) 相同。若
\[
 [K_m:\mathbb Q]\le 2^{\beta m},\qquad
 h(u_m)\ll 2^{\alpha m},\qquad \alpha,\beta\ge0,\quad\alpha+\beta<1,
\]
则序列最终恒定。若 \(\gamma\) 有理，因 \(\gamma>0\)，Hermite–Lindemann 定理保证 \(e^{-\gamma}\) 超越，故在此反设下不存在这种序列。特别地，若能从几何构造得到满足这些条件的路径，便足以证明无理性。这个构造还会推出 \(e^{-\gamma}\) 代数，要求很强。

若 \(u_m\in\mathbb Q\) 且 \(K_m=\mathbb Q\)，还可将高度限制放宽到 \(h(u_m)=o(m2^m)\)。对于两相邻不同的项，正实根 \(w=c/d\) 满足 \(d\gg_I 2^m\)，故两高度之和至少 \(2^m(m\log2-O_I(1))\)。

这里的相容假设额外约束了模拟普通路径的方式。[OpenAI 比较预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)中的固定直线判据并未对任意两个变化端点施加此假设。

## 临界指数下的反例

对于任意目标实数 \(c\) 和任意 \(0\le\beta\le1\)，可取相邻相容的正有理端点使
\[
 \log u_m\to c,\qquad [K_m:\mathbb Q]\le 2^{\beta m},\qquad
 h(u_m)=O_c((1+m)^2 2^{(1-\beta)m}).
\]
若 \(\beta<1\)，高度上界中的 \((1+m)^2\) 可降到 \(1+m\)，常数允许依赖于 \(\beta\)。这表明指数和的严格不等式不能直接改为允许等号并附任意多项式损失。

取 \(u_1=3,\ d_m=2^{\lfloor\beta m\rfloor},\ n_m=2^m/d_m\)。递推取
\[
 u_{m+1}=u_m r_m^{n_m},\qquad
 K_m=\mathbb Q(r_m^{1/d_m}).
\]
其中 \(r_m\) 为最接近 \(\exp((c+2^{-m}-\log u_m)/n_m)\) 的正有理网格点，分母取 \(2^{4m}n_m\)，分子要求不被 3 整除。显然路径比值在 \(K_m\) 中为 \(2^m\) 次幂。

为保证所有目标下的舍入估计，可先把分母乘以一个足够大的固定二次幂。具体地令 \(B=|c-\log3|+3\)，选 \(2^s>10e^B\)。只要 \(|c-\log u_m|\le B-1\)，待舍入量至少 \(e^{-B}\)，故对分母 \(2^{s+4m}n_m\) 进行上述舍入后
\[
 |\log u_{m+1}-c-2^{-m}|\le 2^{-4m}.
\]
据此归纳，且端点最终两两相邻不同。又 \(h(r_m)=O_c(1+m)\)，对 \(n_m h(r_m)\) 求和即得结论。整个过程中 \(v_3(u_m)=1\)。在每个 \(K_m\) 的 3 处，因所添根来自 3 进单位且次数为二次幂，扩张非分歧，所以这一惯性方向始终存在。

这只实现了相邻两个端点在各自比较域内的相容。取 \(\beta>0\) 时并未要求一切端点在同一个固定数域中相容。特别地，令 \(c=-1\) 即得有理极限，说明此强度的相容和非零惯性并不保证无理性。

## 有理端点的最优量级

在 \(u,v\in\mathbb Q_{>0}\) 时，即使允许任意比较域 \(K\)，也有更强的下界。置
\[
 n=k/\gcd(k,D),\qquad \Delta=|\log(v/u)|>0 .
\]
对 \(w^k=v/u\) 取范数，每个素数 \(p\) 都满足 \(k\mid Dv_p(v/u)\)。故 \(v/u=r^n\)，其中 \(r>0\) 有理。写成既约比 \(r=A/B\)，由
\[
 \Delta/n=|\log A-\log B|\ge1/\max(A,B)
\]
得到
\[
 h(u)+h(v)\ge n\log(n/\Delta).
\]
若 \(D\le 2^{\beta m},\ 0\le\beta<1\)，且 \(\log u_m\) 收敛，在所有相邻不同处必有 \(h(u_m)+h(u_{m+1})\gg_\beta m2^{(1-\beta)m}\)。上节构造在该范围内达到了这个量级。尤其允许高度 \(O(2^{(1-\beta)m})\) 仍会迫使序列稳定。

当 \(\beta=1\) 时，只须将 \(e^c+2^{-m}\) 舍入到分母 \(2^{m+5}\) 的正网格点，分子要求被 3 整除而不被 9 整除。误差至多 \(3\cdot2^{-m-5}\)，端点相邻不同且高度 \(O_c(m)\)。取 \(K_m=\mathbb Q((u_{m+1}/u_m)^{1/2^m})\)，次数至多 \(2^m\)，3 处仍非分歧。由上式，误差在 \(O(2^{-m})\) 内时，任意相邻不同项的高度和至少为 \(m\log 2-O(1)\)。
