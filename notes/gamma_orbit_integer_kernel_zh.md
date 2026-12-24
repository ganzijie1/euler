# 平移误差是正测度的矩

沿用[对数线性式](gamma_orbit_integer_mean_zh.md) \(A_N\)。令
\[
 u(t)=\log\frac{2t}{1-e^{-2t}},\qquad
 K(u)=\frac{t'(u)}{\sinh t(u)}+\frac1{1-e^{-u}}-\frac2u ,
\]
其中 \(t(u)\) 是反函数。则
\[
 \gamma-A_N=\int_0^\infty e^{-Nu}K(u)\,du,\qquad K(u)>0.
\]
因此每个 \(h\ge0\) 都满足
\[
 (-1)^h\Delta^h(\gamma-A_N)=\int_0^1 x^{N-1}(1-x)^h K(-\log x)\,dx>0.
\]

## 换元

对 \(f(x)=x^{N-1}\log x\) 取步长 2 的 \(N-1\) 阶差分，用微积分基本定理反复积分。因 \(f^{(N-1)}(x)=(N-1)!(\log x+H_{N-1})\)，得到
\[
 A_N=H_{N-1}-2\log N+\mathbb E\log(N+S),
\]
其中 \(S\) 是 \(N-1\) 个独立的 \([-1,1]\) 上均匀随机变量之和。故
\[
 \gamma-A_N=\log N-\psi(N)+\int_0^\infty
 e^{-Nt}\left[(\sinh t/t)^{N-1}-1\right]\frac{dt}{t}.
\]
这使用了对数的 Frullani 积分，随机变量 \(N+S\) 落在 \([1,2N-1]\)。在方括号第一项换元 \(u=t-\log(\sinh t/t)\)，得到 \(e^{-Nu}dt/\sinh t\)。下限先取 \(\delta>0\)，由于 \(u(\delta)/\delta\to1\)，对齐下限产生的差趋零。再用
\[
 \log N-\psi(N)=\int_0^\infty e^{-Nu}\left(\frac1{1-e^{-u}}-\frac1u\right)du
\]
即得公式。

## 正性

由 \(u'=1/t-2/(e^{2t}-1)>0\) 及 \(u''=1/\sinh^2t-1/t^2<0\)，有 \(tu'(t)\le u(t)\)。利用 \(\coth(u/2)>2/u\) 得
\[
 uK(u)> t/\sinh t+u/2-1 .
\]
当 \(0<t\le2\)，有 \(t/\sinh t\ge1-t^2/6\)，由 \((2j+1)!\ge6^j\) 求和可见。又 \(u\ge t-t^2/6\)，因为 \((2j+1)!\ge6^j j!\) 给出 \(\sinh t/t\le e^{t^2/6}\)。故右端至少为 \(t/2-t^2/4\ge0\)。

当 \(t\ge2\)，有 \(u>\log(2t)\)。在 \([2,5/2],[5/2,3],[3,4]\) 上分别用右端点估计递减的 \(t/\sinh t\)，用左端点估计 \(\log(2t)/2\)，两项之和分别大于 \(1.10,1.10,1.04\)。在 \(t\ge4\) 时仅第二项已大于 1。

在零点 \(u=t-t^2/6+O(t^4)\)，从而 \(K(0+)=2/3\)。在无穷远 \(K(+\infty)=1\)。所以正核有两个正常数界，上述差分一致地与 \(\operatorname{Beta}(N,h+1)\) 同阶。
