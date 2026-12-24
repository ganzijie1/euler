# 两个幂次在单位根处相等带来的高度下界

固定 \(1\le d<e,\ g=e-d,\ \theta=x\partial_x\)。令
\[
 \widehat F_m=\sum_{j\ge0}(-1)^j j! x^{-mj},\quad
 q=\sum_{j=0}^N u_j x^j/\lfloor j/e\rfloor!,\quad
 p_m=[q\widehat F_m]_{\ge0}\quad(m=d,e).
\]
设 u 是非零整数向量。定义
\[
 A_m=x^{-m}e^{-x^m}p_m-q E_1(x^m),\qquad
 H=\max(1,\|q\|_1,\|p_d\|_1,\|p_e\|_1)
\]
其中多项式范数取普通系数绝对值之和。在正实轴使用 \(E_1\)。若
\[
 q\widehat F_m-p_m=O(x^{-n_m-1}),\qquad
 e A_d-d A_e=O(x^k)\quad(x\to0^+),
\]
且 \(0\le n_m,k\le N\)，记 \(s=\min(\lfloor n_d/d\rfloor,\lfloor n_e/e\rfloor)\)。则
\[
 n_d+n_e+k+g\max(0,s-\log H/\log N)
 \le N+O_{d,e}(N/\log N).
\]
在 \(eE_1(x^d)-dE_1(x^e)\) 中对数消掉，常数为 \(-(e-d)\gamma\)。若 \(\gamma\) 有理，以上所有消失条件都有有理系数。

## 有限处与复处

令
\[
 \mathcal D(q,p_m)=(\theta q,\theta p_m-m(1+x^m)p_m+m x^m q).
\]
写 \((q_j,p_{m,j})=\mathcal D^j(q,p_m)\)。则 \(\theta^j A_m\) 正是以这些多项式替换原式。形式余项满足
\[
 p_{m,j}-q_j\widehat F_m=(\theta-m(1+x^m))^j(p_m-q\widehat F_m).
\]
原始余项的 \(x^{-l}\) 系数由 \(u_i ((i+l)/m)!/\lfloor i/e\rfloor!\) 加符号组成，只取 \(m\mid i+l\) 的项。故在 \(l>n_m\) 时各项均能被 \(s!\) 整除，由连续整数乘积可知。且当 l 趋于无穷时，每个 p 处的赋值都趋于无穷。有限次迭代后仍然如此。

取 \(\zeta^g=1\)。因 \(\widehat F_d(\zeta)=\widehat F_e(\zeta)\) 在所有有限处成立，
\[
 p_{d,j}(\zeta)-p_{e,j}(\zeta)\in s!\,\mathcal O_{\mathbb Q(\zeta)} .
\]
也可以直接模 \(x^g-1\) 约化，两列之差的余式系数均在 \(s!\mathbb Z\)。每步普通系数范数增加至多 \(C_{d,e}N\) 倍，对 \(j\le N\) 成立。故只要 \(2H(C_{d,e}N)^j<s!\)，两列在所有这些点处相等。由阶乘估计，对
\(0\le j<r\) 成立，其中
\[
 r=\max(0,s-\log H/\log N)+O_{d,e}(N/\log N).
\]
取各点附近的 \(E_1\) 局部分支使 \(\zeta^d=\zeta^e\) 处两值相等。于是 \(A_d-A_e\) 在每点至少有 r 重零点。

## 次数比较

取 \(j=0,1,2\) 的三行 \((q_j,p_{d,j},p_{e,j})\) 的行列式。它乘上一个非零函数即为 \(q,A_d,A_e\) 的 \(\theta\)-Wronski 行列式。这三个函数在正实轴按无穷远增长率线性无关，因为每个形式余项都有首项，理由同[混合插值](gamma_cm_dickmanpairmixedtwo_zh.md)。因此行列式是非零多项式。

在无穷远减列，次数至多 \(N-n_d-n_e+O_{d,e}(1)\)。在零点使用 \(e A_d-d A_e\) 换列，其 q 系数中的对数消掉，余下两列仍取多项式 q 和 \(p_d\)。由于换列乘数为 \(-d x^{-e}\exp(-x^e)\)，多项式行列式在零点至少消失 k 阶。每个 \(\zeta\) 处用 \(A_d-A_e\) 换列至少贡献 \(r-2\) 阶。比较次数即证。
## 假设有理后可得到的上界

写 \(x_0=n_d/N,\ y=n_e/N,\ \delta=1-x_0-y-k/N,\ w=1/d-1/e\)。固定这些比例（取整不影响主项），设 \(\delta>0\)。若 \(\gamma\) 有理，任取
\[
 h>w,\qquad \delta h>w(1-y^2)/2
\]
都可以找到 \(\log H\le (h+o(1))N\log N\) 的非零解。

具体地，令每个 \(u_j\) 从 0 到 \(\lfloor N^{hN-w\max(j,yN)}\rfloor\) 中取值。单项对 \(p_m\) 第 i 次系数的贡献乘 \(\lfloor i/e\rfloor!\) 后为
\[
 \pm u_j\,\frac{((j-i)/m)!\lfloor i/e\rfloor!}{\lfloor j/e\rfloor!}
\]
其中 \(j\ge i,\ j\equiv i\bmod m\)。分母整除一个至多 N 阶的二项式系数，因为分子中的两个阶乘下标之和至少是分母阶乘下标。绝对值至多 \(e^{O(N)}N^{hN}\)，在 \(m=e\) 时再减去 \(wyN\) 的 N 次幂指数。因此 H 符合要求。

负次 \(x^{-l}\) 的方程除以 \(\lfloor l/m\rfloor!\)，用相同估计得整数输出，d 和 e 两组的高度指数分别为 \(hN,(h-wy)N\)。零点方程从指数 \(-e\) 到 \(k-1\)，第 l 项乘 \(\lfloor(l+e)/e\rfloor!\)，所有分母由 \(e^{O(N)}\) 大小的公分母清除。事实上指数幂级数卷积出现的阶乘比至多额外带一个 \(N+O(1)\) 量级的分母，剩余分母来自调和因子、上述二项式系数和假设固定的 \(\gamma\) 分母。零点各方程高度指数至多 \(hN+O(N/\log N)\)。输入总数和可能输出总数的对数除以 \(N^2\log N\)，前者为 \(h-w(1+y^2)/2+o(1)\)，后者至多 \((1-\delta)h-wy^2+o(1)\)。取差即得所求。

## 当前缺口

记 \(v=\min(x_0/d,y/e)\)。要由上述两界推出矛盾需 \(h<v-\delta/g\)，但
\[
 \delta(v-\delta/g)\le gv^2/4\le w x_0y/4 < w(1-y^2)/2 .
\]
因此这一套抽屉估计仍有损失，不能由它证明 \(\gamma\) 无理。


