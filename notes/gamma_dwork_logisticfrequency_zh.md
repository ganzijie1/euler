# 整数对数的同时逼近限制

令 \(B=6QR\asymp N^2\log^7 N\)，其中 Q 和 R 采用[统一网格](gamma_dwork_logisticladdershared_zh.md)的记号。对充分大的 N，任意 \(1\le |t|\le e^{N\log N}\) 以及任意实数 a，成立
\[
 \sum_{n=1}^B\|t\log n-a\|_{\mathbb R/\mathbb Z}^2\gg 1/\log N .
\]
这里允许对数有共同平移。证明从平移多项式的选择开始，不需对数线性形式的外部下界。

取 \(e_n\) 为括号中数的平衡代表，记 \(E=\sum e_n^2\)。独立等概率地取 \(u_j=0,1\ (0\le j\le R)\)。对固定整数 m 使 \(1\le m,\ m+QR\le B\)，由指数矩估计
\[
 \Pr\left(\left|\sum_j(u_j-1/2)e_{m+Qj}\right|>s\right)\le2\exp(-2s^2/E).
\]
这是把各项的双曲余弦用 \(\cosh x\le e^{x^2/2}\) 估计后优化。取 \(s=\sqrt{E\log(4B)}\)，对所有 m 作联合界，至少一半的子集满足全部上界。若 E 为零则直接取全部子集。

由[矩碰撞计数](gamma_dwork_logisticrecurrence_zh.md)，其中有两个不同子集的前 M 阶矩相同，\(M=\lceil4N\log N\rceil\)。相减得到 c。删除起始零项并归一化符号后，同一估计仍可用，因统一网格使用的平移不超过 \(4QR+1\)，删除零项导致的偏移至多 QR。故相应步长均满足
\[
 \|t F(m/Q)\|_{\mathbb R/\mathbb Z}\le2s.
\]
这里用了 \(\sum c_j=0\) 消去共同平移以及 \(\log Q\)。选 \(Y=1/(4|t|)\)，由统一网格可取步长使 \(|t F(m/Q)|\) 在 \([0.225,0.275]\)。所以 \(2s\ge0.225\)，得到结论。

## 各素数的代价

取 \(a=0\)。令 \(\Omega(n)\) 是计重数的素因子个数。由三角不等式和 Cauchy 不等式，
\[
 \sum_{n\le B}\|t\log n\|^2
 \le \frac{\log B}{\log2}\sum_{p\le B}\|t\log p\|^2\sum_{n\le B}v_p(n)
 \le \frac{B\log B}{\log2}\sum_{p\le B}\frac{\|t\log p\|^2}{p-1}.
\]
因而最后的带权素数和至少为常数乘 \(1/(B\log^2 N)\)。该界反映了通用构造的频率分离程度，尚未利用欧拉常数的具体取值。

## 改成绝对正常数

实际上上式中的 \(1/\log N\) 可换成绝对正常数。令 \(V_m=\sum_{j=0}^R e_{m+Qj}^2\)。将随机投影 \(\sum_j(u_j-1/2)e_{m+Qj}\) 乘 10 后四舍五入，得到整数随机变量 \(X_m\)。其 Shannon 熵（自然对数）满足
\[
 H(X_m)\ll V_m\quad(0\le V_m\le 1).
\]
事实上尾估计为 \(\Pr(|X_m|\ge h)\le 2\exp(-h^2/(200V_m))\) 对 \(h\ge1\) 成立。与概率正比于 \(\exp(-|h|/(400V_m))\) 的整数分布比较，熵至多为归一化常数的对数加上 \(\mathbb E |X_m|/(400V_m)\)，得到上述界，零方差时直接成立。

每个 \(e_n^2\) 最多出现 \(R+1\) 次，故
\[
 H((X_m)_m)\le\sum_m H(X_m)\ll(R+1)E
\]
只要 \(E\le1\)。另一方面，普通矩向量的熵至多
\(\sum_{j=0}^M\log(1+(R+1)^{j+1})\le R/4\)
对充分大的 N 成立。若 E 小于充分小的绝对常数，则这些全部数据的联合熵严格小于 \((R+1)\log2\)，故有两个不同子集的数据完全一致。按上文相减得到的 c 在每个相关投影上的绝对值不超过 \(1/10\)，与 \(0.225\) 下界矛盾。因此
\[
 \boxed{\displaystyle\inf_{1\le|t|\le e^{N\log N},\ a\in\mathbb R}
 \sum_{n\le B}\|t\log n-a\|^2\gg1.}
\]
相应的素数带权和下界提高为 \(\gg1/(B\log B)\)。

## 扩大取样区间

令 \(X\ge2B\)，取 \(U=\lfloor X/B\rfloor\)。对每个 \(k\le U\)，取平移量 \(a-t\log k\) 得
\(\sum_{n\le B}\|t\log(kn)-a\|^2\gg1\)。
只取 \(U/2<k\le U\) 的素数，相同整数在左端至多重复 \(O(\log X/\log U)\) 次，故
\[
 \sum_{n\le X}\|t\log n-a\|^2\gg\frac{X}{B\log X}.
\]
这里可将 \(B\) 取为 \(O((\log |t|)^2(\log\log |t|)^5)\)，由 \(N\log N\sim\log |t|\) 得出。若 \(U\ge B\)，则只取 \(k>B\) 时各乘积表示均唯一，选取素数仍损失一个对数因子。
