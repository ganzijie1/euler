# 消去对数时额外出现的素因子

沿用[Gregory 截断](gamma_cm_gregorysmall_zh.md)及[相邻分母比](gamma_cm_gregoryradix_zh.md)。令 \(N=n+1\ge4\)，\(S_a\) 为 \(C(X)=X^{a-1}\) 时的截断值。记
\[
 V_a=S_a-S_1=\sum_{j=1}^{a-1}(-1)^j\binom{a-1}j T_j,\qquad
 D_*=\operatorname{lcm}_{ab\le N}\operatorname{den}(V_{ab}-V_a-V_b).
\]
这里 \(D_1=\operatorname{lcm}_a\operatorname{den}(V_a)\)，由三角矩阵可逆得到。若整系数 \(C\) 消掉对数且 \(C(1)=L\)，则 \(S\) 在模 1 下恰好遍历
\[
 LT_0+D_*^{-1}\mathbb Z\pmod1 .
\]
因为写成自由符号 \(e_a\) 后，消去 \(e_{ab}-e_a-e_b+e_1\) 即只剩 \(e_1\) 和素数的符号，对数条件再消去各素数系数。因此使 \(S\) 为整数的最小正 \(L\) 为 \(\operatorname{den}(D_*T_0)\)。

**第一段结论。** 对奇素数 \(p\) 及 \(4\le N\le p^2\)，
\[
 v_p(D_1/D_*)={\bf1}_{N=p(p-1)+1}.
\]
在例外长度处 \(v_p(D_1)=p,\ v_p(T_0)=-p-1\)，故消去对数后 \(L\) 必须含 \(p^2\)，恰比只要求截断整性多一层。

## 周期性

写 \(A(z)=-\log(1-z)/z,\ B=1/A,\ w=1-(1-z)^p\)。由
\[
 B(z)((1-z)^p-1)=-pzB(w)
\]
知 \(V_{a+p}-V_a\) 在 \(p\) 处整。事实上 \([z^j]B(w)\) 的赋值至少为 \(-\lfloor j/(p(p-1))\rfloor\)，由 \(w\in pz\mathbb Z[z]+z^p\mathbb Z[z]\) 逐项展开。截断时第 \(i\) 项还要除以 \(i\)。在 \(i<p^2\) 时 \(v_p(i)\le1\)，而 \(i>p(p-1)\) 时 \(p\nmid i\)，故成立。

设 \(e=v_p(D_1)>0\)。若有额外损失，则 \(h(a)=p^eV_a\bmod p\) 非零且满足 \(h(ab)=h(a)+h(b)\) 对 \(ab\le N\) 成立。当 \(N\ge p(p-1)\) 时，取 \(pa,\ 1\le a<p\)，由周期性知 \(h(a)=0\)。同一推理在损失至少两层时适用于模 \(p^2\)。当 \(N=p^2\) 时还可取 \(p^2\)，于是 \(h(p)=0\)，排除损失。

## 首层系数

\(n<p\) 时 \(D_1\) 在 \(p\) 处为单位。设 \(kp\le n<(k+1)p,\ 1\le k\le p-1,\ n<p^2-1\)。由 [最大赋值规则](gamma_cm_gregoryhalf_zh.md)，
\[
 p^{k+1}T_j\equiv0\quad(j>k),\qquad
 p^{k+1}T_k\equiv (-1)^k(1/k+{\bf1}_{n=(k+1)p-1})\pmod p .
\]
第二项来自末项 \(i=(k+1)p-1\)，与 \(i=kp\) 并列时直接相加。故 \(e=k+1\)，且 \(h(a)\) 为次数恰为 \(k\) 的多项式。若 \(k=1\)，用 \(2\cdot2\) 即矛盾。若 \(2\le k\le p-2\)，则 \(h(2a)-h(a)-h(2)\) 对全部模 \(p\) 剩余类为零。更一般可对 \(1\le b\le k\) 代入 \(ba\)，故令 \(a=0\bmod p\) 得 \(h(b)=0\)。已有 \(1,\ldots,k\) 共 \(k\) 个根，取 \(b=2\) 及 \(a=\lfloor k/2\rfloor+1\) 即得到第 \(k+1\) 个不同根，因为 \(k<2a\le k+2\le p\)。

还须处理 \(k=p-1\)。
## 唯一例外与第二层

设 \(k=p-1,\ n=p(p-1)+t,\ 0\le t\le p-2\)。此时 \(e=p\)。写 \(A_*=A-z^{p-1}A(z^p)/p\)，只保留 \(p\nmid i+1\) 的整系数。展开
\[
 B(z)=\sum_{\ell\ge0}(-1)^\ell p^{-\ell}
 z^{\ell(p-1)}A(z^p)^\ell A_*^{-\ell-1}.
\]
对 \(1\le j\le p-2\)，在 \(p^pT_j\) 中，\(i=p(p-1)\) 这一项模 \(p\) 为零，因为需取 \(A_*^{-p}\) 的 \(p-1-j\) 次系数。更小的下标也不贡献。其后 \(t\) 项仅当 \(i\ge p(p-1)+j\) 才可能贡献。故 \(t>0\) 时 \(p^pT_t\equiv-1/t\ne0\bmod p\)，违背 \(h(1)=\ldots=h(p-1)=0\) 的三角反演。

当 \(t=0\)，恰有 \(h(a)=-{\bf1}_{p\mid a}\)，由 \(p^pT_{p-1}\equiv-1\) 及 Lucas 公式得到。因 \(N<p^2\)，这满足对数加法，故确有损失。同时 \(T_0\) 的赋值由唯一最大位置直接得到。

若再损失一层，则 \(p^p T_{p-2}\equiv0\bmod p^2\)。实际上
\[
 p^{p-1}T_{p-2}\equiv-1/2\bmod p .
\]
只有 \(i=n,n-1,n-p\) 能贡献。末两项分别给出 \(-1,1/2\)。第一项需要 \(p^{p-2} B_{(p-1)^2+1}\)，展开中 \(\ell=p-1\) 给出 \(-1/2\)，而 \(\ell=p-2\) 给出
\[
 -[z^p]A(z^p)^{p-2}A_*^{1-p}
 \equiv-((p-2)/2+1-1/2)=1/2 .
\]
这里 \(A_*^{1-p}\equiv A_*(z)/A_*(z^p)\)。两项相消，得到矛盾。
