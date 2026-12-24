# 双重节点的三个渐近系数彼此独立

设 \(r\) 是非零整数，\(y\) 是任意实数。则
\[
 \limsup_{n\to\infty} n^6\|D_n(y-4rH_n)\|\ \ge\ 1/69120.
\]
特别可取 \(y=2rK_0(2)/I_0(2)\)。这一步对 \(\gamma\) 无任何算术假设。

## 递推的算术结论

对任何满足[五阶齐次递推](gamma_bessel_five_zh.md)的实序列 \(f_n\)，若 \(\limsup n^6\|f_n\|<1/69120\)，则最近整数 \(k_n\) 最终属于 \(D,U,V\) 的有理张成空间。理由是[舍入证明](gamma_bessel_round_zh.md)与[交替方向排除](gamma_bessel_41_zh.md)在得到 \(\mathcal L k=0\) 以前，只用到了 \(\mathcal L f=0\) 和误差上界。随后用两个素数下标 \(p,p+1\) 排除 \(W,Z\) 的步骤仅依赖整数性。

## 三列系数

沿用[三项展开](gamma_bessel_odd_zh.md)与[三次衰减](gamma_bessel_cubic_zh.md)的 \(u_n,v_n,e_n,d,I,N\)。把修正系数视为变量 \(d\) 的函数，记列 \(c=(c_1,c_3,c_5)^{\mathsf T}\)。将三个序列在 \(N^{-1},N^{-3},N^{-5}\) 上的系数分别记为列，余项均为 \(O(N^{-7})\)。则
\[
 \operatorname{coef}(u_n)=c''/(8I),\qquad
 \operatorname{coef}(v_n)=-c'/4,\qquad
 \operatorname{coef}(e_n)=I c .
\]
实际上在双重求和中把 \(L_i,M_j\) 同时减去 \(2s\)，得到关于 \(s\) 的二次式。这只把展开中的 \(d\) 变成 \(d+s\)。原行列式变成
\[
 [C+2RB-2s B,\ E_1-2s I T]
 = e_n-2s[B,E_1]-2sI[C+2RB,T]+4s^2I[B,T].
\]
由 \([B,C]+V_n=o(1)\) 且两者为整数，最终 \(V_n=-[B,C]\)，因 \(C+4H_nB\) 为整数行。故 \([B,E_1]=D_n+IV_n=Iv_n\)。又 \(I[C+2RB,T]=Iv_n-[E_1,T]\)，最后一个行列式比任意负幂小。用 \(Iu_n=[B,T]\) 比较 \(s\) 的系数即得。余项的比较也可固定 \(s=0,\pm1\) 后插值完成。

直接代入多项式得到
\[
 \det(c'',c',c)=-3/256,\qquad
 \det(\operatorname{coef}(u_n),\operatorname{coef}(v_n),
       \operatorname{coef}(e_n))=3/8192.
\]
所以这三个序列的任何非零实线性组合都不可能是 \(o(n^{-5})\)。

## 排除调和数项

取 \(f=yD-rW\)，其中 \(W_n=B_n+4H_nD_n=2RD_n-e_n\)。因为 \(rB_n\) 为整数，\(\|f_n\|=\|D_n(y-4rH_n)\|\)。若上极限小于所给常数，则有
\[
 f_n-(\alpha D_n+\beta U_n+\delta V_n)=O(n^{-6})
\]
对某组三个有理数成立。除以 \(D_n\) 取极限，主项必须抵消，剩下
\[
 r e_n-\beta u_n-\delta v_n=O(n^{-6}).
\]
由三阶行列式，\(r=0\)，矛盾。

同一推导还说明，若将任意固定的三个实数 \(l_1,l_3,l_5\) 用作修正项，令 \(l(N)=l_1/N+l_3/N^3+l_5/N^5\)，则
\(\limsup n^6\|D_n(y-4rH_n)-l(N)\|<1/69120\)
要求
\[
 y-2rR=\alpha-\beta J/I-\delta/I,\qquad
 (l_1,l_3,l_5)^{\mathsf T}=rIc-\beta c''/(8I)+\delta c'/4.
\]
证明时先将 \(l(N)\) 替换为 \(e_n,u_n,v_n\) 的实线性组合，差只有 \(O(n^{-7})\)，于是仍可用齐次递推。若取 \(y=2rE\) 和 \(l=rIc\) 的三个分量，则 \(\beta=\delta=0\)，\(\alpha=-2r\gamma\)，回到待解决的有理性问题。
