# 素数长度下未舍入的末段修正有多大

沿用[末项余数](gamma_cm_gregorylast_zh.md)与[二维分布](gamma_cm_gregoryjoint_zh.md)。取 \(p\) 在 \([X,2X]\) 的素数中均匀分布。设 \(S_J\) 为初段结束时的截断和，\(S_*\) 为进入最后一步前的截断和。对任意 \(\epsilon>0\)，存在常数 \(C_\epsilon\)，使得充分大的 X 下，至少 \(1-\epsilon\) 比例的 p 满足
\[
 \max_{1\le k\le 2^{\lfloor p/100\rfloor}}|S_*(k)-S_J(k)|\le C_\epsilon .
\]
而且各行修正的绝对值之和也满足此界。因此未作最近整数修正的原始余数满足
\[
 \left\|c(k)/M-kB_p(\gamma+1/p)\right\|_{\mathbb R/\mathbb Z}
 \ll_\epsilon 1/p .
\]
这里研究逐行修正本身的大小。另作一次有理舍入可得的 \(O(p^{-2})\) 界仍更精确。

## 一个素数只能对应有限个剩余类

置 \(n=p-1,\ d=n-r,\ 2\le d\le\log^3 p\)。记 \(A=b_r/\gcd(b_r,r)\)。由[相邻比整除式](gamma_cm_gregoryradix_zh.md)，\(A\mid\operatorname{lcm}(1,\ldots,d+1)\)。固定很小的 \(\eta>0\)，设 \(d\) 充分大。若素数 \(q>\eta d\) 整除 A，则 \(q^2>d+1,\ q\nmid r\)。此时 p 模 q 至多有 \(O_\eta(1)\) 个可能值。

在 \([r,n]\) 上最大化 \(i+(q-1)v_q(i)\)。因 \(q\le d+1<p\)，最后的 q 倍数距 n 至多 \(q-2\)，得分严格大于 n。两个 q 倍数不可能并列，因为位置差将是 \(q(q-1)>d\) 的非零倍数。故最大位置 i 唯一且为 q 倍数。由[最大赋值规则](gamma_cm_gregoryhalf_zh.md)，有精确等价
\[
 q\mid A\quad\Longleftrightarrow\quad i=r+h(q-1),\quad 1\le h\le d/(q-1)
\]
（这里假设 \(q\nmid r,\ q(q-1)>d,\ q\le d+1\)）。事实上若同余成立，当前行达到分母上界，所有后续行至少低一层。若不成立，稍后某行已达到当前分母上界。故 \(p\equiv1+d+h\bmod q\)，可选剩余类个数至多 \(d/(q-1)\)。

[精确核验](verify_gamma_gregorylastdensity.py)对 \(11\le p\le400\) 的素数做了 341789 次双向检查，命中 7780 次。

## 平均绝对值与高阶矩

记 \(Z_d=2^{-d}b_r/p\)，只在 \(2\le d\le\log^3 p\) 内使用，区间外置零。对任意固定
\[
 1\le s<\frac1{2(1-\log 2)}
\]
有 \(\mathbb E Z_d^s\ll_s e^{-c_s d}\)，其中 \(c_s>0\)。

取充分小的固定 \(\eta>0\)。由素数定理，\(q\le\eta d\) 在 A 中贡献的对数和至多 \((\eta+o(1))d\)，其中二次及以上幂贡献 \(O(\sqrt d\log d)\)。设 U 为 A 中大于 \(\eta d\) 的素因子的积。U 的选法及各自允许的模 U 剩余类个数合计至多 \(\exp(O_\eta(d/\log d))\)，由中国剩余定理即得。每一类的概率上界为
\[
 \exp(o(d))(U^{-1}+X^{-1}).
\]
事实上 \(U\le X^{1/2}\) 时由 [Brun–Titchmarsh 不等式](https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem) 得 \(O(1/\varphi(U))\)，非互素类没有候选。由每个因子 \(q>\eta d\) 得 \(U/\varphi(U)=O_\eta(1)\)。其余情形直接数整数，损失的 \(\log X=O(d)\) 可吸收。

由两条整除式有
\[
 b_r/p\le \min\{Ue^{(\eta+o(1))d},e^{(1+o(1))d},Xe^{(1/2+o(1))d}\}.
\]
对每个 U，概率中的第一项与第一条界相乘，第二项与第三条界相乘。得到 \(\mathbb E (b_r/p)\le e^{(1/2+o(1))d}\)（区间外仍按零计）。其余 \(s-1\) 次幂直接用第二条界，给出的指数为 \(s(1-\log 2)-1/2+o(1)<0\)。

## 求和

由单位修正绝对值 \(O(2^{-d}/p)\) 与 Minkowski 不等式，\(D\le d\le\log^3p\) 的逐行修正绝对值和的 \(L^s\) 范数为 \(O_s(e^{-c_s D/s})\)。更远的各行由[初段与后段估计](gamma_cm_gregoryterminal_zh.md)一致给 \(o(1)\)。所有界与 k 无关，取 \(D=2\) 并应用 Markov 不等式即得开头结论。

这允许在给定误差和例外比例下，将逐行修正的总增量近似为固定有限个末行的贡献。各末行选取的整数仍依赖此前全部同余，尚不能由此排除余数集中在有理网格附近。
