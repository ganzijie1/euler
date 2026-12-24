# 交错阶乘和与调和数的对偶下界

记
\[
 D=N!,\quad T=\sum_{j=0}^{N-1}(-1)^j j!,\qquad
 B=H_N+\sum_{h=1}^{N-1}\frac{(-1)^{h+1}(N-h)!}{hN!}.
\]
固定有理数 a，\(0\le\lambda<1/3\)。对整数 \(1\le k\le D^\lambda,\ j\in\mathbb Z\)，有
\[
 \max\left\{\frac{|j|}{D},
 \left\|k(B-a)-jT/D\right\|_{\mathbb R/\mathbb Z}\right\}
 \ge D^{-(1+\lambda)/2-o(1)} .
\]
这里可令 a 等于任意固定有理数，因此若找到 a 取 \(\gamma\) 时突破此界的无限序列，就排除了有理性。

## 对偶整数行

令 \(\beta=e^{-1},\ \xi=\operatorname{Ein}(1)-a\)。先证任意整数 \(l,m\) 满足
\[
 \max\{|k\beta-l/D|,|k\xi-lT/D-m|\}
 \ge D^{-(1+\lambda)/2-o(1)} .
\]
取 \((1+\lambda)/2<\tau<1\)。按[三列构造](gamma_cm_dickmanpairmixednecessary_zh.md)有三个独立整数行 \((u,v,w)\)，使
\[
 \max(|u|,|v|,|w|)\le D^{\tau+o(1)},\quad
 |w+\beta v-\xi u|\le D^{1-2\tau+o(1)},\quad
 v-Tu\equiv0\bmod J!n!,
\]
其中 \(J=\lceil\tau N\rceil,\ n=N-J\)。将各行乘 \(\binom NJ\) 后同余模数提高到 D，实估计主项不变。于是
\[
 k w+l(v-Tu)/D-mu
\]
为整数，且不能三行都为零，因为 k 非零。若两项误差均至多 \(D^{-\tau-\epsilon}\)，则所有这些整数的绝对值均小于 1，矛盾。令 \(\tau\downarrow(1+\lambda)/2\) 即证。

## 消掉指数积分

令 \(J_N=D\sum_{j=0}^N(-1)^j/j!\)，取 \(l=kJ_N+j\)。有
\[
 \frac{J_N T}{D}\equiv
 \sum_{h=1}^{N-1}\frac{(-1)^{h+1}}{h\,h!}-B\pmod{\mathbb Z}.
\]
展开两项的乘积，去掉整数项。两下标差为 1 的项给 \(-H_N\)，其余用
\[
 \sum_{s=0}^{N-h-1}\frac{s!}{(s+h+1)!}
 =\frac1h\left(\frac1{h!}-\frac{(N-h)!}{N!}\right)
\]
即得。两个截断误差乘 k 至多 \(O(D^{\lambda-1}/N)\)。所以当 \(\lambda<1/3\) 时立刻得到文首结论。

## 一条正实积分判据

定义
\[
 W_N=\frac1{N!}\int_0^\infty x^N e^{-x}\log(1+x)\,dx .
\]
则
\[
 W_N=B-\gamma+R_N,\qquad |R_N|\le1/(N\,N!).
\]
事实上分开 \(\log x+\log(1+1/x)\)，第一项积分得到 \(H_N-\gamma\)。对第二项精确展开到 \(N-1\) 次，余式为 \((-1)^{N-1}\int_0^{1/x}t^{N-1}/(1+t)\,dt\)，给出所述界。

因此如果存在固定 \(0\le\lambda<1/3,\epsilon>0\)，以及无穷多 N 和整数 \(1\le k\le D^\lambda,j\)，满足
\[
 |j|\le D^{(1-\lambda)/2-\epsilon},\qquad
 \|kW_N-jT/D\|_{\mathbb R/\mathbb Z}
 \le D^{-(1+\lambda)/2-\epsilon},
\]
就能推出 \(\gamma\) 无理。判据中的积分不需要已知 \(\gamma\) 的数值。

## 只用相邻两项

令 \(X=\int_0^\infty e^{-x}/(1+x)\,dx\)。分部积分及多项式除法给出
\[
 D(W_N-W_{N-1})=\int_0^\infty\frac{x^Ne^{-x}}{1+x}\,dx
 =(-1)^N(X-T).
\]
所以前面的无理性充分条件等价于存在同范围的 k,j，使
\[
 \big\|k W_N+j(W_N-W_{N-1})\big\|_{\mathbb R/\mathbb Z}
 \le D^{-(1+\lambda)/2-\epsilon}
\]
对无穷多个 N 成立，交换两种写法时允许减小正数 \(\epsilon\)，并改变 j 的符号。事实上新产生的误差只有 \(|j|X/D\)。

## 保留截断误差后的完整范围

令 \(s_N=\int_0^1(1-t)^N e^{-t}dt,\ \Delta_N=W_N-W_{N-1}\)。则
\[
 D/e-J_N=(-1)^{N+1}s_N,\qquad
 W_N\equiv J_N(X-T)/D\pmod1 .
\]
前式为 Taylor 积分余项，后式由 \(W_0=X\) 和相邻项递推求和得到，因为 \(T_i\equiv T_N\bmod i!\)。特别地，对 \(l=kJ_N+(-1)^N j\) 有
\[
 k/e-l/D=(-1)^{N+1}(ks_N+j)/D,
\]
\[
 kG-lT/D\equiv k W_N+j\Delta_N+
 (-1)^{N+1}(ks_N+j)X/D\pmod1.
\]
所以在 \(\gamma\) 有理的假设下，对任意固定 \(0\le\lambda<1\) 及 \(1\le k\le D^\lambda\) 一致有
\[
 \max\left\{\frac{|ks_N+j|}D,\ \|k W_N+j\Delta_N\|_{\mathbb R/\mathbb Z}\right\}
 \ge D^{-(1+\lambda)/2-o(1)}.
\]
这一步没有忽略任何截断项。对偶整数行的证明适用到 \(\lambda<1\)，因为只要求 \((1+\lambda)/2<\tau<1\)。

## 同一分母的同时逼近

对任意 \(0\le\lambda<1\)，若 \(\gamma\) 有理，则
\[
 \min_{1\le l\le D^{1+\lambda}}\max\big(\|le/D\|,\ \|l\Delta_N\|\big)
 = D^{-(1+\lambda)/2+o(1)}.
\]
上界由二维抽屉原理。下界取 k 为 \(le/D\) 的最近整数。若 \(k\ne0\)，则 \(k\le eD^\lambda+1\)，在对偶整数行证明中这个常数因子不影响结论。由于
\[
 kG-lT/D=(k-le/D)G+(-1)^N l\Delta_N ,
\]
两项过小将直接违反该下界。若 \(k=0\)，取最近整数使 \(v\equiv l T\bmod D\) 且 \(|v|=D\|lT/D\|\)。过小将意味着 \(|v|,l\le D^{1/2-\epsilon}\) 对无穷多个 N 成立，这与[代入下界](gamma_cm_dickmanpairmixedevalheight_zh.md)中单个频率的行列式证明相矛盾，那里直接以 D 替代最大不变因子并取 \(n=\lfloor N/2\rfloor\) 即可。
