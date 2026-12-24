# 相容分圆塔的归一化局部对数代数独立

固定 \(p\ge5\)，固定一次 \(\overline{\mathbb Q}\hookrightarrow\mathbb C_p\) 的嵌入。对 \(p\nmid N\) 的全部正整数，令
\[
 u_N=\lim_{h\to\infty}p^{h-1}\log_p(1-\zeta_{Np^h}),\qquad \zeta_j=\exp(2\pi i/j).
\]
以下给出这族数在 \(\mathbb Q_p\) 上代数独立的推导。极限存在和截断误差见[惯性作用](gamma_cotangent_inertia_zh.md)。

## 惯性差值的统一展开

只考虑有限多个互异的 \(N_i\)，取 \(L=\operatorname{lcm}_i N_i,\ m_i=L/N_i\)。令 \(r\to\infty\)，取惯性群元素 \(\sigma_r\) 的分圆特征为 \(1+p^r\)。写
\[
 Z=\zeta_{Lp^{r+1}}=\eta\xi,\quad
 \operatorname{ord}\eta=L,\quad\operatorname{ord}\xi=p^{r+1},
 \quad \omega=\xi^{p^r},\quad d=1/(p-1),\quad e=d/p^r.
\]
可限制到 \(\eta\) 固定的无穷子列。令
\[
 C_i(T)=-(\eta T)^{m_i}/(1-(\eta T)^{m_i}),\qquad
 R_i(T)=m_i(C_i(T)-C_i(T)^p).
\]
则
\[
 V_{i,r}=\frac{\sigma_r u_{N_i}-u_{N_i}}{p^r(\omega-1)}
 =R_i(\xi)+E_{i,r},\qquad v_p(E_{i,r})\ge d/2
\]
对充分大 \(r\) 成立。

在第 \(r+1\) 层，分子除以 \(p^r\) 得 \(\log_p(1+C_i(\xi)(\omega^{m_i}-1))\)。以后各层经上述归一化的误差赋值至少 \(1-e-d\)。有 \(v_p(C_i(\xi))\ge-e\)。在对数中保留一次项和 \(p\) 次项，其余第 \(j\) 项除以 \(\omega-1\) 后赋值至少 \(j(d-e)-v_p(j)-d\)。对 \(j\ge2,\ j\ne p\)，该下界在充分大 \(r\) 时一致不小于 \(d/2\)，按 \(p\) 赋值分组即得。又
\[
 (\omega^{m_i}-1)/(\omega-1)=m_i+O(\omega-1),\quad
 (\omega-1)^{p-1}/p=-1+O(\omega-1).
\]
由 \(m_i^p\equiv m_i\bmod p\) 即得估计。

## 没有固定线性方向能消去首阶差值

函数 \(\overline{R_i}(T)\) 在 \(\overline{\mathbb F}_p\) 上线性无关。若存在关系，在非零系数中选最大的 \(m_i\)，并取 \(\bar\eta T\) 为原始 \(m_i\) 次单位根。只有对应项有极点，且其阶为 \(p\)，矛盾。

据此，对任意固定非零向量 \(A\in\mathbb C_p^s\) 有
\[
 \lim_{r\to\infty}v_p\left(\sum_i A_i V_{i,r}\right)=\min_i v_p(A_i).
\]
先除以赋值最小的坐标。取公共分母 \(D(T)=\prod_i(1-(\eta T)^{m_i})^p\)。多项式 \(H=\sum A_i R_iD\) 系数整，且约化非零。将 \(H(1+X)\) 展开，设第一个单位系数在 \(X^b\)。因 \(e=v_p(\xi-1)\to0\)，固定有限个低次非单位系数最终都不能抵消此项，故 \(v_p(H(\xi))=be\)。同理 \(v_p(D(\xi))=b'e\)。所以商的赋值为 \((b-b')e\)，而 \(E_{i,r}\) 的估计保证误差不影响它。只存在有限多个 \(\eta\)，故极限对完整序列成立。

## 代数独立

若有非零 \(\mathbb Q_p\) 系数多项式关系，取总次数最小者 \(P\)。记 \(u=(u_{N_i})\)，由特征零及最小性，梯度 \(A=\nabla P(u)\ne0\)。以 \(\sigma_r\) 作用，得到
\[
 0=\frac{P(\sigma_r u)-P(u)}{p^r(\omega-1)}
 =\sum_i A_i V_{i,r}+O_p(p^r).
\]
这里 \(V_{i,r}\) 一致有界，因为 \(v_p(V_{i,r})\ge-pe\)。但上节给出线性部分赋值收敛到有限值，矛盾。

上述论证只涉及局部数。所有实端的 \(Y_{N_i p^h}\) 均趋于同一个 \(\gamma\)，故若用前文的 \(Z_h\) 归一化，实端不同坐标之差趋零，局部却代数独立。这是直接传递极限关系所遇到的另一个障碍。

[有限域矩阵检验](../check_gamma_cotangent_rank.py)取消公共的变量旋转 \(\eta\)，对 \(p=5,7,11,13,17,19\) 及全部 \(1\le m\le40,\ p\nmid m\)，清分母后计算系数矩阵的秩。六组均满行秩，依次为 \(32,35,37,37,38,38\)。
