# 伯努利取整的相邻素数判据

取[两尺度展开](gamma_bernoulli_window_zh.md)的 \(d=p,z=0\)，记 \(L_p=4\operatorname{lcm}(1,\ldots,p),\ Y_p=I_p(0)+J_p(0)\)。这些量只需整数和有理数运算。由展开有
\[
 |Y_p-L_p\gamma|\le1/2+e^{-0.2p}
\]
对充分大 \(p\) 成立。固定 \(0<\alpha<1\)，取 \(D_p=\prod_{(1-\alpha)p<q\le p}q\)，乘积取遍素数，令 \(F_p=D_p/\gcd(D_p,Y_p)\)。则
\[
 \gamma\in\mathbb Q\Rightarrow F_p=1\ \text{最终成立},
 \qquad
 \gamma\notin\mathbb Q\Rightarrow
 \limsup_{p\to\infty} \log F_p/p\ge\alpha/2 .
\]

若 \(\gamma=a/b\)，则充分大时 \(b\mid L_p/D_p\)，且 \(Y_p=L_p\gamma\)，第一式成立。若 \(\gamma\) 无理，对相邻素数 \(p,p'\)，整数
\[
 T_p=Y_{p'}-(L_{p'}/L_p)Y_p
\]
必须无穷多次非零，否则 \(Y_p/L_p\) 最终不变。素数定理给出 \(|T_p|\le e^{o(p)}\)。而 \(\gcd(D_p,D_{p'})\mid F_p F_{p'} T_p\)，由两区间的公共素数逐项即得。左侧对数为 \(\alpha p+o(p)\)，遂得第二式。

[整数与区间检验](verify_gamma_bernoulli_slide.py)对 \(101\le p<2000\) 的 278 个素数取 \(\alpha=1/10\)，其中 274 个满足 \(F_p=D_p\)。检验中以 Arb 核对取整误差，另以整数核对相邻关系。要推出无理性仍需证明 \(F_p>1\) 无穷多次，或排除所有充分大的相邻差都为零。

## 若公因子持续指数增长

若有固定 \(\delta>0\) 使所有充分大 \(p\) 均满足 \(\log\gcd(D_p,Y_p)\ge\delta p\)，则每个区间 \([X,2X]\) 中只有 \(O_\delta(1)\) 次相邻差 \(T_p\ne0\)。这里可以计入回到原值的情形。

令 \(G_p=\gcd(D_p,Y_p)\)。在短区间 \([X,(1+\eta)X]\) 内取 \(k\) 个不同的 \(Y_p/L_p\)。任意两个选中点 \(p<r\) 有
\[
 \gcd(G_p,G_r)\mid Y_r-(L_r/L_p)Y_p\ne0,
\]
故公共部分的对数至多 \(\eta X+o(X)\)。而这些 \(G_p\) 的最小公倍数整除 \(L_{\lfloor(1+\eta)X\rfloor}\)。用容斥的前两项得
\[
 k\delta-\binom k2\eta\le1+\eta+o(1).
\]
先取 \(k>3/\delta\)，再取足够小的固定 \(\eta\)，得到矛盾。不同取值的数目因而有界。若 \(Y_p/L_p=Y_r/L_r\)，对中间任何素数 \(s\) 都有 \(|L_s\gamma-Y_p L_s/L_p|\le(1/2+o(1))L_s/L_r<1/4\)，故 \(Y_s/L_s\) 也相同。最后以有界个短区间覆盖 \([X,2X]\) 即得。

因此若相邻差在二倍区间内的非零次数无界，必有 \(\limsup\log F_p/p=\alpha\)。尚未为欧拉常数证明这个非零次数下界。

同一程序计算了 277 对相邻素数的差，只有 \(1523,1531\) 这一对的差为零。前五项为 \(39,-25,-15,-51,2643\)。相邻素数之间若跨过合数素数幂，放大倍数 \(L_{p'}/L_p\) 还包含相应的素数因子。
