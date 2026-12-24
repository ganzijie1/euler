# 在 e 的大部分商前抽取有理候选

沿用[两种指数尺度](gamma_laguerre_dual_scale_zh.md)的 \(\mu_\pm^*\)。取 [\(e\) 的连分数](https://mathworld.wolfram.com/eContinuedFraction.html) 中紧接着出现部分商 \(2k\) 的收敛分数 \(p/q\)，上一项为 \(p'/q'\)。对 \(k\ge2\)，
\[
 2<p/q<3,\quad |qe-p|<1/(2kq),\quad
 |pq'-qp'|=1,\qquad |2q'/q-1|\le1/(4(k-1)).
\]
最后一项因为在部分商 \(2(k-1)\) 之后连续两次部分商为 1。若该大部分商对应分母为 \(l\)，再前分母为 \(l'\)，则 \(q=2l+l',q'=l+l'\)。

取 \(W\ge1,\ k\ge64W^2,\ T=16Wq\)。若两条长度均至多 \(W\)，则存在
\[
 1\le b\le512W^4,\qquad \|b\gamma\|\le 5W^2/k .
\]

事实上对正方向有 \(1\le B\le16 W^2 q,\ |Be-D|,|B\gamma-A|\le1/(16q)\)。整数 \(|pB-qD|\le 8W^2/k+1/16<1\)，故 \(B=mq,\ m\le16 W^2\)。负方向同理，\(|qB'-pD'|\le8W^2/(ek)+3/16<1\)，所以 \(B'=m'p,\ m'\le16W^2\)。

令 \(Y=mm'\gamma,\ a=m'A,\ d=mA'\)，则 \(|qY-a|,|pY-d|\le W^2/q\)，故整数 \(r=pa-qd\) 满足 \(|r|\le4W^2\)。由行列式恒等式，\(a\equiv\pm q'r\bmod q\)。因此
\[
 \|2Y\|\le 2W^2/q^2+|r|\cdot|2q'/q-1|\le5W^2/k.
\]
取 \(b=2mm'\) 即可。

由此对固定 \(W\ge1\)，若 \(\gamma\) 无理，则所有充分大的 \(k\) 都有至少一条长度超过 \(W\)。因为有限多个 \(1\le b\le512W^4\) 的 \(\|b\gamma\|\) 有正下界。若 \(\gamma=u/v\) 既约且 \(v>512W^4\)，在 \(k>5vW^2\) 时同样成立，且每个更大的有理候选有不同的起始阈值。

## 连续两层

记 \(q_k=q,\ \eta_k=2q'/q-1=q_{k-1}/q_k\)。连分数递推给
\(q_{k+1}=(4k+2)q_k+q_{k-1}\)。上一节在取最近整数前实际给出
\[
 b_k\gamma=l_k+s_k\eta_k+\epsilon_k,\quad
 1\le b_k\le512 W^4,\quad |s_k|\le4W^2,\quad
 |\epsilon_k|\le2W^2/q_k^2
\]
其中 \(b_k,l_k,s_k\) 都是整数。

若第 \(k,k+1\) 层均有两条短向量，且 \(k\ge10^5 W^6\)，则必有
\[
 s_k=s_{k+1}=0,\qquad
 \|b_{k+1}\gamma\|\le 2W^2/q_{k+1}^2 .
\]
事实上交叉相乘，因两侧非整数部分足够小，整数部分相等。故
\[
 |a\eta_k-b\eta_{k+1}|\le2048W^6/q_k^2,
 \quad a=b_{k+1}s_k,\quad b=b_k s_{k+1},\quad
 |a|,|b|\le2048W^6.
\]
由 \(\eta_j=1/(4j-2+\eta_{j-1})\) 可知
\(1+1/(2k)\le \eta_k/\eta_{k+1}\le1+2/k\)。除去 \(\eta_{k+1}\)，若 \(a\ne b\)，左侧至少 \(1-4096W^6/k\)。而若 \(a=b\ne0\)，则至少 \(1/(2k)\)，两者都不可能。
