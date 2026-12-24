# 用整系数同余直接计算 Gregory 截断的分母主项

对任意固定非零整数多项式 \(C(Y)=\sum_b c_bY^{b-1}\)，设
\[
 A(z)=\sum_{j\ge0}z^j/(j+1),\quad q_j=[z^j]C(1-z)/A(z),\quad
 S=\sum_{j=1}^n q_j/j,\quad M_t=\sum_b c_b b^t .
\]
以下用有限同余重新证明[分母主项](gamma_gregory_factorial_zh.md)，并给出素数处的精确赋值公式。

## 一个系数块

对奇素数 p 写 \(e=p-1\)。对任意 \(H\ge0,\ 0\le l<e\) 有
\[
 (-p)^H q_{He+l}\equiv[z^l]C(1-z)A(z)^{-H-1}\pmod p .
\]
把 \(A\) 中的 \(z^e/p\) 单提出来，余下级数记作 B。每项 \(z^j/(j+1)\) 的次数至少为 \(e v_p(j+1)\)，而当 \(v_p(j+1)>0,\ j\ne e\) 时还要多出至少 e。因而逆级数展开时，若有效分母要达到 \(p^H\)，只能取 H 个 \(z^e/p\)，其余全为 p 整项。对 \(1/A\) 用 \(z^e/p\) 作几何展开得到 \((-1/p)^H z^{He}B^{-H-1}\) 的贡献，截取的剩余次数低于 e，故可把 B 换回 A。

写 \(k=eu+t,\ 0\le t<e\)，则 \(pk=e(pu+t)+t\)。由上式以及模 p 下次数小于 e 的部分 \(A^{pu}\equiv1\)，有
\[
 (-p)^{pu+t}q_{pk}\equiv [z^t]C(1-z)A^{-t-1}
 =(-1)^t M_t/t!=:D_t.
\]
这里最后的等式按留数换元 \(x=-\log(1-z)\) 得到。

## 求和时的进位

写 \(n=pk+a,\ 0\le a<p,\ k=eu+t\ge1\)，令 \(H=pu+t\)。假设
\[
 p\nmid kM_t,\qquad v_p(k-i)<i\quad(1\le i<k).
\]
则低于 pk 的 p 倍数 \(p(k-i)\) 在 S 中贡献的赋值至少为
\(-(H-i)-1-v_p(k-i)\ge-H\)。

若 \(a+t<e\)，所有非 p 倍数的项赋值也至少为 \(-H\)，因而 \(v_p(S)=-H-1\)。

若 \(a+t\ge e\)，写 \(r=a+t-e\le t\)。可能贡献的额外下标为 \(j=(H+1)e+l,\ 0\le l\le r\)。它们模 p 为 \(l-t-1\ne0\)。由上面的系数公式
\[
 (-p)^{H+1} S\equiv -D_t/k+
 \sum_{l=0}^r\frac{[z^l]C(1-z)A^{-t-2}}{l-t-1}\pmod p .
\]
固定 t 与 a 后，右边至多对 k 的一个非零模 p 类为零。因此除该类外仍有 \(v_p(S)=-H-1\)。

## 例外计数

令 \(X/2<n\le X,\ h=\lceil\log X\rceil\)。在 \(h^2\le p\le X/h^2\) 上，k 落在长度 \(K\asymp X/p\) 的区间。排除 \(p\mid k\) 或某个 \(1\le i<k\) 使 \(p^i\mid k-i\) 的 k，比例至多 \(O(1/p+h/K)\)。对固定非零 C，\(M_t\equiv M_k\bmod p\) 对充分大 p 成立，由[广义 Vandermonde 计数](gamma_gregory_factorial_zh.md)，这个幂和为零模 p 的比例一致为 \(o(1)\)。

再取 \(p\le\sqrt X/h^2\)。对每个固定 a，按 k 模 e 分组，每组至多排除一个模 p 类，所占比例合计 \(O(1/p+p/K)=o(1)\)。对 \(p\ge\sqrt X h^2\)，进位本身只占 \(O(X/p^2+p/X)=o(1)\)，因为 \(t=k\)。两段内每个素数均仅需舍弃 \(o(X)\) 个 n。于是
\[
 v_p(S)=-\left\lfloor\frac{p\lfloor n/p\rfloor}{p-1}\right\rfloor-1
\]
在剩余 n 上成立。按前文相同的加总得 \(\log\operatorname{den}(S)\sim n\log n\) 在密度一的 n 上成立。

[精确核验](check_gamma_gregory_digit.py)对五个整数多项式、3 到 97 的奇素数以及 \(j\le500\) 共检验 60120 个系数同余。截断同余中未进位 35189 组，进位后未抵消 10032 组，右边抵消 723 组。每组均直接从有理数系数和有理截断和重新计算。
