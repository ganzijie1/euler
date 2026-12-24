# 删去三的倍数后 Euler–Maclaurin 余项的符号

令 \(N=4^k,\ m=(N-1)/3,\ \beta=\gamma+\log(3)/2\)。取偶数 \(h=2d\ge2\) 并定义
\[
 Q_{N,h}=\frac{3H_N-H_m}2-\sum_{j=1}^h \frac{C_j}{N^j},\qquad
 C_j=\frac{(-1)^{j+1}}{2j}\left(3B_j(1)-3^j B_j(2/3)\right).
\]
于是 \(Q_{N,h}-\log N\) 是[伸缩斜率](gamma_quantum_inertia_orbit_zh.md) \(-b_3/2\) 的候选逼近。记 \(E=Q_{N,h}-\log N-\beta\)，\(T=h! (3/(2\pi N))^h/N\)。有绝对正常数 \(c,C\)，使
\[
 \frac{cT}{1+(h/N)^2}\le(-1)^{d+1}E\le CT(1+h/N).
\]

## 积分表示

记 \(K_a(t)=1/t-e^{-at}/(1-e^{-t})\)。由 digamma 的积分或对 \(x\) 求导并比较无穷远常数，
\[
 \psi(x+a)-\log x=\int_0^\infty e^{-xt} K_a(t)\,dt.
\]
所以未扣除修正项的误差是 \(K(t)=3(K_1(t)-K_{2/3}(3t))/2\) 的 Laplace 积分，在 \(N\) 处取值。由 Bernoulli 多项式生成函数，扣除修正项对应于去掉 \(K\) 至 \(h-1\) 次的 Taylor 多项式。

写 \(\omega_l=2\pi l\)，\(\chi\) 为模 3 非平凡实特征。对 \(a\) 作 Fourier 展开，配对相反频率，得
\[
 K(t)=\frac34-\frac32\sum_{l\ge1}\frac{t}{t^2+\omega_l^2}
 -\frac92\sum_{l\ge1}\frac{t}{9t^2+\omega_l^2}
 -\frac{3\sqrt3}2\sum_{l\ge1}\frac{\chi(l)\omega_l}{9t^2+\omega_l^2}.
\]
事实上 \(K_a\) 的非零频率系数是 \(-1/(t+2\pi i l)\)，在 \(a=1\) 的端点须加 \(1/2\)。再用 \(2\cos(4\pi l/3)=3\mathbf1_{3\mid l}-1\) 即得。

## 同号余项

三组分式各取分母的几何级数前 \(d\) 项。余下的各个原分式分别乘上 \((-t^2/\omega_l^2)^d\) 或 \((-9t^2/\omega_l^2)^d\)。取出公共符号后，末组中 \(l\) 的绝对权重相对于 \(l=1\) 至多 \(l^{1-h}\)，且随 \(l\) 递减。按 \(3j+1,3j+2\) 配对后为正，首对至少保留首项的一半。上界也由交错级数估计得到。其余两组已绝对收敛，且符号一致。

因此修正后核的绝对值下界为常数乘
\((3t/(2\pi))^h/(1+t^2)\)，上界为常数乘
\((3t/(2\pi))^h(1+t)\)。积分给出上界。下界只用 \(t\le2(h+1)/N\) 的部分，按均值估计该段至少保留 \(e^{-Nt}t^h\) 总质量的一半。
