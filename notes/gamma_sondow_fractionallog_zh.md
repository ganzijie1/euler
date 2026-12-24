# 把分母放入对数系数

在[整数对数系数构造](gamma_sondow_logtwo_zh.md)中，可将 \(q\) 换为任意有理数 \(\lambda\)，只需
\[
 |\lambda|\le e^{0.1N},\qquad
 a p^a\le h/2\quad\text{对每个 }p^a\parallel\operatorname{den}(\lambda),
 \qquad h=\lfloor\lfloor N/5\rfloor/10\rfloor .
\]
仍有一个质量零、双次数至多 \(N\) 的整系数正分子，积分为 \(\lambda\log2-A\)，其中 \(D_N A\) 为整数。上界可取 \(e^{-0.03N}\)。例如分母可为所有 \(p\le N/110\) 的素数之积。

## 素数幂的整数提升

沿用前篇的 \(P,Z,v,u,k,m\)。令 \(d=p^a,\ ad\le h/2\)。写 \(f=1-t^d=\delta v^d+pL(v)\)，其中 \(\delta=\pm1,\ L\in v\mathbb Z[v]\)。有
\[
 Z=(1-t^d)Q+dS,\qquad Q,S\in v^{h-ad}\mathbb Z[v].
\]
事实上对 \(Z\) 的每个单项式 \(v^j\) 写 \(v^j=\delta^a v^{j-ad}(f-pL)^a\)。含 \(f\) 的项取出一个 \(f\)，剩余项提取 \(d\)。次数满足 \(\deg Q\le\deg Z-d,\ \deg S\le\deg Z\)。

令
\[
 H_d=v x^d Q+x S,\qquad
 J_d=\frac{Q}{d}\big(v(x^d-1)-(1-t^d)(x-1)\big).
\]
则 \(H_d\) 有整数系数，\(H_d=xZ/d+\mathcal D J_d\)。在 \(x=1,t\) 两端 \(J_d=0\)，且其各项总次数至少 \(h-ad+2\)，因为括号内一次项消失。

将 \(\lambda\) 作整数部分与各个素数幂分母的部分分式分解，得到整数多项式 \(H\) 与有理多项式 \(J\) 满足
\[
 H=\lambda xZ+\mathcal D J,\qquad J(0,v)=J(v,v)=0
\]
其中最后两个取值使用 \(u,v\) 坐标。总次数至多 \(\deg Z+1\)。这里没有要求部分分式分解的整数系数小。

[整数恒等式验证](verify_gamma_sondow_fractionallog.py)对 \(h=10,20,50,100\) 和全部满足条件的素数幂检查了 39 组分解、次数、两端消失与纤维导数等式。

## 舍入

前篇的目标实分子在乘 \(t^{m-1}\) 前为 \(Y=\lambda xZ+T+\mathcal D U=H+T+\mathcal D(U-J)\)。导数原函数的齐次部分从次数 \(b+1\) 开始，其中 \(b=\lfloor h/2\rfloor\)。在同一边界基中舍入后，增加 \(4N^3v^b\) 即可保证正性。误差积分至多
\[
 2|\lambda|\binom{m+h-1}{h-1}\operatorname{Beta}(m,k)
 +8N^3\operatorname{Beta}(m,b).
\]
第二项的对数除以 \(N\) 趋于
\(-[1.05\log(1.05)-0.05\log(0.05)]/5<-0.04\)，得证。

## 二进判据的变化

令 \(T_N=N\log\log N/\log N,\ Q_N=2^{\lfloor T_N\rfloor}\)。对任意固定 \(0<\rho<\sigma<\epsilon<(\log 2)/16\)，可取
\[
 d_N=\prod_{p\le\rho T_N}p,\qquad \lambda=Q_N/d_N .
\]
对充分大的 \(N\)，这些分母满足上面的限制。若能对无穷多个次数实现
\[
 0< lB_{h'}\gamma+(Q_N\log2-a)/d_N\le e^{-\sigma T_N},
 \quad h'=\lfloor\epsilon N/\log N\rfloor,\quad l,a\in\mathbb Z,
\]
则假设 \(\gamma=u/v\) 有理，在[二进判据](gamma_sondow_binarycriterion_zh.md)中使用
\(x=Q_N,\ y=va-d_N l B_{h'}u\)。乘积上界改进为 \(v d_N e^{-\sigma T_N}=e^{-(\sigma-\rho+o(1))T_N}\)，故可推出矛盾。反向仍用前篇的平移网格，只须把目标改为某个整数（即 \(d_N\mid a\)）。所以此条件也与无理性等价。

无条件地把两个正分子相加后，只能保证有理项属于 \(D_N^{-1}\mathbb Z\)。要让它属于 \(d_N^{-1}\mathbb Z\)，逐点向上修正的代价上界仍有 \(1/d_N\)，指数差 \(\sigma-\rho\) 还未跨过。
