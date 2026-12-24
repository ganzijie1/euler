# 两个特征方向提升后的连接常数

用 \(D=t\,d/dt\)，对 \(\Re z>0\) 定义
\[
 Y_z(t)=e^{-t}\int_0^\infty e^{-2tu}\frac{u^{z-1}}{(1+u)^z}\,du .
\]
这是 [Kummer 函数](https://dlmf.nist.gov/13.2) 的 \(\Gamma(z)e^{-t}U(z,1,2t)\) 归一化。直接在积分中分部积分得
\[
 D^2Y_z=(t^2+(2z-1)t)Y_z.
\]
在 \(z=1/2\) 取 \(1+2u=\cosh v\)，得到 \(K_0(t)\)。

## 同一个常数

在 \(t\downarrow0\) 时，有
\[
 Y_z(t)=-\log(2t)-\psi(z)-2\gamma+o(1).
\]
确实 \(z=1\) 时由指数积分展开得到 \(-\log(2t)-\gamma+o(1)\)。积分作差后令 \(v=u/(1+u)\)，极限为
\(\int_0^1(v^{z-1}-1)/(1-v)\,dv=-\psi(z)-\gamma\)。

对 \(h=(p-1)/2\)，正号提升对应 \(z=h+1\)，故
\[
 Y_{h+1}(t)=-\log(2t)-H_h-\gamma+o(1).
\]
负号提升对应 \(z=-h\)。写 \(z=-h+\epsilon\)，则
\[
 Y_z(t)=\epsilon^{-1}e^{-t}L_h(2t)+B_h(t)+O_t(\epsilon),\qquad
 B_h(t)=-\log(2t)-H_h-\gamma+o(1).
\]
第一项来自把积分在 \(u=0\) 展开，留数为 \(e^{-t}[u^h]e^{-2tu}(1+u)^h\)。有限部分的常数项可由上面的差积分继续得到。具体地对 \(0<u<1/2\) 扣去 \(e^{-2tu}(1+u)^{-z}\) 到 \(h\) 次的 Taylor 多项式再积分，余项在 \(-h\) 周围一致可积，扣除项的 Laurent 系数连续依赖于 \(t\)。其余区间减掉 \(z=1\) 的被积函数后尾部为 \(O(u^{-2})\)。故差积分的有限部分可令 \(t\downarrow0\)。利用 \(\psi(-h+\epsilon)=-1/\epsilon+H_h-\gamma+O(\epsilon)\) 即得。

同时 \(Y_{1/2}(t)=-\log(2t)+2\log2-\gamma+o(1)\)。所以三个归一化常数中，正负号提升的常数完全相等，它们与贝塞尔常数的差为 \(-H_h-2\log2\)。取两两差已消去 \(\gamma\)。

## 整条函数的差

对 \(h\ge0\)，由积分递推可得
\[
 Y_{h+1}(t)=e^t L_h(-2t) E_1(2t)-e^{-t}P_{h-1}(2t),
\]
其中 \(P_{h-1}\in\mathbb Q[x]\)，\(P_{-1}=0\)。事实上将 \(u^h/(1+u)^{h+1}\) 展开为 \(\sum_{j=0}^h(-1)^j\binom hj(1+u)^{-j-1}\)，再用
\[
 J_0(x)=e^xE_1(x),\qquad J_j(x)=(1-xJ_{j-1}(x))/j
\]
计算各项积分。故所有正号提升都只含同一个指数积分以及初等项。把各条正号提升的指数积分项同时消去，也会消去其原点展开中携带 \(\gamma\) 的部分。

对负号的有限部分，记 \(x=2t\)，有
\[
 B_h(t)=e^{-t}\sum_{k=0}^h\binom hk\frac{(-x)^k}{k!}
 \big(2H_k-H_h-\gamma-\log x\big).
\]
将积分内 \((1+u)^{h-\epsilon}\) 先以 \((1+u)^h\) 代替，积分得到 \(\sum_k\binom hk\Gamma(\epsilon-k)x^{k-\epsilon}\)。有限部分贡献括号内的 \(H_k-\gamma-\log x\)。代替造成的修正为
\(-[u^h]e^{-xu}(1+u)^h\log(1+u)\)，由二项式系数对上标求导恰补出 \(H_k-H_h\)。

定义 \(A_-=e^{-t}L_h(x),\ A_+=e^tL_h(-x)\)，并令 \(R_h(x)=\sum_{k=0}^h\binom hk(-x)^k(2H_k-H_h)/k!\)。则
\[
 A_+B_h-A_-Y_{h+1}
 =L_h(-x)R_h(x)+e^{-x}L_h(x)P_{h-1}(x)
 -L_h(x)L_h(-x)\operatorname{Ein}(x),
\]
其中 \(\operatorname{Ein}(x)=E_1(x)+\gamma+\log x\)。右端为有理系数整函数。这正是消掉两个归一化展开中共同对数项的交叉组合，也消掉了共同的常数 \(\gamma\)。
