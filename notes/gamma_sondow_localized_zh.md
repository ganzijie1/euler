# 正积分的次数压缩可以去掉对数损失

沿用[正端点分子](gamma_sondow_positivecorner_zh.md)和[第一次压缩](gamma_sondow_positivecompress_zh.md)的记号。对一切充分大的 \(N\)，存在整系数多项式 \(F(x,y)\)，两变量次数各不超过 \(N\)，开单位正方形内严格为正，对数完全消去，且
\[
 0<I(F)=B_h\gamma-R\le e^{-cN^{2/3}},\qquad D_NR\in\mathbb Z,
 \qquad h=\lfloor\epsilon N^{2/3}\rfloor .
\]
关键是把逼近误差集中在 \(1-t\ll h^2/N^2\) 的范围内，最后单独对控制误差的多项式取整。

## 带权逼近

取 \(K=\lfloor N/8\rfloor,\ L=\lfloor K/(32h)\rfloor,\ v=1-t=\sin^2(\theta/2)\)。以下 \(C_i\) 都是绝对常数。给定 \(0\le d\le hL^2\)，将
\[
 t^d=\sum_j a_j e^{ij\theta},\qquad a_j=4^{-d}\binom{2d}{d+j}
\]
的系数乘以截断函数 \(\chi\)。将区间 \(|j|\le\lfloor 3K/4\rfloor\) 的示性函数与整数区间 \([-L,L]\) 上的均匀概率卷积 \(4h\) 次即得 \(\chi\)。它偶对称，支集在 \([-K,K]\)，在 \([-K/2,K/2]\) 上等于一。将每次差分分配给一个均匀概率因子可得
\(\|\Delta^i\chi\|_\infty\le L^{-i}\) 对 \(i\le4h\) 成立。截断得到次数至多 \(K\) 的实多项式 \(P(t)\)。

为控制误差，设 \(\Delta a_j=a_j-a_{j-1}\)。当 \(d>K/2,\ 0\le s\le4h\) 时有
\[
 \sum_{|j|\ge K/3}|\Delta^s a_j|
 \le \frac{2^s}{\sqrt{\binom{2d+s}{s}}}\, \sqrt{2}e^{-c_0K^2/d}
 \le C_1^h L^{-s}.
\]
第一步取 \(2d+s\) 个独立等概率符号，记负号数为 \(X\)，前 \(s\) 个符号的积为 \(Y\)。展开生成函数得
\(\Delta^s a_j=2^s\mathbb E[Y\,{\bf1}_{X=d+j}]\)。
给定 \(X\) 后 \(Y\) 的条件期望等于所有 \(s\) 元子集的符号积的平均。这些积两两正交，故平均的二阶矩为 \(\binom{2d+s}{s}^{-1}\)。应用柯西不等式和二项尾界即可，因为 \(s=o(K)\)。第二步用 \(\binom{2d+s}{s}\ge(2d/s)^s\) 并最大化 \(z^{s/2}e^{-c_0z}\)，其中 \(z=K^2/d\)。\(s=0\) 时直接用尾界。

对 \(a(1-\chi)\) 作 \(4h\) 阶差分。乘积公式中每项涉及的平移不超过 \(4h\)，所以只用到上式的尾部。于是差分的一范数至多 \(C_2^h L^{-4h}\)。若 \(d\le K/2\) 则没有截断误差。由 \(|1-e^{i\theta}|=2\sqrt v\) 以及系数和界得到
\[
 |t^d-P(t)|\le C_3^h(1+L^2v)^{-2h}.
\]

## 恢复端点系数

取 \(r=1-1/L\)，用实多项式
\[
 B(v)=\left|\frac{\sum_{j=0}^{L-1}r^j e^{ij\theta}}{\sum_{j=0}^{L-1}r^j}\right|^2.
\]
几何级数给出 \(B(0)=1,\ B(v)\asymp(1+L^2v)^{-1}\) 于实区间，次数小于 \(L\)。对小的固定 \(\delta>0\)，在复圆盘 \(|v|\le\delta/L^2\) 上有 \(|B-1|\le1/2\)。事实上取 \(\theta=2\arcsin\sqrt v\)，则 \(|\theta|\le3\sqrt\delta/L\)，将模平方按正负频率之积延拓，各指数项与一相差 \(O(\sqrt\delta)\)。同一圆盘上 \(|P|\le e^{3K\sqrt\delta/L}\)，且 \(|t^d|\le e^{\delta h}\)。

把 \(P\) 改成
\[
 P_* =P+B^{3h}\left[\frac{t^d-P}{B^{3h}}\right]_{<h},
\]
方括号表示在 \(v=0\) 截取次数小于 \(h\) 的项。柯西估计给出括号内第 \(j\) 项系数的绝对值至多 \(C_4^h L^{2j}\)。所以修正后次数仍至多 \(K\)，误差界仍成立，允许更换绝对常数。前 \(h\) 个系数已经是整数。把其余部分除以 \(v^h\)，按 \(t\) 的幂取最近整数，再乘回。所得整数多项式 \(Q_d\) 满足
\[
 Q_d(1)=1,\qquad |Q_d-t^d|\le C_5^h(1+L^2v)^{-2h}+(K+1)v^h.
\]

## 取整与积分

取 \(m=2^b\in[C h^2,2C h^2]\)，\(A=2^a\in[N/16,N/8]\)。先固定大常数 \(C\)，再把 \(\epsilon\) 取得足够小，使 \(m\le hL^2\)。令
\[
 U=(b+1)t^m-bt^{2m}=t^A+V(t)-V(t^2),\qquad
 V=bt^m-\sum_{i=a}^{b-1}t^{2^i}.
\]
在 \(V\) 中以 \(t^A Q_{j-A}\) 替代 \(t^j\)，记结果为 \(\widetilde V\)，相应得到 \(\widetilde U\)。因 \(\widetilde V(1)=a\)，质量为一，对数和为 \(\log A-a\log 2=0\)。用 \(1-t^2\in[v,2v]\) 和 \(0<F_h\le2v^h\)，有
\[
 B_h F_h|\widetilde U-U|/t\le t^{A-1}v^h S(t),\qquad
 S=B_h C_6^h(B(v)^{2h}+v^h).
\]
这里 \(C_6\) 可取绝对常数，因 \(bK\le 2^h\) 对充分大的 \(N\) 成立。将 \(S\) 按 \(t\) 的幂取最近整数后加 \(N\)，得到 \(S\le S_*\le S+2N\)，因为次数小于 \(N\)。取
\[
 F=B_h F_h\widetilde U/t+t^{A-1}v^h S_*.
\]
次数各至多 \(2(A+K)+2h+2hL\le N\)。第二项只含 \(t\) 且在一处消失，故不影响质量或对数。逐点有 \(F\ge B_h F_h U/t>0\) 于开正方形，并且差值至多 \(2t^{A-1}v^h(S+N)\)。

对纯对角项积分即除以 \(v\) 后对 \(t\) 积分。代换 \(z=L^2v\)，使用 \(\int_0^\infty z^{h-1}(1+z)^{-2h}dz\le1\)，得到
\[
 I(F)\le
 \frac{2B_h(b+1)(h-1)!}{m^h}
 +B_h C_7^h\left(L^{-2h}+\frac{(2h-1)!}{A^{2h}}\right)
 +\frac{2N(h-1)!}{A^h}.
\]
由 \(B_h\le(C_8 h)^h\)，首项由充分大的 \(C\) 压至 \(e^{-h}\) 以下。中间两项之和至多 \((C_9h^3/N^2)^h\)，由充分小的 \(\epsilon\) 压至 \(e^{-h}\) 以下。末项为 \(e^{-\Omega(h\log N)}\)。至此得到所述界。

若 \(\gamma\) 有理，则其分母最终整除 \(B_h\)，所以 \(\operatorname{den}(R)\ge 1/I(F)\)。现有上界 \(D_N\) 仍允许这种增长。
