# 消失阶增长强制每一处的圆盘收缩

令 \(P=\sum_{j=1}^N w_j x^j,\ w_j\in\mathbb Z\)，在 1 处的前 s 个正阶导数消失，且
\[
 T=\sum w_jH_j=\sum_{k=1}^N S_k/k\ne0,\qquad S_k=\sum_{j\ge k}w_j.
\]
固定素数 q，记 \(d=\max_{S_k\ne0}v_q(k)\)。则
\[
 s<(q^{d+1}-1)(v_q(T)+d+1).
\]
因此[有理函数](gamma_cm_harmonicdisk_zh.md)在零处的 q 进 Taylor 半径 \(q^{-d}\) 对每个固定 q 都趋于零，只要 T 固定且 \(s\to\infty\)。更明确地，对 \(s\ge2\)，
\[
 q^{-d}\ll_{q,T}\frac{\log s}{s}.
\]
上述结论不要求对数条件或实数范数估计。

## 证明

因为 \(\sum_{k=1}^j k^l\) 是次数 \(l+1\)、常数项为零的有理多项式，所以
\[
 \sum_k S_k k^l=0\qquad (0\le l<s).
\]
设 \(m=q^{d+1}\)，使用有理多项式
\[
 A(X)=(-1)^{m-1}\binom{X-1}{m-1}.
\]
其常数项为一。对每个 \(S_k\ne0\) 的 k，恒等式 \(k\binom{k-1}{m-1}=m\binom{k}{m}\) 给出 \(v_q(A(k))\ge d+1-v_q(k)\ge1\)。令 \(r=\lfloor s/(m-1)\rfloor\)。因 \((1-A^r)/X\) 的次数小于 s 或者为零多项式，矩消去得到
\[
 T=\sum_k S_k A(k)^r/k,\qquad v_q(T)\ge r-d.
\]
取整即得。若 \(q^d\ge s\)，半径界直接成立。否则用 \(d<\log_q s\) 代回。

## 对有理性假设的限制

若 \(T=B\gamma\) 是固定的非零整数，[全阶范数构造](gamma_cm_harmonicfull_zh.md)给出实范数 \(O_B(\log N/N)\)、消失阶 \(s\asymp\sqrt N\) 的整数代表。于是其复端函数局部一致趋于 \(-B\psi(1+z)\)，每个固定素数处的 Taylor 半径却至多 \(O_{q,T}(\log N/\sqrt N)\)。这说明若要从实端的关系推出局部解析关系，需额外证明共同圆盘存在，或者构造消去这些极点的比较。
