# 同一组整数样本的两个导数

固定 \(p\ge5\)，\(q=p^h,\ h\ge1,\ 1\le r<q,\ (p,r)=1\)。令
\[
 Y_{r,q}(s)=(q/r)^s\Gamma(r/q+s)/\Gamma(r/q).
\]
其非负整数样本为 \(\prod_{j<m}(1+jq/r)\)。记其复导数和唯一连续局部插值在零的导数为 \(D_\infty,D_p\)。在两端固定同一代数单位根 \(\zeta_q\) 的嵌入，并取 \(\log_p p=0\)。有
\[
 D_v=-\gamma_v-\log_v r+\sum_{a=1}^{q-1}\zeta_q^{-ar}\log_v(1-\zeta_q^a),
 \qquad v=\infty,p .
\]
这里 \(\gamma_\infty=\gamma\)，局部常数依 [Chatterjee–Gun 第 2 节，定理 2.1](https://www.impan.pl/shop/publication/transaction/download/product/82806?download.pdf=#page=5) 约定为
\[
 \gamma_p=-\frac{p}{p-1}\lim_{k\to\infty}
 p^{-k}\sum_{1\le j<p^k,\ p\nmid j}\log_p j .
\]

复端用 [Gauss 展开](gamma_dwork_rational_zh.md)。局部端由 [递推插值](gamma_dwork_recurrence_zh.md) 在 \(m=p^k\) 上取对数再除以 \(p^k\)，极限为
\(-\log_p r-q\gamma_p(r,q)\)，引用上述 Diamond 公式即得。局部导数还有直接估计
\[
 D_p\equiv -q/(2r)\pmod{p^{2h}},
\]
因为幂和展开中 \(k\ge2\) 的项赋值至少 \(hk-v_p(k)-\lfloor\log_p(k+1)\rfloor\ge 2h\)。

## 求和与模素数约束

取 \(q=p\) 对所有 \(1\le r<p\) 求和。由于非平凡加性特征之和为 \(-1\)，且 \(\prod_{a=1}^{p-1}(1-\zeta_p^a)=p\)，得到
\[
 \sum_r D_v(r,p)+\log_v((p-1)!)+\log_v p=-(p-1)\gamma_v.
\]
在局部端 \(\log_p p=0\)，且 \(\sum_r 1/r\equiv0\bmod p\)，于是
\[
 \gamma_p\equiv-\frac{\log_p((p-1)!)}{p-1}
 \equiv-pW_p\pmod {p^2},\qquad W_p=\frac{(p-1)!+1}{p}.
\]
最后一步由 \(-(p-1)!=1-pW_p\) 得出。特别地 \(\gamma_p\in p\mathbb Z_p\)。

假定 \(\gamma=A/B\)，其中 \(B>0\)。令
\[
 T_v=B\left(\sum_r D_v(r,p)+\log_v((p-1)!)+\log_v p\right)+(p-1)A .
\]
则 \(T_\infty=0\)，而 \(T_p\equiv-A\bmod p\)。若能把这个零关系传递到无穷多个素数的模 \(p\) 约化，必有 \(A=0\)，与 \(\gamma>0\) 矛盾。

**逻辑检查**　限于这组 \(T_v\)，命题“对任意整数 \(A,B\) 且 \(B>0\)，若 \(T_\infty=0\)，则无穷多素数上 \(T_p\equiv0\bmod p\)”与 \(\gamma\) 无理等价。无理时前件始终为假。因此插值和局部同余本身未能证明无理性。要借助周期比较，需要独立建立涵盖这些导数和常数项的关系传递定理。


