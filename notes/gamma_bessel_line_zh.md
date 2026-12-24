# 五阶方程的快速衰减直线

[OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)对代数端点使用路径行在 Galois 作用下的张成性质，再用[周期估计的固定直线判据](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)。这里研究五阶递推的实直线，目前未构造定理所需的比较同构及 Galois 作用。

## 唯一性与坐标

取[五个有理解](gamma_bessel_round_zh.md)作为有理结构，顺序为 \(D,U,V,W,Z\)。衰减为 \(o(n^{-5})\) 的实解构成一条直线。它在这组基下的射影坐标为
\[
 \Lambda(H)=(1-2HJ,-2HI,2I,IJ,I^2).
\]
事实上由[正极点公式](gamma_bessel_cubic_zh.md)及 \([C,B]=V\) 最终成立，
\[
 [E_1,T]=[A_1-IC-2HB,IA_z+JA_1-B]
 =(1-2HJ)D-2HIU+2IV+IJW+I^2Z.
\]
左端为 \(O(\log(2n)/(n^3P^2))\)，其中 \(P=((2n)!/n!)^2\)。右端在五个独立解上非零。另四个独立方向可用 \(D,u,v,e\) 取出，因为 \(D\to\infty\)，且[三系数分离](gamma_bessel_separate_zh.md)说明其余三列的五次以内奇次项具有可逆系数矩阵。这也完成实解空间的分解。

如果实解 \(f\) 满足 \(\limsup n^6\|f_n\|<1/69120\)，则从 \(f\) 中减去一个有理组合 \(\alpha D+\beta U+\delta V\) 后，恰好落到这条直线上。因为相减后 \(O(n^{-6})\)，故满足刚才的唯一性条件。

## 对平移的检测

置 \(\kappa=K_0(2)=H-\gamma I\)。把上述五个坐标中的 \(H\) 同时换为 \(\kappa\)。所得解与快速解的差精确为
\[
 2\gamma I(JD+IU)=2\gamma I^2 u .
\]
因此两条射影线不同，且以最后一个坐标归一后，第二个坐标之差恰为 \(2\gamma\)。若写
\[
 T_b(x_1,x_2,x_3,x_4,x_5)
  =(x_1+b x_4,x_2+b x_5,x_3,x_4,x_5),
\]
则把一条线送到另一条线的唯一参数是 \(b=2\gamma\)。这个变换保持有理结构当且仅当 \(\gamma\) 有理。它保留二次型
\(4x_1x_5-4x_2x_4-x_3^2\)，两条线均在其零锥上。由于全部实参数 \(b\) 均保持该二次型，单用此不变量无法排除有理的 \(b\)。

设 \(\mathcal F\) 为五阶方程实解空间，\(\mathcal F_{\le 0}\) 是其中有界的解，\(\mathcal F_{<-5}\) 是上述快速直线。平移在解系数上的像差为 \(b(x_4D+x_5U)\)。对整组解都保留有界性所需的 \(b\) 只有零，因为 \(W-2RD\) 有界，平移后多出 \(bD\)。故只要能从先验算术条件推出整个有界空间由该平移保持，就产生矛盾。现有有理性假设只给出有理矩阵。它不蕴含这个有界性条件。
