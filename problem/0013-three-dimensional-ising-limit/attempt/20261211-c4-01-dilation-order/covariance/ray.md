# 同向复剂量下的精确上盖

Lacia，`ising-c4-01`。这页只把 [t13t 删图及完全单调性](../../20261211-conformal-locality/choice/magnetic/delete.md) 的实变量结论作解析延拓。与[鬼点稿](ghost.md)相比，实部虚部须沿同一个非负窗，但不要求加鬼后仍在首根前。

## 结论

有限铁磁图 $G$，非负方向 $f$，$r$ 为 $M(i t f)$ 的首个正根，$f=0$ 时取 $r=\infty$。令
$$
    B_{ij}(s)=\Gamma^G_{ij}(\sqrt s f) .
$$
平方根选哪一支都可以。对 $s$ 满足 $\Re s>-r^2$ 有
$$
        B_{ij}(s)=\int_{[0,\infty)}e^{-s u}\,\rho_{ij}(du),
                   \qquad \rho_{ij}\ge0,\quad \rho_{ij}([0,\infty))=G_{ij}. \tag{1}
$$
因此对任意 $a,b\in\mathbb R$，只要 $b^2-a^2<r^2$，
$$
 \boxed{\quad
  |\Gamma^G_{ij}((a+i b)f)|\le
    \begin{cases}
       \Gamma^G_{ij}(\sqrt{a^2-b^2}\,f),& |a|\ge |b|,\\
       \Gamma^G_{ij}(i\sqrt{b^2-a^2}\,f),& |a|< |b| .
    \end{cases}\quad}                                              \tag{2}
$$
$|b|<r$ 时右侧都至多 $C_{ij}(|b|f)$。即使 $|b|\ge r$，只要 $|a|\ge|b|$，仍由真实零场 $G_{ij}$ 上盖。

## 证明

[t13t 删图 (2) 和末节](../../20261211-conformal-locality/choice/magnetic/delete.md) 给 $B$ 在实正半轴完全单调。Bernstein 定理给 (1) 在实正半轴成立，送 $s$ 到零给总质量。Lee–Yang 及自旋整体翻号说明 $B$ 在 $|s|<r^2$ 解析，且在半平面 $\Re s>-r^2$ 解析。沿 $s\downarrow0$ 对每一阶导数取极限，得到 $(-1)^n B^{(n)}(0)=\int u^n\rho(du)$。故对 $0\le x<r^2$，由 Taylor 展开及单调收敛，$\int e^{xu}\rho(du)=B(-x)<\infty$。这给 (1) 在所需半平面的解析延拓。取 $s=(a+i b)^2$，三角不等式得 (2)。

## 任意两枚探测窗与实场损失

令 $g,k\ge0$，$G(g,k)>0$。对 (1) 作非负组合，归一化 $\rho$ 为概率，$U$ 为对应非负随机变量。写
$$
           A=E U=\frac{-\kappa_4(g,k,f,f)}{2G(g,k)} .
$$
若 $u=a^2-b^2\ge0$，则
$$
       G(g,k)-|\Gamma_{g,k}((a+i b)f)|
         \ge G(g,k)\,\frac{u A^2}{A+u E U^2}.                       \tag{3}
$$
$A=0$ 时右边取零。因为 $1-e^{-y}\ge y/(1+y)$，再对 $U$ 用 Cauchy–Schwarz 即得。这里 $E U^2=\kappa_6(g,k,f,f,f,f)/(12G(g,k))$。当 $A>0$ 而 $a^2>b^2$ 时，(2) 比零场上盖严格。若 $|a|=|b|\ne0$，(3) 不给损失。

沿实际磁切线 $X$ 取非负紧支实光滑窗 $f,g,k$，以上各式仍成立。由格胞取值、自由耗尽及[矩与 Wick 估计](../../20261211-critical-magnetic-path/paper/field.tex)，固定场的整函数及指定有限阶导数局部一致收敛。Lee–Yang 性质传递，各正实 $s$ 处 $B$ 的所有固定阶导数收敛，故仍完全单调，再用同一论证。此为同一切线内的任意强度复剂量比较，未比较两条切线。
