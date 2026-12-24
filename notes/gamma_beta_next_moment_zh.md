# 右端差分中的下一个有理矩

取[加权判据](gamma_backward_beta_zh.md)的 \(N=6p,\ h=p-1,\ L=p+1\)。令
\[
 z_r=b_r/\binom{N-1}{h+r},\qquad T=\sum_t c_{t-1}/(t+h).
\]
有恒等式 \(NT=\sum_r z_r\)。事实上，将 \(D(t)/(t+h)\) 除法展开，次数小于 \(h\) 的多项式部分在 \(B_r\) 下消去，余项为 \(D(-h)/(t+h)=1/(t+h)\)。对它作 \(h+r\) 阶差分得 \(\operatorname{Beta}(M-r,h+r+1)\)。

在[移动解](gamma_four_nodes_zh.md) \(q_t=c_{t-1}/p\equiv Q_j(t)\) 上，\(T\) 在 \(p\) 处整且
\[
 T\equiv\sum_{k=1}^5 q_{kp+1}/(k+1)\equiv-3/2+5/3=1/6\pmod p .
\]
当 \(j=(p+1)/2\) 时，另两项的贡献为 \(-4/4+6/6=0\)。所以移动族的张成空间中，\(A_0\equiv-3T/10\pmod p\)。这可检测非零性。仅用分母给出的实数下界是 \(1/\operatorname{lcm}(L+h,\ldots,N+h)\)。

## 加权对偶向量

在 \(Cw=0\) 的实空间中有
\[
 x\gamma-A_0=\sum z_r a_r,\qquad
 a_r=\binom{N-1}{h+r} F_r
 =\frac{1+O(1/\log p)}{hN\log^2 h}.
\]
最后的估计对所有 \(r\) 一致。设 \(U\) 具有参数 \(M-r,h+r+1\) 的 Beta 分布，\(t\) 独立且密度为 \(ht^{h-1}\)。则 \(hNa_r\) 是
\(1/(\pi^2+\log^2(U(1-t)/t))\) 的期望。令 \(X=\log U+\log(h(1-t))-\log t\)。有 \(\mathbb E|X|=O(1)\)，因 \(\mathbb E U^{-1}=N/(M-r-1)=O(1)\)，且 \(\Pr(h(1-t)<u)\le u,\ \Pr(h(1-t)>u)\le e^{-u}\) 对 \(0<u<h\) 成立。正尾 \(X>(\log h)/2\) 的概率至多 \(2^{-h}+e^{-\sqrt h/2}\)。在其余部分，对 \(X\) 用中值定理即得估计。

若 \(\gamma=a/b\)，则 \(b(a_r)_r\) 在上述实空间的正交投影属于该处整数解格在 \(z\) 坐标中的对偶格，且对所有 \(p\nmid b\) 非零，因在移动解上内积模 \(p\) 为 \(b/20\)。其范数为 \(O_b(p^{-3/2}/\log^2p)\)。

令 \(V\) 为所有 \(\|z\|_2\le p^{3/2}\) 的整数解的 \(z\) 坐标张成的实空间。若 \(\gamma\) 有理，充分大时误差在 \(V\) 上恒为零。于是
\[
 \|\operatorname{proj}_V{\bf1}\|_2/\sqrt{\dim(\text{环境空间})}=O(1/\log p).
\]
若能证明此比值沿无穷多个素数有固定正下界，即得无理性。此处用的是实正交投影，模 \(p\) 的非零值不能直接给出这样的角度估计。
