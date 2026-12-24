# 用交替区间分配权重和

沿用[一次系数窗口](gamma_sondow_linearwindow_zh.md)，允许 \(|B|\le J^2/\log J,\ |T|\le J^2\)。同样有
\[
 J^3 d\ll h\ll J+J^3 d,\qquad d=\|6B\gamma+3T\log2-a\|.
\]
这里的权重和范围已达到一次高度可容纳的数量级。事实上对任意固定倍数区间 \(j\asymp J\)，对数等式给出
\[
 |2B\log J-T\log2|\ll Jh .
\]

## 单个区间

取 \(J=2^l\)。先给 \(J\le i<2J\) 赋权 \((-1)^i\)。记 \(p\) 为奇素数，令
\[
 c_{p^a}=-\sum_{J\le i<2J,\ p^a\mid i}(-1)^i,\qquad
 e_{p^a}=c_{p^a}-c_{p^{a+1}} .
\]
因为倍数的奇偶性交替，\(|c_{p^a}|\le1,\ |e_{p^a}|\le2\)。对每个 \(p^a<2J\)，选择唯一 \(\nu(p^a)=2^b p^a\in[J,2J)\)，给它追加权重 \(e_{p^a}\)。这些下标互异。新权重 \(w_i\) 满足 \(|w_i|\le3\) 且
\[
 \prod i^{w_i}=2^s,\quad
 \sum_i w_i=W=\sum_{p\ {\rm odd}}c_p ,
\]
因为 \(\sum_{a\ge1}a e_{p^a}=\sum_{a\ge1}c_{p^a}\) 恰好抵消奇素数赋值，原始权重和为零。

原始二进赋值为 \(\sum_{J\le i<2J}v_2(i)=J-1\)，由阶乘赋值公式可得。于是
\[
 \sum_{p\ {\rm odd}}\sum_{a\ge1} c_{p^a}\log p
 =(J-1)\log2-\sum_{J\le i<2J}(-1)^i\log i=J\log2+O(1).
\]
第二项由配对求和有界。素数高幂总贡献 \(O(\sqrt J\log J)\)，而 \(\sum_{p<2J}\log(2J/p)=O(J/\log J)\) 由素数计数上界和分部求和直接得到。故
\[
 W=(\log2+o(1))J/\log J .
\]
另有 \(|s|\le3(J-1)\)。以 \(\sum_i w_i A_i\) 实现上述权重和与乘积 \(2^{2s}\)，最大系数有绝对上界。

[素数逐个核验](verify_gamma_sondow_masscapacity.py)对 \(J=2^k,\ 2\le k\le18\) 全部通过。末组 \(W=13842,\ s=256008\)，\(W\log_2 J/J=0.95045\ldots\)。

## 任意指定权重和

写 \(B=bW+r,\ |r|<W\)，其中 \(b=O(J)\)。用 \(b\) 倍上述组合加上 \(r A_J\) 即达成权重和，二进乘积指数为 \(2bs+2lr=O(J^2)\)。按前文的望远镜公式调整奇偶，再以 \(P_j\) 平摊剩余偶指数，得到所需 \(T\)。总一范数为 \(O(J^2)\)，最大系数为 \(O(J)\)，下标在 \([J,8J+1]\)。于是可以原样使用前文的有理项修正。

## 固定乘积二的应用

若 \(\gamma\) 无理，取 \(6\gamma\) 的收敛分母 \(q\)，再取首个满足 \(J^2/\log J\ge q\) 的充分大二幂。整数网格给出 \(1\le B\le q\) 使 \(\|6B\gamma+3\log2\|\ll1/q\)，故 \(h\ll J\log J\)。还可取首个 \(J\) 满足 \(J^2/\sqrt{\log J}\ge q\)，并按上节将分配总和的最大系数放宽至 \(O(J\sqrt{\log J})\)。此时初始一范数为 \(O(J^2\sqrt{\log J})\)，对数距离为 \(O(\sqrt{\log J}/J^2)\)，所以整个表示的最大系数同样是 \(O(J\sqrt{\log J})\)。若 \(\gamma\) 有理，固定乘积二、有理项为整数时仍有 \(h\gg_\gamma J^3\)。
