# 局部整性所需的高度和判别式

沿用[数域修正问题](gamma_dwork_degree_zh.md)的全部嵌入条件，令
\[
 \Delta(K)=\frac{\log|\operatorname{disc}(K)|}{[K:\mathbb Q]},
 \qquad H_J=\sum_{j=1}^J\frac1j.
\]
每个固定正整数 \(J\) 都满足
\[
 \inf_{K,t}\{h(t)+J\Delta(K)\}=nH_J+o_J(n).
\]
取下确界时允许任意数域。于是 \(h(t)=O(n)\) 和 \(\Delta(K)=o(n)\) 无法同时成立，即使不控制数域次数。

## 下界

记 \(w_p=v_p(n!)\)。在 \(p\notin S\) 的一个局部嵌入上，设分歧指数为 \(e\)，\(y=v_p(t)\) 采用 \(v_p(p)=1\) 的归一化。若 \(e<p-1\)，则
\[
 e(y+w_p)\in p\mathbb Z .
\]
事实上 \(u=(t n!)^e p^{-e(y+w_p)}\) 是单位。除去 Teichmüller 部分后，主单位与 1 的差赋值至少 \(1/e>1/(p-1)\)，所以标准对数有正赋值。由 \(e\ell_{p,b}(t n!)=\log_p u+(p-1)(\gamma_p-b)e(y+w_p)\) 得所需整除性。

[Serre《局部域》第三章](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Local.pdf#page=65) 的不同理想指数界给出局部判别式代价至少为 \(1-1/e\)，此处按局部次数除过。对全部嵌入取平均，再乘以 \(\log p\) 求和即得全局下界。高度同样控制负赋值部分。

固定 \(0<\varepsilon<1\)，仅取 \(\varepsilon n<p\le n\)。在这些素数上 \(w_p=\lfloor n/p\rfloor\le1/\varepsilon\)。用 \(\eta=n^{-1/4}\)，高度至少为局部量
\[
 (1-\eta)\max(-y,0)+\eta\max(y,0)
\]
按嵌入平均并加权求和的结果，因为正负部分各自的总量均不超过高度。若 \(e\ge\sqrt n\)，则判别式项已给出 \(J-O_J(n^{-1/2})\)。若 \(e<\sqrt n\)，由上面的整除性可知，或 \(y=-w_p\)，或 \(|y|\ge p/e-w_p\)，后者即使乘以 \(\eta\) 也趋于无穷。因此两种代价之和至少是 \(\min(w_p,J)-o_{\varepsilon,J}(1)\)。

由素数定理，记 \(\vartheta(x)=\sum_{p\le x}\log p\)，则
\[
 \sum_{p\le n}\min(\lfloor n/p\rfloor,J)\log p
 =\sum_{j=1}^J\vartheta(n/j)=nH_J+o_J(n).
\]
删去的小素数损失至多 \(J\vartheta(\varepsilon n)\)。先令 \(n\to\infty\) 再令 \(\varepsilon\downarrow0\)。

## 达到下界

取 \(x=n/J\)，令 \(n^2\le d<2n^2\) 是二次幂。对 \(p\le x\) 取 \(a_p\) 为 \(-dw_p\bmod p\) 的绝对值最小代表，设
\[
 z=\prod_{p\le x}p^{a_p},\quad
 t=z^{1/d}\prod_{x<p\le n}p^{-w_p},\qquad K=\mathbb Q(z^{1/d})
\]
取正实根。按开根判据，全部局部条件都成立。第一因子的高度为 \(O(x^2/d)=O(1)\)，故
\[
 h(t)\le \sum_{x<p\le n}w_p\log p+O(1).
\]
在奇素数处，根式扩张在 \(z\) 为单位处非分歧，且全部奇素数处至多温和分歧。这可在局部先加入 \(d\) 次单位根，再开 \(d\) 次根，前一步非分歧，后一步的次数为二次幂。在 2 处不同理想指数至多 \(e-1+e v_2(e)\)，由最大非分歧子域上素元的 Eisenstein 多项式求导得到，各非零项的赋值模 \(e\) 两两不同。因 \(e\le d\)，有
\[
 \Delta(K)\le\vartheta(x)+O(\log d).
\]
在 \(p\le x\) 有 \(\lfloor n/p\rfloor\ge J\)，在 \(p>x\) 有 \(w_p=\lfloor n/p\rfloor<J\)（\(n\) 充分大）。合并即得上界。

## 尚缺的算术输入

若有理由使非零有理候选值对应的修正满足 \(h(t)\le Cn\) 和 \(\Delta(K)=o(n)\)，取 \(H_J>C\) 就有矛盾。这里的修正本身是为检验分支所引入的附加条件。尚未从复端关系或周期轨道定理推出这种修正。

## 随样本增长的权重

记上面的下确界为 \(I(n,J)\)，\(P=\sqrt{n\log n}\)。一致地对 \(1\le J=o(n/P)\) 有
\[
 I(n,J)=\sum_{p\le n}\min(\lfloor n/p\rfloor,J)\log p+O(JP).
\]
上界直接沿用前文，\(x=n/J>P\)，误差 \(O(1+J\log n)\)。

下界取 \(\eta=2J/P\)，仅考虑 \(P<p\le n\)。写 \(w=\lfloor n/p\rfloor\)。局部加权高度与判别式之和至少为
\[
 \min(w,J)-\eta w-2Jw/p.
\]
证明如下。当 \(e\ge p-1\) 或 \(e\ge p/w\) 时，判别式项已经足够。其余情形有 \(y=-w+kp/e\)，\(k\) 为整数。若 \(k\le0\)，负赋值项至少为 \((1-\eta)w\)。若 \(k\ge1\)，则两项合计至少为
\[
 \eta(p/e-w)+J(1-1/e)=J-\eta w+(\eta p-J)/e\ge J-\eta w.
\]
故各处成立。小素数损失 \(O(JP)\)。求和时用 \(\sum w_p\log p=\log(n!)\) 及 \(p>P\)，余下两项损失也为 \(O(JP)\)。

若另有 \(J\to\infty\)，则
\[
 I(n,J)=n(\log J+\gamma)+o(n).
\]
因为精确和为 \(J\vartheta(x)+T(x)\)，由素数定理和[普通阶乘的线性项](gamma_dwork_repair_zh.md)所用的部分和公式，在 \(x\to\infty,\ x=o(n),\ x>P\) 时分别为 \(n+o(n)\) 及 \(n(\log J+\gamma-1)+o(n)\)。

对任意 \(\log n\ll B=o(n)\) 且 \(B/P\to\infty\)，在 \(\Delta(K)\le B\) 的限制下还可推出
\[
 \inf h(t)=n(\log(n/B)+\gamma-1)+o(n).
\]
下界取 \(J=\lfloor n/B\rfloor\) 并减去 \(JB\)。上界在构造中取 \(x=cB\)，\(0<c<1\) 固定，得到 \(\Delta(K)\le cB+o(B)\)，且 \(h(t)\le T(cB)+O(1)\)。最后令 \(c\uparrow1\)。
