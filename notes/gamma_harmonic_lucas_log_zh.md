# 素数对数的独立性与调和数余项的超越次数

取有限行的有理权重 \(a_{n,k}\)，列指标 \(k\ge1\)。记
\[
 B_n=\sum_k a_{n,k},\quad
 L_n=\sum_k a_{n,k}\log k,\quad
 E_n=\sum_k a_{n,k}(H_k-\log k-\gamma).
\]
设 \(c_{n,p}=\sum_k a_{n,k}v_p(k)\)。以下推导尚待复核。

## 两种使素数集合无限的条件

第一种是[有理生成函数](gamma_harmonic_rational_weights_zh.md)的两个归一化条件加上 \(B_n\) 无穷多次非零。若所有行只涉及固定有限多个 \(c_{n,p}\) 非零的素数，前文的结论与此矛盾。

第二种条件是行支撑在 \(k\le C(n+1)\) 且存在固定 \(m\ge1\) 使 \(B_m\ne0\)。假设对所有充分大素数 \(p\) 及 \(1\le j\le C(m+1)\) 有
\[
 a_{pm,pj}\equiv a_{m,j}\pmod p
\]
且参与同余的数均在 \(p\) 处整。则
\[
 c_{pm,p}=\sum_{j\ge1}a_{pm,pj}\equiv B_m\not\equiv0\pmod p.
\]
这里 \(p^2>C(pm+1)\)。例如对有理 Laurent 多项式 \(P(t,\mathbf x)\)，取
\(a_{n,k}=[t^k\mathbf x^0]P(t,\mathbf x)^n\)，由模 \(p\) 的 Frobenius 等式立即得到上述同余。只取正 \(k\) 即可。

## 采用 Schanuel 预印本的结论

以下采用 [OpenAI 预印本的 Schanuel 陈述](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)。任意不同素数的实对数有理线性无关，指数均为代数数，故这些实对数代数独立。

若有限行集 \(I\) 对应的 \(c_{n,p}\) 矩阵秩为 \(r\)，由线性换元，\(L_n\ (n\in I)\) 的超越次数为 \(r\)。因此
\[
 \operatorname{trdeg}_{\mathbb Q}\mathbb Q(E_n:n\in I)\ge r-1.
\]
因为添加一个 \(\gamma\) 即能恢复所有 \(L_n\)。若 \(\gamma\) 代数，下界可改成等式 \(r\)。当出现的素数无限时，行秩无限，故任何一条由上述两种条件得到的 \(E_n\) 序列都不能由固定有限个复参数和四则运算生成。特别地它不满足最终有效的非平凡线性多项式系数递推，即使允许复系数。

第二种条件还给出定量结论。对大 \(X\) 取 \(X<p\le 2X\) 的素数，行 \(pm\) 在这些素数上的支撑数至多 \(2C(m+1)+1\)，且对角非零。由一组基行的支撑并集须覆盖所有列，秩至少为该区间素数个数除以这个常数。故截至 \(N\) 的超越次数为 \(\gg N/\log N\)，而素数总数给出同阶上界。

## 缺口

这些结论兼容 \(\gamma\in\mathbb Q\)。即使发现某些行存在代数关系，也须证明关系使超越次数严格低于系数矩阵秩，才能推出 \(\gamma\) 超越。
