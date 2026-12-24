# 同时调节多个有向积分

固定整数 \(s\ge0\)。对充分大 \(d\)，存在正整数 \(B\le e^{O_s(d)}\)，使每个整数向量 \((b_0,\ldots,b_s)\) 都可由整数权重实现
\[
 \sum_i w_i i^h=0\quad(-d\le h\le s),\qquad
 \sum_i w_i i^h\log i=0,\quad
 \sum_i w_i i^h h_i=B b_h\quad(0\le h\le s).
\]
这里 \(h_i=H_i-1/(2i)\)，支撑可限于 \([d,C_s d]\)，总变差至多 \(d^d e^{O_s(d)}(1+\max |b_h|)\)。

## 两层差分

设 \(m=s+2,\ k=d+s+1\)，取 \(\lambda_j=(-1)^{m-j}\binom{m-1}{j-1}\)，\(1\le j\le m\)。它使 \(\sum_j\lambda_j j^h=0\) 对 \(0\le h\le s\) 成立。对正整数 \(a\ge d\)，取方向
\[
 W_a=\Delta^k_{i=a}\left[i^d\sum_{j=1}^m\lambda_j e_{ji}\right].
\]
幂矩由对 \(i\) 的差分消失。对数分为 \(\log j+\log i\)，前一项由对 \(i\) 的差分消失，后一项由 \(\lambda\) 消失。

第 \(h\) 个调和值记为 \(Q_h(a)\)。写
\[
 R_j(X)=\frac1{2jX}+\sum_{v=1}^{j-1}\frac1{jX+v}+\frac1{2j(X+1)} .
\]
由 \(h_{j(i+1)}-h_{ji}=R_j(i)\) 有
\[
 Q_h(X)=\sum_{r=1}^k(-1)^{k-r}\binom kr
 (X+r)^{d+h}
 \sum_{j=1}^m\lambda_j j^h\sum_{\ell=0}^{r-1}R_j(X+\ell).
\]
全部极点均为至多一阶，分母同时整除 \(\prod_{v=0}^{D}(EX+v)\)，其中 \(E=\operatorname{lcm}(1,\ldots,m),\ D=Ek\)。在无穷远没有多项式部分，因为 \(\sum_j\lambda_j j^h=0\) 消去了渐近式中的 \(\log i\)，余下非负幂由 \(k\) 阶差分消去。

## 共同的留数插值

对 \(0\le u\le s\)，令 \(\ell=k-1-u\)，在 \(X=-\ell-1/m\) 处仅有 \(j=m\) 的项产生极点。因此
\[
 m\,\operatorname{Res}_{-\ell-1/m}Q_h
 =\sum_{v=0}^u(-1)^v\binom kv
  (u-v+1-1/m)^d\,[m(u-v+1)-1]^h.
\]
用 \((1-X)^{-k}\) 反演，得到向量
\[
 (u+1-1/m)^d (1,t_u,\ldots,t_u^s),\qquad t_u=m(u+1)-1 .
\]
这里的组合系数对 \(h\) 统一。由[留数插值](gamma_inverse_tensor_residue_zh.md)的同一证明，用 \(a=d,\ldots,d+D\) 可恢复各留数。具体地，若 \(P=Q_h\prod_{j=0}^D(EX+j)\)，则在 \(-r/E\) 的留数为
\[
 \frac{(-1)^r}{E}\binom Dr\sum_{a=d}^{d+D}
 Q_h(a)\,(Ea)\binom{Ea+D}{D}\,L_a(-r/E),
\]
其中 \(L_a\) 为上述等距网格的 Lagrange 基。绝对值和公分母均至多 \(e^{O_s(d)}\)，因为 \(E\) 固定，两项二项式构成的 \(L_a\) 只在整除 \(E\) 的素数处需要清分母，其赋值损失为 \(O_s(d)\)。

最后除去 \(s+1\) 个非零的有理因子 \((u+1-1/m)^d\)，并反演固定的 Vandermonde 矩阵。统一清分母所得 \(B\le e^{O_s(d)}\)。由 \(i\le d+D+k=O_s(d)\) 和 \(\sum|\lambda_j|=2^{m-1}\) 得到所需总权重上界。

## Binet 核

对 \(0\le 2r\le s\)，用 \(y^{2r}/(i^2+y^2)\) 的多项式除法及正幂矩条件，可得
\[
 \int_0^\infty y^{2r}K_w(y)\frac{2\,dy}{y(e^{2\pi y}-1)}
 =(-1)^{r+1}B b_{2r}.
\]
因此可取 \(s=2r+1\)，仅令 \(b_s=1\)，使前 \(r+1\) 个偶次有向积分全部为零，而核不恒为零。由[局部下界](gamma_inverse_tensor_local_zh.md)和[线性支撑下界](gamma_inverse_tensor_lower_zh.md)，绝对积分至少 \(d^de^{-O_s(d)}\)。这说明任意固定个有向矩的同时消失与大绝对积分相容。
