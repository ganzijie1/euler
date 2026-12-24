# 同时逼近对数所需的系数高度

采用[全局多项式](gamma_residue_uniformlog_zh.md)的记号。将 \(P(1+Y)\) 的全部系数与 1 同时清分母并除公因数，所得整数向量的最大绝对值取自然对数，记为 \(h\)。若
\[
 \deg P\le d+1+r,\qquad r=\lfloor 2d/7\rfloor+u,\quad 0\le u\le d/14 ,
\]
则
\[
 h\ \ge\ (d-r)\log\frac{d}{u+\log(d+2)}-O(d).
\]
特别地，在前文最优次数加 \(O(\log d)\) 的范围，必须有 \(h\ge(5/7-o(1))d\log d\)。

## 3 进约束迫使较早偏离 Taylor 系数

设第一个与 \(\log(1+Y)\) 不符的幂次为 \(d+1+k\)，有 \(0\le k\le r+1\)。在单位 \(u'\) 上，用 \(Y=3u'\) 并除去 \(Y^{d+1+k}\)。目标余项变为前文 \(G\) 中的 \(d\) 换成 \(d+k\)，要求的精度为 \(s-k\)，其中 \(s=v_3(d!)\)。逼近余项的次数至多 \(r-k\)（可为 \(-1\)，即零多项式）。重复 Newton 系数下界得到
\[
 r-k+1\ge\frac47(s-k)-O(\log d),\qquad
 k\le\frac73u+O(\log d).
\]

## 其他素数迫使首个差值很大

记 \(\Delta\ne0\) 为这第一个系数差。取 \(5\le p\le d\)，在 \(Y=pu'\) 处同样除去 \(Y^{d+1+k}\)。对 \(j\le r-k\)，差的 Newton 系数赋值至少为
\[
 v_p(d!)-k-w_p(j),\qquad
 w_p(j)=\sum_{a\ge1}\lfloor j/\varphi(p^a)\rfloor.
\]
对 \(j>r-k\)，只有对数余项，赋值至少为 \(j-\log_p(d+k+j+1)\)。因 \(r\ge2d/7-1\)，\(v_p(d!)\le d/4\)，后一个界在充分大时至少为 \(v_p(d!)-k\)。把 Newton 展开换回幂基并取常数项得
\[
 v_p(\Delta)\ge v_p(d!)-k-w_p(r)
 \ge \frac d{p-1}-\frac{rp}{(p-1)^2}-k-O(\log_p d+1).
\]

取 \(B=d/(k+1)\)，对 \(5\le p\le B\) 将最后的界乘以 \(\log p\) 求和。用 \(\sum_{p\le B}(\log p)/p=\log B+O(1)\)、\(\sum(\log p)/p^2<\infty\) 和 \(\pi(B)\ll B/\log(2B)\)，得到 \(\Delta\) 的既约分子的对数至少为
\[
 (d-r)\log B-O(d).
\]
若 \(B<5\)，此界平凡。误差中 \(\pi(B)\log d=O(d)\) 由 \(\pi(B)\le\pi(d)\) 得到。另一方面分子最多为 \((d+k+2)e^h\)。再代入 \(k\) 的上界，结论成立。

## 上界

最优次数加 \(O(\log d)\) 的范围内，前文的构造可令 \(h\le d\log d+O(d)\)，允许指定 \(P(0)=0\)。具体地，各局部多项式的系数赋值至少为 \(-\lceil\log_p(4d)\rceil\)。这是因为 Newton 项中 \(v_p(b_j)-j\ge-\log_p(d+j+1)\)，修正块 \(B_r(Y/p)/B_r(-1/p)\) 的系数均整。可用公分母 \(\prod_{p\le2d}p^{\lceil\log_p(4d)\rceil}=\exp(O(d))\)。对 \(R\) 的每个非恒定系数，清分母后在 \(p\le d+1\) 处按精度 \(v_p(d!)\) 加公分母的赋值做中国剩余，模数至多 \(d!\exp(O(d))\)，再由 \(P(0)=0\) 确定余下常数。除以公分母前的高度满足上述界。

若允许额外 \(\epsilon d\) 个次数，对固定 \(\epsilon>0\)，可使 \(h=O_\epsilon(d)\)。先固定 \(k=\lfloor \min(\epsilon,1/10)d\rfloor\) 个附加 Taylor 系数。余下单位插值的所需精度变为 \(s-k\)，次数取 \(\lceil 2d/7+C\log d\rceil\) 仍够。按前文同样指定常数项。上面的中国剩余模数中把 \(v_p(d!)\) 换为 \(\max(0,v_p(d!)-k)\)，故除清分母外仅有 \(p\le1+d/k\) 参与，得所述线性高度。
