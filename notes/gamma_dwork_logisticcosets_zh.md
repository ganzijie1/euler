# 几乎线性长度的网格上精确计算商群

取[素数幂公式](gamma_dwork_logisticpowers_zh.md)的记号。设 \(b\ge2(a+N)\)，\(K=\lfloor b/(N+1)\rfloor\)，且充分大的 b 满足
\[
 \log K\ge 10\sqrt{\log b\log\log b}.
\]
则自然映射
\[
 G\longrightarrow\bigoplus_{p\le b}\mathbb Z/p^{e_p}\mathbb Z
\]
是同构。特别地，任意固定 \(\varepsilon>0\)，在 \(b\ge N^{1+\varepsilon}\) 时只需再满足起点条件和 N 充分大。下面的证明也处理 \(p^2\le N+1\) 的情形。

## 小整数在单位群里的像

仍用[倍增延拓](gamma_dwork_logisticindex_zh.md)得到 G 值多项式 P，在 \(1,\ldots,b\) 上等于赋值向量的像，且 \(P(kn)=P(n)\) 对所有 \(k\le K\) 成立。考察任意 p 主分量，仍记为 P。若 \(p\le K\) 此分量已为零。以下 \(p>K\)，令 H 为模 p 单位群中由 \(1,\ldots,K\) 生成的子群。

对于 \(x=p,p^2\)，置 \(r=\lceil\log x/\log K\rceil\)，\(y=x^{1/r}\)。有 \(\sqrt K\le y\le K\)。取 r 个不超过 y 的素数作乘积，允许重复，得到的不同整数个数至少为
\[
 \frac{\pi(y)^r}{r!}\ge x(2r\log y)^{-r}\ge x K^{-1/8}.
\]
最后一步使用 \(r\le 3\log b/\log K\) 和 \(\log(2r\log y)\le 2\log\log b\)。乘积均与 p 互素，小于 x，故也给出不同的模 x 剩余类。

因此 \(|H|\ge pK^{-1/8}\)，模 \(p^2\) 的子群大小超过 p。后者向 H 投影有非平凡核，存在一个小整数乘积的比值 \(1+pu\) 满足 \(p\nmid u\)。连续取 p 次方可知在任意模 \(p^h\) 的层次均生成全部主单位。由于 P 以某个 p 幂为周期，其在单位上的值只依赖模 p 的 H 陪集。

## 陪集上的加法

若 \(|H|>N\)，则 \(p>N\)，将主分量模 p 约化后 P 为次数至多 N 的通常多项式。它在 H 上恒为零，因此主分量为零。以下 \(|H|\le N\)，从而
\[
 p\le NK^{1/8},\qquad b\ge pK^{7/8}.
\]
每个 H 陪集均有代表落在 \(1,\ldots,R\)，其中
\[
 R=\min(p-1,\lfloor\sqrt b\rfloor).
\]
当 \(R<p-1\) 时给出证明。令 A 是一个陪集，取其指示函数的未归一化加法 Fourier 变换。非零频率系数在 H 轨道上恒定，由 Parseval 和各轨道大小 \(|H|\) 知每项绝对值不超过 \(\sqrt p\)。区间指示函数的变换绝对值和为 \(O(p\log p)\)，由等比和上界 \(p/(2\min(j,p-j))\) 可得。因此
\[
 |A\cap[1,R]|=R|H|/p+O(\sqrt p\log p)>0,
\]
因为主项至少为常数乘 \(\sqrt p K^{5/16}\)。

任选两个陪集，取上述代表 u,v。由于 \(uv\le b\)，有 \(P(uv)=P(u)+P(v)\)。所以 P 在单位上诱导从 \(\mathbb F_p^\times/H\) 到 p 群的同态，必为零。此处 P 直接取值于整个主分量，故也同时处理高次扭元。

## 最后一个生成元

现在 \(P(n)=v_p(n)P(p)\) 对 \(1\le n\le b\) 成立。令 \(m=m_p,\ e=e_p\)。按前篇 Newton 系数公式，
\[
 j=m-1+e\varphi(m)>N,\qquad v_p(\Delta^j v_p(1))=e,
\]
其中差分只用 \(1,\ldots,b\) 上的赋值。事实上若 \(e=0\)，则 \(j=m-1<b\)。若 \(e>0\)，则 \(m\le N+1\)，故 \(j\le N+\varphi(m)<b\)。因此 \(p^eP(p)=0\)。结合已证的自然满射，得到同构。

由[伯努利剩余类](gamma_dwork_logisticresidue_zh.md)，在对应矩条件下忽略实误差和高度时，最小代数次数恰为 \(\prod_{e_p>0}m_p\)。因为各例外指数为 p 单位且 \(v_p(D)=\log_p m_p\)，对例外坐标可同时按中国剩余定理令其被 \(2D/m_p\) 整除，其他坐标可全部取零。
