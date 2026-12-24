# 有理候选值下同时修正局部分支的最小高度

给定 \(b\in\mathbb Q^\times\)，对 \(p\ge5\) 取
\[
 \ell_{p,b}(x)=\log_p x+(p-1)(\gamma_p-b)v_p(x).
\]
这里用[局部公式](gamma_dwork_report_zh.md)中的 \(\gamma_p\in p\mathbb Z_p\)。排除 2、3 及 \(b\) 的分子分母素因子得到有限例外集 \(S\)。对 \(p\notin S\) 有
\[
 \ell_{p,b}(x)\in p\mathbb Z_p\quad\Longleftrightarrow\quad v_p(x)\in p\mathbb Z.
\]

考虑[有理参数递推](gamma_dwork_recurrence_zh.md)给出的样本
\[
 Y_n=a^n\prod_{\alpha}(\alpha)_n^{c_\alpha},\quad
 a\in\mathbb Q^\times,\quad \alpha\in(0,1]\cap\mathbb Q,\quad
 D=\sum_\alpha c_\alpha ,
\]
所有指数为固定整数，参数集有限。对任意非零有理数 \(t=r/s\)，按既约分数定义 \(h(t)=\log\max(|r|,|s|)\)。则
\[
 \min_{\substack{t\in\mathbb Q^\times\\
 \ell_{p,b}(tY_n)\in p\mathbb Z_p\ (p\notin S)}}
 h(t)=\tfrac12 |D|\, n(\log n-\log\log n)+O(n).
\]
对任意固定增大的有限例外集结论仍成立。因子 \(D\) 正好也是复端对数导数中 \(-\gamma\) 的系数，由有理参数的 digamma 公式得到。

## 证明

令 \(M\) 为最大参数分母，取足够大的常数 \(C\)，使 \(C^2>M+2|D|+2\)。当 \(n\) 足够大，所有 \(p>C\sqrt n\) 避开固定坏素数和 \(a\) 的分子分母。每个 \((\alpha)_n\) 在这样的素数处赋值是 \(n/p+O(1)\)，因为分子等差数列中每 \(p\) 项恰有一项为 \(p\) 的倍数，且没有任何一项达到 \(p^2\)。故
\[
 w_p=v_p(Y_n)=Dn/p+O(1),\qquad |w_p|<p/2.
\]
对 \(p>Mn\) 的这些赋值为零。由素数的 Mertens 估计和 Chebyshev 界，
\[
 \sum_{p>C\sqrt n}|w_p|\log p
 =\tfrac12|D|n\log n+O(n).
\]
若 \(D>0\)，负部的加权总量为 \(O(n)\)，因为每项负部有统一常数界。\(D<0\) 时相反。

上界取所有大素数处 \(v_p(t)=-w_p\)。在 \(p\le C\sqrt n\) 且 \(p\notin S\) 处取 \(-w_p\bmod p\) 的绝对值最小代表，总代价至多
\(\sum_{p\le C\sqrt n}p\log p=O(n)\)。其余处取零。

下界须考虑分子与分母互相平衡时可能节省的高度。只需处理 \(D>0\)，负值时把 \(Y_n,t\) 同时取逆。设 \(t\) 的高度不超过已得上界。在 \(p>C\sqrt n,\ w_p>0\) 处，若未取 \(-w_p\)，就至少付出 \(p/2\) 的绝对赋值。记这些素数为 \(E\)，则
\[
 \sum_{p\in E} p\log p\le4h(t)=O(n\log n).
\]
对 \(p>\sqrt{n\log n}\) 的这部分素数有 \(n/p\le p/\log n\)，故损失的 \(\sum w_p\log p=O(n)\)，其中常数误差只须在 \(p\le Mn\) 求和。较小的区间 \(C\sqrt n<p\le\sqrt{n\log n}\) 中总损失由 Mertens 估计为 \(O(n\log\log n)\)。更精确地，只在 \(p>\sqrt{n\log n}\) 求和，得分母对数下界
\[
 Dn(\log(Mn)-\log\sqrt{n\log n})-O(n)
 =\tfrac12 Dn(\log n-\log\log n)-O(n).
\]

改进上界时取 \(x=c\sqrt{n\log n}\)，常数 \(c>0\) 充分小。在 \(p\le x\) 处取 \(-w_p\bmod p\) 的最小非负代表（例外处取零），分子贡献至多 \(\sum_{p\le x}p\log p\le 2c^2 n\log n\)。在 \(p>x\) 取 \(-w_p\)，分子贡献 \(O(n)\)，分母贡献
\[
 Dn(\log(Mn)-\log x)+O(n)
 =\tfrac12 Dn(\log n-\log\log n)+O(n).
\]
取 \(2c^2<D/2\) 即得上界。若 \(D=0\)，最初的粗上界已经足够。

## 解释

普通阶乘的高度为 \(n\log n+O(n)\)。若有一个与复端候选值相容的算术比较能给出高度仅 \(O(n)\) 的统一有理修正，就与上式冲突。尚未从 \(\gamma=b\) 构造出这种修正。直接取 \(t=1/Y_n\) 总能满足局部要求，代价可达 \(n\log n\) 量级。

## 普通阶乘的线性项

令 \(H_n\) 是 \(Y_n=n!\) 时的最小高度，\(L=\log n,\ X=\sqrt{nL}\)。有
\[
 H_n=\tfrac12 n(L-\log L)+(\gamma-1)n+o(n).
\]
先令 \(w_p=v_p(n!)\)，\(R(x)=\sum_{p>x} w_p\log p\)。对 \(x\asymp X\) 一致有
\[
 R(x)=n(\log n-\log x+\gamma-1)+o(n).
\]
因为 \(w_p=n/(p-1)+O(\log n/\log p)\)，小素数的累计误差为 \(O(x)\)。而
\[
 \sum_{p\le x}\frac{\log p}{p-1}=\log x-\gamma+o(1).
\]
为核对常数，设 \(\Lambda\) 为 von Mangoldt 函数。用
\(\log(\lfloor x\rfloor!)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor\)，
素数定理给出
\[
 \frac1x\sum_{d\le x}\Lambda(d)\{x/d\}
 \longrightarrow\int_0^1\{1/t\}\,dt=1-\gamma .
\]
被积函数有界且 Riemann 可积，最后一式分段积分即可。与 Stirling 公式合并得 \(\sum_{d\le x}\Lambda(d)/d=\log x-\gamma+o(1)\)。补上 \(p\le x\) 的高幂尾项为 \(o(1)\)，因为 \(j\ge2\) 的总级数绝对收敛。

上界固定 \(0<c<1\)，对 \(p\le cX\) 取非负修正，其分子对数至多
\(\sum_{p\le cX}p\log p\sim c^2 nL/2\)，小于分母对数 \(R(cX)\)。先令 \(n\to\infty\) 再令 \(c\uparrow1\)。

下界令修正的分子、分母对数为 \(P,Q\)。取 \(\rho=1/L\)，则
\(h(t)\ge\rho P+(1-\rho)Q\)。对 \(2\sqrt n<p\le n\)，有 \(0<w_p<p\)，故右侧至少为
\[
 \sum_{2\sqrt n<p\le n}
 \left(\min(\rho p,w_p)-\rho w_p\right)\log p .
\]
在 \(p>X\) 时最小值为 \(w_p\)。在 \(2\sqrt n<p\le X\) 时它与 \(\rho p\) 相差至多 1，由 \(w_p=\lfloor n/p\rfloor\) 即得。故下界为
\[
 R(X)+\rho\sum_{2\sqrt n<p\le X}p\log p-\rho R(2\sqrt n)+o(n)
 =R(X)+o(n).
\]
这里 \(R(2\sqrt n)=nL/2+O(n)\) 由同一小素数估计得出。上下界一致。这个线性项的推导已使用定义 \(\gamma\) 的调和极限，尚未给出它的算术性质。

## 有限样本的上下界

写 \(r_p=w_p\bmod p\) 取最小非负代表，去掉例外素数与 \(r_p=0\) 的项。只需在 \(v_p(t)=-r_p,p-r_p\) 中选择。按 \(r_p/p\) 递减排序，从全取负开始逐项改成正数。在首次令分子不小于分母的步骤之前，记分子分母为 \(A,B\)，当前素数与余数为 \(p,r\)。则
\[
 A^{r/p} B^{1-r/p}\le e^{H_n}
 \le\min(B,Ap^{p-r})
 \le A^{r/p} B^{1-r/p}p^{r(p-r)/p}.
\]
第一步用权重 \(\rho=r/p\) 对分子、分母对数加权，前面已改成正数的各项与剩下各项都取到了逐项最小值。最后一步在 \(B/A=p^{p-r}\) 处损失最大。若无项则最小高度为零。

[整数核验](verify_gamma_dwork_repair.py)在 \(1\le n\le53\) 穷举检查上述不等式。较大的浮点样本只演示去掉主项后的变化，未控制 \(o(n)\) 的符号，不能用作 \(\gamma\) 的上下界。
