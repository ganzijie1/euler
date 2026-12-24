# 有限阶系数的超越性与线性无关性

取[常数项公式](gamma_bernoulli_oddconstant_zh.md)中的 \(K_i\)。有
\[
 r_i K_i=\frac1{\pi^2}-\frac{\alpha_i}{\pi},
\qquad
 \alpha_i=\sum_l\frac{F_i(l)}{2l}\cot\frac{\pi}{2l}\in\overline{\mathbb Q}.
\]
于是每个 \(K_i\) 超越。更强地，\(1,K_0,K_1,\ldots\) 在有理数域上线性无关。此结论只涉及有限线性组合。

## 余切化简

由余切的部分分式，
\[
 \sum_{h\ge1}\frac2{\pi^2(4h^2l^2-1)}
 =\frac1{\pi^2}-\frac{\cot(\pi/(2l))}{2\pi l}.
\]
按 \(F_i\) 求和得到公式。若 \(K_i\) 代数，则 \(\pi\) 满足常数项为 1 的非零代数系数多项式，与其超越性矛盾。

## 导子分离

对每个奇数 \(b>1\)，存在导子恰为 \(b\) 的奇特征 \(\chi\)。在每个奇素数幂 \(p^a\) 上，单位群循环，取生成元对应指数 1 给出本原奇特征。除 \(p^a=3\) 外，亦可取指数 2 给出本原偶特征。用中国剩余定理配成奇特征即可。

令 \(\tau_l=\cot(\pi/(2l))/\mathrm i\in\mathbb Q(\zeta_l)\)，这里 \(l\) 为奇数。乘以共同的 \(\mathrm i\) 不影响线性关系。取有限多个奇数中最大者 \(b\)，在其公倍数 \(M\) 的圆分域内，考察算子
\[
 T=\sum_{a\in(\mathbb Z/M)^\times}\chi(a)\sigma_a,\qquad
 \sigma_a(\zeta_M)=\zeta_M^a .
\]
对 \(l<b\)，\(\chi\) 不经由模 \(l\) 的单位群分解，故 \(T\tau_l=0\)。对 \(l=b\)，利用
\[
 \cot\frac{\pi}{2b}=2\cot\frac{\pi}b-\cot\frac{(b+1)\pi}{2b},
\]
得到 \(T\tau_b\) 等于
\[
 \frac{\varphi(M)}{\mathrm i\varphi(b)}(2-\chi(2))
 \sum_{a\in(\mathbb Z/b)^\times}\chi(a)\cot(\pi a/b)\ne0 .
\]
最后的和等于 \(2bL(1,\chi)/\pi\)，由把余切部分分式按剩余类配对得到，再用 Dirichlet 非消失定理。可参照[奇特征的余切公式](https://www.imsc.res.in/xmlui/bitstream/handle/123456789/387/HBNI%20Th100.pdf?isAllowed=y&sequence=1#page=59)。

由于 \(F_i(6i+1)\ne0\)，最大导子分离给出 \(\alpha_i\) 对 \(i\ge1\) 在有理数域上线性无关，且 \(\alpha_0=0\)。任意 \(1,K_0,\ldots,K_n\) 的有理线性关系乘 \(\pi^2\)，利用 \(\pi\) 超越先分离各次幂，再由上述独立性消去 \(i\ge1\) 的项，剩下的系数也为零。
