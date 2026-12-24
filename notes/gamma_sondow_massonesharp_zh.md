# 固定质量一的最小正积分的渐近常数

记 \(J_N\) 为双次数至多 \(N\)、整系数、在开正方形内严格为正、所有素数对数系数消去且质量为一的分子的最小 Sondow 积分。则
\[
 \boxed{-\log J_N=(1+o(1))\sqrt N\log N.}
\]
允许取变号分子而在被积函数中取绝对值，所得最小值也满足同一公式。本结论控制的是积分的大小，有理项仍带有分母。

## 下界

由[质量一的消失阶上界](gamma_sondow_massone_zh.md)，角点消失阶 \(s\le(1+o(1))\sqrt N\)。[Markov 不等式](gamma_sondow_absolute_zh.md)给出
\[
 -\log J(F)\le 2s\log(2eN/s)+O(\log N)
 \le (1+o(1))\sqrt N\log N .
\]

## 同时处理两个端点

取[短下标提升](gamma_sondow_shortlift_zh.md)的 \(F_0\)，设其总次数不超过 \(M_0=h^2+O(h^{3/2})\)。由[固定质量正分子](gamma_sondow_massonepositive_zh.md)，其对数多项式除以 \(t\) 得 \(R(t)\)，满足 \(t^{2h}\mid R\)，\(R(1)=1\)，\(\|R\|_1<B=e^{O(h)}\)。令
\[
 k=\lfloor h^2/\log h\rfloor,\qquad
 Y=R(t)F_k+2Bt^{2h}v^k,\qquad v=1-t .
\]
则 \(0<Y\le4Bt^{2h}v^k\) 在开正方形内成立。其积分至多
\[
 4B\operatorname{Beta}(2h+1,k)=\exp(-(2+o(1))h\log h).
\]
与固定质量正分子的证明相同，
\[
 Y=F_0+t^{2h}(T(v)+\mathcal D U(u,v)),
\]
其中 \(T\) 从次数 \(h\) 开始，\(U\) 从 \(h+1\) 开始，且 \(U(0,v)=U(v,v)=0\)。二者总次数均不超过 \(M=M_0+k\)。

对 \(j=h,\ldots,2h-1\) 使用[逐阶舍入](gamma_sondow_triangular_zh.md)的 \(A(v)\)，取 \(L=\lfloor h/\log h\rfloor\)，每步的正偏移为 \(E=8(M+2)^2\)。其新增次数至多 \(2hL<M\)。总积分增加至多
\[
 2Eh\int_0^1v^{h-1}\min(1,(L^2v)^{-2h})\,dv
 \le4EL^{-2h}=\exp(-(2+o(1))h\log h).
\]
在此之后，固定已成为整数的各低次齐次项。余下 \(T\) 从次数 \(2h\) 开始，余下 \(U\) 从次数 \(2h+1\) 开始。将余下部分按固定质量正分子中的基
\[
 v^jt^{M-j},\qquad
 (u^iv^{j+1-i}-uv^j)t^{M-j},\qquad 2h\le j\le M
\]
展开并作一次带正偏移的整数舍入。因外部还有 \(t^{2h}\)，积分增量至多
\[
 2E\sum_{j=2h}^{M}\frac{1}{j\binom{M+2h}{j}}
 \le\frac{2E(M+1)}{2h\binom{M+2h}{2h}}
 =\exp(-(2+o(1))h\log h).
\]
所有舍入保留质量和对数，最终双次数至多 \(M+2h+1=h^2+O(h^2/\log h)\)。对给定充分大的 \(N\)，可取 \(h=\lfloor(1-1/\sqrt{\log N})\sqrt N\rfloor\)。此时次数不超过 \(N\)，而 \(2h\log h\sim\sqrt N\log N\)，从而达到下界所给的常数。
