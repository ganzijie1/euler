# 三条显式 Hermite–Padé 关系与一致阶乘分母界

用[尾项函数](gamma_derangement_tail_zh.md) \(F=F_a,\ V=(1,F,\theta F_a)^t\)，任意整数 \(a,m\ge1\)。可显式构造三个在 1 处线性无关的整数行 \(A_s\)，使
\[
 \|A_s\|\le m!\exp(O(a+m)),\qquad
 |A_s V(1)|\le\frac{m!}{(3m)!}\exp(O(a+m)).
\]
这些界的常数绝对。由此对 \(0\le j<n\) 一致成立
\[
 \log\frac{d_n}{\gcd(d_n,(j!)^2)}
 \ge \frac23\log(n!/j!)-O(n).
\]

## 精确消失阶

写 \(f_k=[z^k]F\)。对 \(k>m\)，
\[
 \frac{f_{k-i}}{f_k}
 =(-1)^i\frac{\prod_{l=0}^{i-1}(k+a-l)^2}{\prod_{l=1}^i(k-l)} .
\]
令 \(t_l=l-a,\ W_i(x)=\prod_{l<i,\ l\ge0}(x-t_l)^2\prod_{l=i+1}^m(x-l)\)。则 \(\{W_i,(x-i)W_i:0\le i\le m\}\) 为次数至多 \(2m+1\) 的多项式空间的基。沿 \(i=0,\ldots,m\) 依次在 \(t_i\) 处取值与导数，因 \(W_i(t_i)\ne0\) 且后面的项有二重零点，即得唯一性。

取 \(s=0,1,2\)，写
\[
 T(x)=\frac1{m!}\prod_{l=m+1}^{3m+s-1}(x-l)
     =\sum_{i=0}^m (\alpha_i+\beta_i(x-i))W_i(x).
\]
取 \(P_1=\sum(-1)^i\alpha_i z^i,\ P_2=\sum(-1)^i\beta_i z^i\)，\(P_0\) 为 \(-P_1F-P_2\theta F\) 的 \(m\) 阶截断。则行 \(P=(P_0,P_1,P_2)\) 满足
\[
 [z^k]PV=f_k T(k)/\prod_{l=1}^m(k-l)\quad(k>m).
\]
故三行的消失阶恰为 \(3m,3m+1,3m+2\)。这些阶数不同，故三行在常数域上线性无关。若其最高次系数向量相关，则非零线性组合有次数至多 \(m-1\)，且消失至少 \(3m\) 阶。但上面的基公式应用于 \(m-1\)，给出任何非零行的消失阶至多 \(3m-1\)。因此行列式次数恰为 \(3m\)。把首列换成各行乘 \(V\) 所得的列，行列式被 \(z^{3m}\) 整除，故在 1 非零。

## 留数公式与算术大小

定义
\[
 H_i(x)=\frac{T(x)}
 {\prod_{l=i+1}^m(x-l)\prod_{l=0}^i(x-t_l)^2},
 \qquad S_i(g)=\sum_{j=0}^i\operatorname{Res}_{x=t_j}g(x).
\]
有
\[
 \beta_i=S_i(H_i),\qquad
 \alpha_i=S_i((x-i)H_i)-\beta_{i-1}+2a\beta_i,\quad \beta_{-1}=0.
\]
事实上将基展开代入，后续项无极点，前面的项仅有指定极点，可在无穷远比较 \(x^{-1}\) 系数。乘 \(x-i\) 后，前一项贡献 \(\beta_{i-1}\)，本项贡献 \(\alpha_i+2(t_i-i)\beta_i\)。

在 \(x=t_j\) 处，二重极点系数乘 \(i!\) 的绝对值为
\[
 \binom ij^2
 \frac{(a+3m+s-1-j)!(a+i-j)!}
 {(a+m-j)!^2m!i!}.
\]
取 \(L=\operatorname{lcm}(1,\ldots,a+3m+1)\)。上式乘 \(L^4\) 为整数，因为对每个素数幂按阶乘估值公式比较取整，分子与分母中阶乘参数和仅差 \(s-1\)。Stirling 估计给出大小 \(\exp(O(a+m))\)。一阶极点系数还要乘一个对数导数，为分母不超过 \(a+3m+1\) 的带符号单位分数之和。故 \(i!\alpha_i,i!\beta_i\) 乘 \(L^5\) 即为指数大小的整数。\(P_0\) 用 \(k! f_k\) 的二项式公式再乘 \(L^3\) 足够。取 \(A_s=m!L^8 P(1)\)，由 \(PV\) 的消失阶和逐项卷积估计得所述两界。

## 分母界

取 \(a=j+1,\ m=\lceil(n-j)/3\rceil\)，沿用[同时逼近](gamma_derangement_tail_zh.md)。两坐标误差至多 \(j!/n!\) 乘 \(\exp(O(n))\)。用三行中与整数候选内积非零的一行得
\[
 1\le b\,m!\exp(O(n))\left((3m)!^{-1}+j!/n!\right).
\]
用 \(\log(n!/(j!(n-j)!))=O(n)\) 整理即可。

[有理数核验](verify_gamma_derangement_hp.py)取 \(a=1,2,5,9,24,64,999,\ 1\le m\le15\)，逐行核对消失阶、清分母和取值行列式。
