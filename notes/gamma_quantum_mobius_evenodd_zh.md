# 实端修正项的七个独立取值

用[实端公式](gamma_quantum_mobius_real_zh.md)中的 \(H,K\)，记 \(\theta=x\,d/dx\)。把
\[
 W(x)=H'(x)=\int_0^{\pi/2}e^{-x\sin u}\,du=\tfrac\pi2 I(x)+B(x)
\]
按奇偶性拆分，\(I\) 为偶函数且 \(I(0)=1\)，\(B\) 为奇函数。定义
\[
 v=\theta I,\quad t=\theta B,\qquad
 C=\int_0^x I(s)\,ds,\quad E=\int_0^x B(s)\,ds,\quad
 M=\int_0^x C(s)\frac{ds}s,\quad N=\int_0^x E(s)\frac{ds}s .
\]
则 \(H=\pi C/2+E,\ K=\pi M/2+N\)。本篇推导的结论是，对任意非零代数数 \(x\)，
\[
 I(x),v(x),B(x),t(x),E(x),M(x),N(x)
\]
在 \(\overline{\mathbb Q}\) 上代数独立。第八个函数满足 \(C=Bv-It\)。

## 两对变量

由积分展开有 \(\theta v=x^2 I,\ \theta t=x^2 B-x\)，所以 \(\theta(Bv-It)=xI\)，零点取值给出 \(C=Bv-It\)。以下先在 \(\mathbb C(x)[u,v,w,t]\) 上研究导子
\[
 \partial=\theta+v\partial_u+x^2u\partial_v+t\partial_w+(x^2w-x)\partial_t.
\]
其齐次部分记为 \(\partial_0=\partial+x\partial_t\)，置 \(\Delta=wv-ut\)。

若正总次数齐次多项式 \(F_s\) 满足 \(\partial_0 F_s=a(x)F_s\)，则必为 \(c(x)\Delta^{s/2}\)，且 \(s\) 偶。事实上，代入 \(w=\lambda u,\ t=\lambda v\)，得到两变量齐次方程。由[前篇的 Riccati 论证](gamma_quantum_mobius_independence_zh.md)，其正次数齐次解只能为零。因此对每个 \(\lambda\) 都消失，故被 \(\Delta\) 整除。除以 \(\Delta\) 后重复。

不存在非常数次数的 \(F\) 满足 \(F\mid\partial F\)。若存在，商只依赖 \(x\)，最高部分归一化成 \(\Delta^k\) 后商为零。低一次的部分须满足
\[
 \partial_0 F_{2k-1}=-kx u\Delta^{k-1}.
\]
同样代入成比例变量并逐次除以 \(\Delta\)，得到一次多项式的齐次导数等于 \(-kxu\)。比较 \(u,v\) 系数会要求某个有理函数 \(b\) 满足 \((\theta^2-x^2)b=kx\)，由非零有限极点、零点和无穷远次数比较不可能。

现在 \(I,v\) 代数独立。否则 \(v/I\) 代数的情形直接与 Riccati 矛盾，余下超越次数为一的情形给出两变量的稳定素主理想，亦不可能。在 \(\mathbb C(x,I,v)\) 上若 \(B,t\) 的超越次数为一，用 Gauss 引理清去系数分母，得到上述四变量的不可约多项式整除自身导数。若超越次数为零，对 \(B\) 取归一化迹得到 \(b\in\mathbb C(x,I,v)\) 满足 \((\theta^2-x^2)b=-x\)。分母中的非常数不可约因子在两次求导时使极点阶增加二，除非整除自身导数。故 \(b\) 关于 \(I,v\) 是多项式。取其常数项即要求同一个方程有有理函数解，矛盾。

## 三个原函数

令 \(L=\mathbb C(x,I,v,B,t)\)。若
\[
 \theta R=\alpha+\beta xB+\chi C,\qquad R\in L,\quad\alpha,\beta,\chi\in\mathbb C ,
\]
则 \(\alpha=\beta=\chi=0\)。同上，\(R\) 必为多项式。次数高于二时，最高两次的比较同前给出矛盾。二次部分满足 \(\partial_0 R_2=\chi\Delta\)，代入成比例变量得 \(R_2=c(x)\Delta\)，故 \(\theta c=\chi\)，从而 \(\chi=0,\ c\) 为常数。一次部分的齐次导数为 \(\beta xw-cxu\)，由上述一次方程得到 \(\beta=c=0\)，最后常数项给出 \(\alpha=0\)。

归一化迹说明 \(E\) 在 \(L\) 上超越。若 \(M\) 在 \(L(E)\) 上代数，则有 \(\theta R=C\)，\(R\in L(E)\)。对 \(E\) 偏导后得到 \(R_E\) 为常数，故 \(R=b+cE\) 且 \(b\in L\)，与原函数限制矛盾。若 \(N\) 在 \(L(E,M)\) 上代数，同理有 \(\theta R=E\)。对 \(E\) 偏导得 \(\theta R_E=1\)。各函数在零点亚纯，任何亚纯函数的 \(\theta\) 导数常数项为零，矛盾。上述常数域均为 \(\mathbb C\)。

## E 函数取值

以 \(x^n/n!\) 为基，\(I\) 的偶次系数为 \(\binom{2j}j/4^j\)，\(B\) 的奇次系数为 \(-4^j/((2j+1)\binom{2j}j)\)。中央二项式系数整除 \(\operatorname{lcm}(1,\ldots,2j)\)，可逐素数比较阶乘赋值。因此所有分母由指数大小的公分母控制，后续积分和 \(\theta\) 运算仍然如此。把 \(1,I,v,B,t,C,E,M,N\) 组成线性微分系统，有限奇点只有零。由 [Siegel–Shidlovskii 定理，见 Beukers 第 1 节](https://arxiv.org/pdf/math/0405549#page=2)，取值超越次数等于函数超越次数 7。又 \(C=Bv-It\)，故列出的七个值代数独立。
