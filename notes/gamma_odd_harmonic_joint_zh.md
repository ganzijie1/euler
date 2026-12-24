# 缩短支撑后质量与调和和的联合取值

取整数 \(m\ge144,\ N\ge m(2\sqrt m+2)\)，令
\[
 T=\prod_{\sqrt N<p\le m,\ p\text{ 素数}}p^{\lfloor(m-1)/(p-1)\rfloor},
 \qquad D=\operatorname{lcm}(1,3,\ldots,2N-1).
\]
若 \(N\) 为素数且 \(2N-1\) 是素数幂，令 \(D'= \operatorname{lcm}(1,3,\ldots,2N-3)\)，其余情况 \(D'=D\)。

记 \(G(i)=2H_{2i}-H_i,\ b_m=2m-1-s_2(m-1)\)。对整数 \(w_1,\ldots,w_N\) 要求
\[
 \sum_i w_i i^j=0\quad(1\le j<m),\qquad \sum_i w_i\log(4i)=0.
\]
则全部可取的有序对恰为
\[
 \left(\sum_i w_i,\ \sum_i w_i G(i)\right)
 \in T\mathbb Z\times \frac{2^{b_m}}{D'}\mathbb Z .
\]
这里的右侧两个坐标可以独立指定。以下为推导，沿用[差分格](gamma_odd_harmonic_lattice_zh.md)和[最小支撑上的取值](gamma_odd_harmonic_image_zh.md)的记号。

若 \(N\) 为素数，对数条件强制 \(w_N=0\)，先把 \(N\) 改为 \(N-1\)。这不影响 \(T\)，新奇数最小公倍数正好为 \(D'\)。以下用改后的合数 \(N\) 和对应的 \(D\)，仍有 \(N\ge24m\)，且 \(M=\lfloor(N-1)/m\rfloor\ge2\sqrt m\)（由原下界的余量）。必要性见差分格。

## 消去已知的素数整除条件

从各行 \(\binom ij\ (0\le j<m),\ v_p(i)\ (p\le N)\) 出发，列为 \(1\le i\le N\)。对每个 \(\sqrt N<p\le m\)，令
\[
 I_p(i)=\mathbf1_{p\mid i},\quad d_j=\Delta^j I_p(0),\quad
 s=\lfloor(m-1)/(p-1)\rfloor,\quad J=(s+1)(p-1).
\]
该素数行在列范围内就是 \(I_p\)，将它换为
\[
 g_p(i)=p^{-s}\left(I_p(i)-\sum_{j<m}d_j\binom ij\right).
\]
它在所有非负整数上取整数值。事实上 \(d_j\) 是 \((X-1)^j\) 模 \(X^p-1\) 化简后的常数项，故对 \(j\ge1\) 有 \(v_p(d_j)\ge\lfloor(j-1)/(p-1)\rfloor\)。特别地，模 \(p\) 后 \(g_p\) 的 Newton 展开最高非零项正好为第 \(J\) 项。为看出等号，置 \(Y=X-1\)，在该群环中
\[
 Y^p=-pY U(Y),\qquad U(0)=1,\quad U\in\mathbb Z[Y].
\]
于是 \(Y^J=(-p)^sY^{p-1}U(Y)^s\)，除以 \((-p)^s\) 后模 \(p\) 只余 \(Y^{p-1}\)，其常数项为 1。这里 \(m\le J< m+p\le2m\)。

若质量为 \(S\)，给定矩与对数条件后，替换行的目标恰为 \(-S/p^s\)。最后加入[调和行](gamma_odd_harmonic_image_zh.md)
\[
 R(i)=D\,2^{-b_m}\left(G(i)-\sum_{j<m}\binom ij\Delta^j G(0)\right).
\]
只须证明替换后的矩阵在每个素数特征 \(\ell\) 下满行秩。

## 不含调和行的关系

模 \(\ell\) 时，所有 \(p\ne\ell\) 的替换都可逆。令
\[
 F(i)=f(i)+c\,g_\ell(i),\qquad
 f(i)=\sum_{j<m}a_j\binom ij .
\]
仅当 \(\sqrt N<\ell\le m\) 时保留第二项。行关系意味着 \(F\) 在 \(ab\le N\) 上满足 \(F(ab)=F(a)+F(b)\)。这里同时处理只在 \(ab<N\) 上有加性的情况，以便于下文使用。

对 \(1\le a\le M\)，\(F(ab)-F(b)\) 是关于 \(b\) 的次数低于 \(m\) 的整数值多项式模 \(\ell\)。在有替换项时，\(\ell>\sqrt N\) 且 \(\ell\le m\) 推出 \(M<\ell\)，故 \(I_\ell(ab)=I_\ell(b)\)，除法后多项式仍取整数值。由前 \(m\) 个正整数上的加性，插值得到该差恒为 \(F(a)\)，取 \(b=0\) 得 \(F(a)=0\)。因此
\[
 F(ab)=F(b)\qquad(a\le M,\ b\ge0).
\]

当 \(\ell\le M\)，反复乘以 \(\ell\) 及 Lucas 公式给 \(F=F(0)=F(1)=0\)。当 \(\ell>M^2\)，由[互素比值的根数](gamma_odd_harmonic_support_zh.md)，通常多项式 \(F\) 至少有 \((2-\pi^2/6)M^2>m\) 个根，仍恒为零。

对 \(M<\ell\le M^2\)，由[单位群生成论证](gamma_odd_harmonic_support_zh.md)，\(1,\ldots,M\) 生成模 \(\ell^2\) 的全部单位。这里 \(F\) 的 Newton 次数小于 \(2m<\ell(\ell-1)\)，故只依赖模 \(\ell^2\) 的剩余类。由乘法不变性，\(F\) 在单位上为零，在赋值恰为一处取同一值 \(u\)。又 \(F(\ell t)\) 模 \(\ell\) 是次数至多 \(\ell-2\) 的 \(t\) 的多项式，故 \(F(0)=u\)。因此 \(F=u I_\ell\) 在所有非负整数上成立。

若有替换项，由 \(I_\ell\bmod\ell\) 的 Newton 次数为 \(\ell-1<m\)，而 \(g_\ell\) 最高项为 \(J\ge m\)，得 \(c=0\)。在全部素数列上取值可知，缺少原 \(\ell\) 行时必有 \(u=0\)，因为其他素数行在 \(\ell\) 处均为零。无替换项时，若 \(\ell>m\)，前 \(m\) 个正整数上的取值迫使 \(F=0\)。否则 \(\ell^2\le N\)，由完整加性 \(F(\ell^2)=2F(\ell)\) 得 \(u=0\)。最后二项式行的独立性及素数列给出全部系数为零。只用严格不等式 \(ab<N\) 时，以上至少保证 \(F\) 在单位上为零。

## 加入调和行

模 2 时 \(R(i)\equiv\binom im\)，用 \(a=2\) 和 \(2(m+1)\le N\) 即可按上文消去。若奇特征下加入该行后有关系，则吸收低阶项并乘以单位，可设 \(F+h\) 满足完整加性，其中 \(h(i)=DG(i)\bmod\ell\)。特别
\[
 h(2b)-h(b)=F(2)+h(2)+F(b)-F(2b),\qquad 1\le b\le N/2.
\]
右端模 \(\ell\) 是次数低于 \(m\) 的整数值多项式，仍因替换项中指示函数相消。

当 \(\ell>2N-1\) 时用[清分母后的根数](gamma_odd_harmonic_image_zh.md)排除。否则记 \(L\) 为不超过 \(2N-1\) 的最大 \(\ell\) 幂。若 \(4m<L<2N-1\)，左侧前 \(m\) 项为零，第 \(\lceil(L+1)/4\rceil\) 项非零，与插值矛盾。若 \(L=2N-1\)，则 \(h\) 只在 \(N\) 处非零。由严格范围内的加性，\(F\) 在所有单位上为零。将合数 \(N=ab\) 分成两个大于 1 的因子，因 \(\ell\nmid N\)，三处均为单位，与完整加性矛盾。

最后设 \(L\le4m\)。置 \(q=\lfloor(m-1)/L\rfloor\)，取
\[
 b=\lceil(L+1)/4\rceil+tL,\qquad 0\le t\le q+1 .
\]
有 \(L>\sqrt{2N-1}\)，且 \(2\le b\le m+5L/4+1<N/2\)。又 \(\ell L>2N-1\) 给出 \(\ell>4(q+1)+1\)，因为 \(4(q+1)L+L\le4m+5L\le24m\)。对等式取后向差分并代入这些点。由 Lucas 公式，右端成为次数至多 \(q\) 的多项式 \(B(t)\)。左侧在 \(4b-3,4b-1\) 中恰有一项为 \((4t+1)L\)，且 \(2b-1\) 不是 \(L\) 的倍数，故为 \(2(D/L)/(4t+1)\)。于是
\((4t+1)B(t)-2(D/L)\) 有 \(q+2\) 个不同根却次数至多 \(q+1\)，在 \(-1/4\) 处又非零，矛盾。

这证明逐素数满行秩。由 Smith 标准形和替换行目标的整数性，得到所述联合取值。这个计算只刻画可解性，对所需权重大小及余项符号均未作保证。

