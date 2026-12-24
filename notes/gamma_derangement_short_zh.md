# 只保留末端短区间时的分母界

令 \(d_n=\operatorname{den}(X_n/D_n),\ 0\le j<n,\ h=n-j\)。则有一致下界
\[
 \log\frac{d_n}{\gcd(d_n,(j!)^2)}
 \ge\frac23 h\log n-O(h\log(2n/h)).
\]
特别是 \(h=n^{1-o(1)}\) 时主项系数仍为 \(2/3\)，允许 \(h/n\to0\)。

## 局部清分母

在[显式辅助行](gamma_derangement_explicit_zh.md)中，可以将 \(L\) 换成
\[
 L'=\operatorname{lcm}(1,\ldots,3m+2,\ a+1,\ldots,a+3m+2).
\]
事实上，阶乘商先消去相同阶乘前缀，剩余的因子都在所列区间内。每个素数幂造成的负贡献仍不超过 4。对数导数的分母也在所列区间内，且 \(\binom{a+k}k\) 的整个赋值来自 \(a+1,\ldots,a+k\) 中的素数幂。长度 \(r\) 的连续整数区间 \(a+1,\ldots,a+r\) 的最小公倍数整除
\(\operatorname{lcm}(1,\ldots,r)\binom{a+r}{r}\)。逐个素数幂计数即可。因此 \(\log L'=O(m\log(2+a/m))\)。

阶乘商的绝对值对数上界也可改成 \(O(m\log(2+a/m))\)。当 \(a\le 2m\) 时直接用原估计，否则将大阶乘之比写成长度总计 \(O(m)\) 的区间乘积。净因子数为 \(m+i+s-1\)，再除以 \(m!i!\)，用 \(i\log(m/i)=O(m)\) 即得。对数导数单项绝对值至多 1，因子数 \(O(m)\)，系数卷积仍只需 \(\exp(O(m))\) 额外代价。所以原文两条辅助行估计中的 \(O(a+m)\) 均可换成 \(O(m\log(2+a/m))\)。

## 候选分母

用[两个有理候选](gamma_derangement_tail_zh.md) \(z_l\)，其中 \(l=j,j+1\)。将 \(x,y\) 中的求和截到 \(l\) 时，行列式公式和 \(Q_lP_{l+1}-Q_{l+1}P_l=(l!)^2\) 使 \(z_l=0\)。因此 \(z_l\) 是下标 \(k=l+1,\ldots,n\) 上
\[
 \frac{(k-1)(Q_lP_k-P_lQ_k)}{k!(k+1)!}
\]
的和。行列式被 \((l!)^2\) 整除，从递推或阶乘同余均可知。故除前文分母 \(L_{n+1}d_n/\gcd(d_n,(j!)^2)\) 外，还能用 \(((n+1)!/j!)^2\) 清分母。这里 \(L_r=\operatorname{lcm}(1,\ldots,r)\)。

两种分母取公因子时，\(L_{n+1}\) 只需保留与后者相交的部分。对不超过 \(h+1\) 的素数，贡献至多 \(\pi(h+1)\log(n+1)\ll h\log(2n/h)\)。对大于 \(h+1\) 的素数，用 \(\binom{n+1}{h+1}^2\) 覆盖。因此原文的 \(b\) 可改成 \(d_n/\gcd(d_n,(j!)^2)\) 乘一个对数为 \(O(h\log(2n/h))\) 的因子。

## 尾项中的抵消

对 \(k>n\) 用
\(Q_lP_k-P_lQ_k=R_lQ_k-Q_lR_k\)。由[积分估计](gamma_gompertz_congruence_zh.md)，其绝对值至多
\(l! k!\exp(2(\sqrt k-\sqrt l)+O(\log k))\)（\(l=0\) 也成立）。故级数尾和给出
\[
 |z_l-T_l|\le\frac{j!}{n!}\exp(O(h+\log n)).
\]
这避免了在 \(h\ll\sqrt n\) 时额外损失 \(O(\sqrt n)\)。

代入显式辅助行的取值不等式，取 \(m=\lceil h/3\rceil\)。由 \(\log(h!)=h\log n+O(h\log(2n/h))\) 及 \(\log(n!/j!)\ge\log(h!)\)，得到结论。
