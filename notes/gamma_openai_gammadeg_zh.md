# Gamma 一阶导数的域次数与例外点

继续假定[OpenAI 有理点分次结论](gamma_openai_gammalift_zh.md)。令 K 为普通周期分式域。对正有理数 a，置 \(c_a=\psi(a)+\gamma\in K\)，则
\[
 \Gamma'(a)=\Gamma(a)(c_a-\gamma).
\]
因 \(\psi'(a)>0\)，\(c_a\) 为互异实数。

## 单个例外

在全部非整数正有理数中，至多一个 a 使 \(\Gamma'(a)\in K\)。若有两个这样的点 a,b，则
\[
 c_a-c_b=\Gamma'(a)/\Gamma(a)-\Gamma'(b)/\Gamma(b).
\]
左侧为 K 中非零元，右侧是两个非零次数分量之和，即使两次数相同也不可能有零次分量，矛盾。这只用了分次直和。

## 域次数

若 \(\gamma\) 对 K 超越，每个 \(\Gamma'(a)\) 也对 K 超越。否则设 \(d=[K(\gamma):K]\)。除至多 d 个 a 外，
\[
 K(\Gamma'(a))=K(\gamma,\Gamma(a)).
\]
确实，排除可能的单点 \(c_a=\gamma\)。若有固定 K 和该导数的嵌入将 \(\gamma\) 送至 \(\gamma'\ne\gamma\)，因 \(\Gamma(a)^{\mathrm{den}(a)}\in K\)，必有
\[
 |c_a-\gamma'|=|c_a-\gamma|.
\]
对每个不同的共轭，实轴上满足此式的点至多一个。事实上若实部相同且虚部非零便无解，实部不同时平方相减得到一次方程。排除这些点后，所有这种嵌入都固定 \(\gamma\)，进而固定 \(\Gamma(a)\)。由可分性得等式。

特别地，若 \(\gamma\) 有理，在每个导数非零的点，\(\Gamma'(a)\) 的 K 次数恰为 a 的分母。这与上述结论相容。在 \(a=1\) 时分次为零，因而仍未证明 \(\Gamma'(1)\) 无理。
