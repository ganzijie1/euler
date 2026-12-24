# 首行乘数带平方因子的长度至多有对数幂个

在 \(X<p\le2X\) 的素数中，
\[
 \#\{p:B(p)=b_0/p\text{ 含平方因子}\}=O((\log X)^3).
\]
先证明素数长度的结论，最后推广到全部整数长度。

## 局部极点

由[首行最大位置](gamma_cm_gregoryfirstsize_zh.md)，若 \(q^2\mid B(p)\)，则 \(q^{q+1}\le2X\)，故 \(q\le\log(2X)\) 对充分大 X 成立。令 \(e=v_q(D_1),\ k=\lfloor\log_q n\rfloor\)。由[消去第一层极点](gamma_cm_gregoryshift_zh.md)，取 \(C=\Omega_q\) 后有
\[
 S=qT_0+\sum_{j=1}^{q-1}(-1)^j\binom q{j+1}T_j,\qquad
 v_q(S)\ge 1-k-\lfloor n/(q(q-1))\rfloor.
\]
因 \(v_q(T_0)\le-e-2\)，首项严格支配，故 \(e\le k+n/(q(q-1))-2\)。

取原始 q 次单位根 \(\zeta\)，置 \(z=1-\zeta,\ Y_n(z)=\sum_{i=1}^n z^{n-i}/i\)。由[尾项界](gamma_cm_gregorylogfull_zh.md)得
\[
 v_q(Y_n(z))\ge n/(q-1)-k-1-e\ge X/(2q).
\]
为说明第一步，把 \(Y_n(Z)\) 减去 \(A(Z)\sum_{j=1}^n T_j Z^{n-j}\)，其中 \(A(Z)=\sum_{l\ge0}Z^l/(l+1)\)。次数小于 n 的系数全部消失，且 \(A(z)=0\)。次数 \(h\ge n\) 的贡献赋值至少 \(h/(q-1)-e-\lfloor\log_q(h+1)\rfloor\)，给出所求界。

## 两个例外之间的距离

固定 q，若 \(n,n+l\) 均为例外，则
\[
 U=Y_{n+l}(z)-z^lY_n(z)=\sum_{i=1}^l z^{l-i}/(n+i)
\]
的赋值至少 \(X/(2q)\)。该数非零。事实上选取满足 \(|1-\zeta|>1\) 的复嵌入，右侧关于 z 的系数严格递增且正。将多项式乘 \(1-z\)，最高次项的绝对值超过其余绝对值之和。

乘以 \(\prod_{i=1}^l(n+i)\) 再取分圆域范数。各复嵌入下清分母后的绝对值至多 \((6X)^l\)。所有 q 进共轭有相同赋值，由 \(1-\zeta\) 的 Eisenstein 多项式即得。因此
\[
 q^{(q-1)X/(2q)}\le(6X)^{l(q-1)} .
\]
每个 q 至多有 \(1+O(q\log X/\log q)\) 个例外。对 \(q\le\log(2X)\) 求和即得结论。

[直接检验](verify_gamma_gregoryfirstsize.py)中 \(5\le p<510\) 的 95 个素数长度共出现 15 次最大位置并列，未出现平方因子。

## 推广到全部长度

在 \(X<N=n+1\le2X\) 的全部整数中，\(b_0\) 含平方因子的长度也至多有 \(O((\log X)^3)\) 个。对 \(q\le 10\log X\)，上述极点与间距证明原样适用。以下设 \(q>10\log X\) 且 \(q^2\mid b_0\)。由[相邻比整除式](gamma_cm_gregoryradix_zh.md)有 \(q^2\le N\)，故 \(1\le k=\lfloor\log_q n\rfloor<q/5\)。

若最大位置唯一，则第一个正的同余行号至多为 \(q-1\)，相对首行分母上界只损失至多一层，矛盾。两个 q 倍数不能并列，因为赋值差小于 q。故只能由 n 和 \(i=n-j(q-1)\) 并列，\(v_q(i)=j\)。若 \(j\ge2\)，则 \(i+(j-1)q=n-(q-j)\) 的得分至少为 \(n+j-1\)，矛盾。因此 \(j=1,\ N=mq\)，且 \(q\nmid m-1\)。

设 \(q\nmid m\)。在任意 \(1\le r\le q-1,\ r\equiv n\bmod(q-1)\) 的行，用[最高赋值公式](gamma_cm_gregoryhalf_zh.md)分别加上两个同分项，除去共同符号后为
\[
 1/n-1/(m-1)\equiv-m/(m-1)\not\equiv0\pmod q.
\]
这里 \(i=N-q\ge q-1\)，两个位置均在求和区间。因此分母上界至多下降一层，仍矛盾。

余下 \(\ell=v_q(N)\ge2\)。此时 \(v_q(Y_n(z))=\ell-1\)。具体地，在
\[
 Y_n(z)=\sum_{a=1}^{N-1}\frac{z^{a-1}}{N-a}
\]
上加零和 \(\sum_{a\ge1}z^{a-1}/a=0\)。若 \(a<N,\ v_q(a)<\ell\)，合并后赋值为 \(\ell+(a-1)/(q-1)-2v_q(a)\)，仅 \(a=q\) 达到最小值 \(\ell-1\)。若 \(q^\ell\mid a<N\)，两项赋值均至少为 \(q+1-k>\ell-1\)。尾部 \(a\ge N\) 也严格更高，由 \((a-1)/(q-1)-\log_q a\) 在 \(a\ge q^2\) 上递增即得。与前段必要条件 \(v_q(Y_n)\ge n/q-2k+1\) 矛盾。故大素数不会产生这种例外。
