# 固定倍数区间中的二阶整数表示

沿用[二阶判据](gamma_sondow_tailcriterion_zh.md)，令 \(2<\alpha<\beta<3\) 固定。对充分大的 \(J\) 与 \(N\ge 10^5 J\)，若在 \(J\le j\le N\) 中无法用 \(|b_j|\le j^\beta\) 达成
\[
 \prod[j(j+1)]^{b_j}=2,\qquad \sum b_j r_j\in\mathbb Z,
\]
则存在整数 \(C\) 满足
\[
 0<|C|\ll J^{4-\alpha},\qquad \|6C\gamma\|\ll N^{-\alpha}\log N. \tag{1}
\]
这使无理性等价于在无穷多个区间 \([2^k,10^5\,2^k]\) 中达成上述表示。

## 有限对偶与五阶差分

按前篇有限傅里叶密度，表示失败时 \(e^{2\pi i u(2)}\) 的期望为零，而任一约束 \(\|\chi(r_j)+u(m_j)\|\le j^{-\alpha}\) 失败的总概率为 \(o(1)\)。因此有同时满足全部约束且 \(\|u(2)\|\ge1/8\) 的同态。

在[消元多项式](gamma_sondow_character_zh.md)中，二阶取 \(F=1+t\)，得
\[
 U=(1-t)(1+6t+t^2),\quad V=-8(1-t^2),
 \quad U(2\theta+1)V-2V\theta U=8(t-1)^5 .
\]
故在 \(J\le j\le N/3\) 有 \(\|\Delta^5(8y_j)\|\ll j^{1-\alpha}\)，其中 \(y_j=\chi(1/j)\)。选实数提升 \(w_j\) 使这五阶差分在实数中有同一上界。整数 \(jw_j\) 的六阶差分为 \(O(j^{2-\alpha})\)，故为零。于是 \(jw_j=T(j)\)，次数至多五。Newton 插值给出 \(120T\in\mathbb Z[t]\)。令 \(D=960,C=120T(0)\)。由
\[
 120\Delta^5 w_j=-\frac{120 C}{j(j+1)\cdots(j+5)}
\]
得 \(|C|\ll J^{7-\alpha}\)。且 \(D y_j=C/j\bmod1\)，对 \(j<J\) 也可取其在 \([J,2J]\) 中的倍数推回。由此
\[
 D\chi(r_j)=C r_j\bmod1\qquad (j\le N/4).
\]

## 缩小整数参数

令 \(I_j=I_{2,j-1},\ v(k)=D u(k)+3C\log k\)。在圆群中
\[
 v(j)+v(j+1)=-6C\gamma+C I_j+O(j^{-\alpha}).
\]
将 \(2j+1\) 和 \(2j\) 两式相减，左侧为 \(v(j+1)-v(j)\)。故对 \(J\le j\le N/10\)，
\[
 2v(j)=-6C\gamma+C L_j+O(j^{-\alpha}),\quad
 L_j=I_j+I_{2j}-I_{2j+1}.
\]
再比较 \(2j,j\)，得
\[
 2v(2)=C(L_{2j}-L_j)+O(j^{-\alpha})\qquad (J\le j\le N/20).
\]
由积分定义，\(I_j\sim c_0j^{-4}\)，其中 \(c_0=\int_{a,b>0} e^{-a-b}a^2b^2/(a+b)^2\,da\,db>0\)。可置 \(x=e^{-a/j},y=e^{-b/j}\)，利用 \(1/(1-e^{-u})\le1+1/u\) 控制。额外乘 \(1-xy\) 同样得 \(I_j-I_{j+1}=O(j^{-5})\)。

于是 \(L_{2j}-L_j\sim-(15/16)c_0j^{-4}\)，相邻差为 \(O(j^{-5})\)。乘以 \(C\) 后相邻差为 \(O(J^{2-\alpha})=o(1)\)，在 \([J,2J]\) 上对应同一个最接近 \(2v(2)\) 的整数平移。两端相减给出 \(|C|J^{-4}\ll J^{-\alpha}\)。因此 \(2v(j)=-6C\gamma+O(j^{-\alpha})\)，比较 \(j=\lfloor N/30\rfloor\) 与 \(2j\) 得 \(2v(2)=O(N^{-\alpha})\)。又从 \(v(j+1)-v(j)=O(j^{-\alpha})\) 可知 \(v(2)=O(J^{1-\alpha})\)。

取 \(N/25\le 2^k\le N/10\)，则 \(2v(2^k)=2kv(2)=O(N^{-\alpha}\log N)\)，代回便得 (1) 第二个界。若 \(C=0\)，则 \(D y_j=0\) 对 \(j\le N/4\) 成立。故 \(y_j=D y_{Dj}=0\) 对 \(j\le N/(4D)\) 成立。在 \([J,5J]\) 上原约束变为 \(u(j)+u(j+1)=O(J^{-\alpha})\)。再按偶下标相减，得 \(u(j+1)-u(j)=O(J^{-\alpha})\) 对 \(J\le j<2J\) 成立。相加得 \(u(2)=O(J^{1-\alpha})\)，与选择矛盾。

## 为什么只需要固定倍数

若充分大的所有二进窗口都表示失败，按 (1) 取 \(C_k\)，并令 \(a_k\) 是最接近 \(6C_k\gamma\) 的整数。相邻两组的行列式满足
\[
 |a_k C_{k+1}-a_{k+1} C_k|\ll k\,2^{k(4-2\alpha)}\longrightarrow0 .
\]
故最终为零，\(a_k/C_k\) 最终固定，极限 \(6\gamma\) 必有理。反方向由[尾部上界](gamma_sondow_tailcriterion_zh.md)成立。
