# 对短向量的整个实张成空间检验非零性

取同一长度 N 的一组线性无关整系数 \(H_i=P_i/t^2\)，消去对数且 \(S_i\) 为整数。要求每个 \(H_i\) 被 \((1-t)^r\) 整除。按[端点展开](gamma_cm_gregoryendpointexp_zh.md)取有理数 \(v_i=E_r(H_i)\) 和
\[
 K_i=H_i(t)(t/(1-t))^r,\qquad M_{ij}=\int_0^1 K_i K_j\,d\nu,\qquad
 \beta=\frac{(N-1)!r!}{(N+r)!}.
\]
M 是正定有理矩阵。若
\[
 \mathcal R=\frac{2v^{\mathsf T}M^{-1}v}{\beta^2}>1,
\]
则某个原向量满足 \(L_i\gamma+S_i\ne0\)。确实，若全部为零，则整个实张成空间上
\[
 |a^{\mathsf T}v|^2\le\frac{\beta^2}2 a^{\mathsf T}Ma
\]
成立。取 \(a=M^{-1}v\) 即矛盾。因此只要基向量各自的误差一致趋于零，就无须估计该实数组合的算术高度。

[计算](verify_gamma_gregoryspan.py)取 \(r=1\)，对六个长度按 Laurent 上界排序并逐步扩大空间。长度 30、40、50、60、72、80 首次通过检验的维数依次为 13、19、24、32、38、41。长度 80 的 41 维空间给出 \(\mathcal R\approx10569\)，其中单列最大值约 3261。这些是有限计算，尚缺无穷多长度上该二次型的下界。

## 有理假设下，整个空间上的指数压缩

更直接的检验只用 H 本身的普通平方积分作 Gram 矩阵 \(G_{ij}=\int_0^1 H_iH_j\)。若所有基向量 \(L_i\gamma+S_i=0\)，且 \(H_i\) 均被 \((1-t)^m\) 整除，则对 \(1\le r\le m\) 有
\[
 \sqrt{v^{\mathsf T}G^{-1}v}\le
 \frac12\left(\frac{e^2Nr}{m^2}\right)^r .
\]
事实上，任何实线性组合 H 满足
\[
 |H(t)|\le\|H\|_\infty \min\{1,(eN/m)^{2m}(1-t)^m\}
\]
由[高阶 Markov 估计](gamma_cm_gregorysign_zh.md)及端点 Taylor 余项得到。故 \(\|K_r\|_\infty\le(eN/m)^{2r}\|H\|_\infty\)。又由移位 Legendre 展开
\(\|H\|_\infty\le (N-1)\|H\|_2\)，因为各归一化列平方上界之和为 \((N-1)^2\)。代入[端点余项](gamma_cm_gregoryendpointexp_zh.md)和 \(\beta\le r^r/N^{r+1}\)，再取算子范数即得。

固定 \(\eta>0\)。若基向量的区间范数均至多 \(e^{-\eta N}\)，则由整数端点系数与同一 Markov 界，可统一取 \(m=\lfloor c_\eta N\rfloor\)。若 \(\gamma\) 有理，则充分大时基向量全部满足零关系。因此令 \(r=\lfloor m^2/(16N)\rfloor\)，上式右边小于 \(2^{-r}\)。所以无穷多个 N 上只要能找到这种空间且相应有理数 \(v^{\mathsf T}G^{-1}v>4^{-r}\)，就可证明无理性。尚需独立给出此二次型的下界。
