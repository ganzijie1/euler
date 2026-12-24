# 全部阶数的局部插值与平移

取[负整数插值分类](gamma_dwork_classification_zh.md)所允许的任意 \(R\)。以形式符号 \(g\) 代替 \(\gamma\)，以 \(l_q\) 代替每个素数的 \(\log q\)，令 \(i\pi\) 和 \(\zeta(k), k\ge2\) 留在系数环中。则 \(\log R\) 在原点的 Taylor 展开为
\[
 s\left[d g+\sum_q v_q(a) l_q+m i\pi\right]
 +\sum_{k\ge2}\frac{(-1)^k\zeta(k)}k\left(\sum_u c_u u^k\right)s^k ,
\]
其中 \(m\) 由所选复对数分支确定。每个系数都属于导子
\[
 \partial_g-(p-1)\partial_{l_p}
\]
的核，因为 \(d=(p-1)v_p(a)\)。因此对这些 \(R\) 作任意有限次加、乘、商、微分、取 Laurent 系数，所得形式表达式仍在该核中。这里允许以有理函数作系数，并允许形式 Laurent 展开中出现负次幂。

若所得形式表达式不含 \(l_p\)，它也不含 \(g\)。对某有限组素数 \(S\)，若同一表达式对每个 \(p\in S\) 都有这种呈示，且各个呈示在形式分式域中相同，则它在 \(g,(l_p)_{p\in S}\) 上的依赖只能经过
\[
 g+\sum_{p\in S}\frac{l_p}{p-1}.
\]
这是作一次线性换元后的各偏导数同时为零。若要求无穷多个素数，任何只含有限个符号的共同表达式都与 \(g\) 无关。

## 取实值的限制

以上只给出形式不变量。若只保留到二阶，出现的 \(\zeta(2)=\pi^2/6\) 可以用 \(i\pi\) 代替。假设 \(\gamma\) 代数，再采用 [OpenAI 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex)所述 Schanuel 结论，\(i\pi\) 和有限多个不同素数的实对数代数独立。故单个素数的形式核中，仅用这些对数、\(i\pi\) 和代数数作系数时，代入实际值是单射。因为其中唯一含 \(l_p\) 的生成元可取 \((p-1)g+l_p\)，给它加一个代数常数不影响代数独立性。在这种单素数的核内，不会从 \(\gamma\) 为代数数自动得到新的多项式关系。

