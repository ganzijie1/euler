# 线性阶差分下的平方卷积

沿用[平方卷积](gamma_prevost_square_zh.md)。令 \(k=\lfloor\delta K\rfloor\)，\(\delta>0\) 固定且充分小，取 \(r=6k\)，令
\[
 B_K=\mathrm B(K,k+1),\quad \tau=\log(1+\delta),\quad
 h(\delta)=(1+\delta)\log(1+\delta)-\delta\log\delta.
\]
则 \(B_K=\exp(-K h(\delta)+o(K))\)。在有理性假设 \(S\gamma=A\) 下可实现
\[
 SA-A((P+Z)^{*2})=(\Psi(\tau)+o(1))B_K^2,\qquad
 \Psi(0)=7/2,
\]
其中 \(\Psi\) 在零点连续。因此既约分母至少为 \(\exp((2h(\delta)+o(1))K)\)。

## 精确矩表示

令
\[
 Q_j(t)=(1-2^{-j})(4\partial_t^2+2\partial_t)
 \frac{(e^{-t}-1)t^{j-1}}{(j-1)!}.
\]
利用 \(n^{-j}\) 的拉普拉斯积分，再分部积分两次，将 \(4n^2+2n\) 移到密度上。端点项为常数，被差分消去。得到
\[
 M_j(Z)=\int_0^\infty Q_j(t)e^{-Kt}(1-e^{-t})^kdt .
\]
质量归一化后 \(e^{-t}\) 服从 \(\mathrm{Beta}(K,k+1)\)，故 \(t\) 依概率趋于 \(\tau\)。对各固定 \(j\) 有 \(M_j(Z)/B_K\to Q_j(\tau)\)。

## 逐项极限

为给出一致界，记 \(T\) 为上述随机变量。其矩母函数为
\[
 \mathbb E e^{uT}=\prod_{l=0}^k(1-u/(K+l))^{-1}.
\]
按幂级数系数比较，\(\mathbb E T^a/a!\le\binom{k+a}a K^{-a}\)。因此对 \(0\le a\le4k\) 有 \(\mathbb E T^a\le(5k/K)^a\)，这也保证固定次数时的一致可积性。展开 \(Q_j\) 后，对 \(3\le j\le 4k\) 得
\[
 |M_j(Z)/B_K|\le C^j/(j-3)! .
\]
结合[平方卷积](gamma_prevost_square_zh.md)中的 \(|c_j|\le C^j j!\)，可用可和级数控制，故
\[
 \Psi(\tau)=\sum_{j\ge1}c_j Q_j(\tau)^2.
\]
此级数在紧区间上一致收敛，且 \(Q_1(0)=1,Q_2(0)=-6\)，其余全零。Taylor 余项乘 \(\|Z\|_1^2\) 后为 \(e^{O(k)}(Ck/K^2)^{4k}=o(B_K^2)\)。所有含 \(P\) 的项至多 \(e^{O(k)}(k/K)^{6k}\)，对充分小的固定 \(\delta\) 为 \(o(B_K^2)\)，因为 \(h(\delta)=\delta\log(1/\delta)+O(\delta)\)。

相同的计算单独用于 \(Z\) 时不需有理假设，就得到同样的非零主项。故仅凭这个分母下界无法检出 \(\gamma\) 的有理性。

