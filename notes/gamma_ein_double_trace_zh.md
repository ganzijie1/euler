# 反射后的单变量指数积分

取整数 \(m\ge1\)。令 \(r_+,r_-\) 为 \(r^2-tr+t=0\) 的两根，记
\[
 V_m(t)=(2m+1)f(t^m)-m(f(t^m r_+)+f(t^m r_-)).
\]
若 \(m\) 为偶数，令 \(y=e^w,\ t=2-y-y^{-1}\)，则 \(r_\pm=1-y^{\pm1}\)，且 \(t^m=y^m(1-y^{-1})^{2m}\)。因此它正是[增长阶数组合](gamma_ein_double_growing_zh.md)取 \(j=2m\) 时在 \(w,-w\) 上的平均。下文的公式对奇数 \(m\) 同样适用。

记 \(S_k=r_+^k+r_-^k\)，则 \(S_0=2,\ S_1=t,\ S_k=t(S_{k-1}-S_{k-2})\)。由一致收敛，
\[
 V_m(t)=\sum_{k\ge1}\frac{(-1)^{k-1}t^{mk}}{k\,k!}
 (2m+1-m S_k(t))
\]
为单值整函数，\(S_k\in\mathbb Z[t]\)。在 \(|t|\le R\) 上
\(|r_\pm|\le (R+\sqrt{R^2+4R})/2\)。当 \(m\ge2\)，每个 \(V_m^{(n)}(0)\) 都是整数，因为 \(k\,k!\mid(2k)!\)。

## 正实轴

对 \(t>0\)，两根均有正实部，且主值对数之和为 \(\log t\)，有
\[
 V_m(t)-\gamma=(2m+1)E_1(t^m)
 -m(E_1(t^m r_+)+E_1(t^m r_-)).
\]
当 \(t>2\) 固定时，两根实部均严格大于 1，故
\(V_m(t)-\gamma\sim(2m+1)e^{-t^m}/t^m\)。
当 \(1<t\le2\) 固定时仍有
\(V_m(t)-\gamma=O_t(m e^{-t^{m+1}/2}/t^m)\)。
对 \(0<t<1\) 固定，有 \(V_m(t)\sim m(2-t)t^m\)。这些结论来自一致的级数估计与右半平面内
\(|E_1(z)|\le e^{-\Re z}/\Re z\)。

## 大素数的平移

对素数 \(p\ge5,\ p\nmid 2m+1\)，任意 \(l\ge0,\ 0\le n<p\) 及 \(P\in\mathbb Z[t,Y]\)，有
\[
 p^{2l}[t^{mpl+n}]P(t,V_m(t))\equiv
 [t^n T^l]P(t,V_m(t)+T C_p(t))\pmod p ,
 \qquad C_p(t)=-(2m+1)+m S_p(t).
\]
这里 \(C_p(t)\equiv -(2m+1)\bmod(p,t^p)\)，因为 \(S_p\equiv t^p\bmod p\)。证明沿用[原点差分母估计](gamma_ein_prime_jets_zh.md)，达到最大损失的求和指标只能是 \(k=p\)。其余次数小于 \(p\)，因此可直接把 \(C_p\) 换成常数。

若 \(P=\sum_{i=0}^D B_i(t)Y^i\) 且复合消失到 \(L\) 阶，每个 \((mD+1)p\le L\) 的上述素数都迫使 \(t^p\mid B_i(t)\bmod p\)，因为平移的系数是单位，且 \(V_m(t)\) 在 \(t^p\) 截断下为 \(p\) 整。特别地，若 \(\deg_t P<p\) 且 \(P\) 本原，就不可能达到这个消失阶。
