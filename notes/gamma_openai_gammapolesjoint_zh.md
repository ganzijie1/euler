# 联合消去的精确方程与所需节点上界的下限

取有理系数 \(v_{m,n}\)，下标 \(1\le m\le M,\ 0\le n\le N\)。把[极点消去多项式](gamma_openai_gammapoles_zh.md)中的 X 换成 \(x+L_m\)，其中 \(L_m=\sum_{p\mid m}v_p(m)L_p\)，p 为素数。定义
\[
 b_{m,d}=\sum_{n=d}^N v_{m,n}[t^{n-d}]A_m(t),\qquad
 h_{m,j}=[t^j]A_m(t)^{-1}.
\]
这是可逆有理线性变换，逆变换为 \(v_{m,n}=\sum_{d\ge n} b_{m,d}h_{m,d-n}\)。

要求组合在形式上消去所有 ζ 和对数变量，且 x 保留为不定元。充要条件为
\[
 \sum_m b_{m,d}L_m^r=0\quad ((d,r)=(1,1)\ \text{或}\ 2\le d\le N,\ 0\le r\le d).
\]
事实上组合为 \(\sum_{d,r}\sum_m b_{m,d}L_m^rP_{d-r}(x,Y,Z)/r!\)。按权 d 和对数次数 r 分离，所有 \(r>0\) 的系数必须消失，\(r=0,d\ge2\) 也必须消失。这里 d=1 时常数矩保留以产生 x。
得到实际误差
\[
 \sum_{m,n}v_{m,n}(1-q_{m,n}(\gamma))
 =\sum_m b_{m,1}(H_m-1-\gamma)
 +\sum_{d\ge2,m} b_{m,d}\sum_{j=1}^d h_{m,j}.
\]
因为 \(h_{m,1}=H_m-1\)。这表明高阶项只提供有理修正。

## 全部高阶向量的基

对每个 \(d\ge2\)，相应的条件等于消去素因数指数向量的所有次数至多 d 的多项式。写 \(\Omega(s)=\sum_p v_p(s)\)。对每个 \(s\le M,\ \Omega(s)>d\)，定义向量
\[
 B_s(m)=\mathbf 1_{m\mid s}(-1)^{\Omega(s)-\Omega(m)}
 \prod_{p\mid s}\binom{v_p(s)}{v_p(m)} .
\]
这些向量给出全部解的一组基。它们是总阶 \(\Omega(s)\) 的混合有限差分，满足条件，且在 m=s 取 1，更大 m 取零。用它们逐个消掉 \(\Omega(s)>d\) 的坐标后，余下坐标由测试多项式 \(\prod_p\binom{v_p(m)}{v_p(s)}\) 逐个消掉，按 s 递减即可。

因此若实际最高阶 \(N\ge2\)，则 \(M\ge 2^{N+1}\)。取 \(s=2^{N+1}\) 并令 \(b_{\cdot,N}=B_s\)，其余 b 取零，再作逆变换即可达到这个节点界。此结论限于保留形式变量 x 的联合消去。
