# 两侧的限制迫使极限源达到临界局部密度

Lacia，ising-09。接[联合紧化 (6)–(7)](../polar/tail.md)、[分盒上盖 (4)](../exchange/cut.md)和[三次容量 (1)](../../20261211-scale-rigidity/capacity/continuum.md)。本页假定这些输入已经同时取得。结论限于源测度，不依赖探针导数，因而也不能单独排除[同一模型的替代目标](../../20261211-ising-kac-fold/charge/escape.md)。

## 条件

令 $X$ 为一条实际磁切线的固定正常数倍，$K=K_X$，$k_j=\sqrt{K(2^{-j})}$，半径 $r_j=2^{-j}$。对固定有界域内的非负有界体密度 $g_n$，取 $t_n\downarrow0$，$h_n=g_n/t_n$，$\mu_n=g_n\,dx$ 弱收敛到有限正测度 $\mu\ne0$。假设
$$
 \begin{split}
  &\lim_{l\to\infty}\limsup_n\sum_{j\ge l}
                      k_j^2\int\mu_n(B_{r_j}(x))^2\,d\mu_n(x)=0,\\
  &\sum_{j\ge0}a_j E_j(h_n)\le C,\qquad
    E_j(h)=k_j^2\sum_{P\in\mathcal D_j}Q_X(h\mathbf1_P)^3 .
 \end{split}                                                        \tag{1}
$$
$\mathcal D_j$ 为边长 $r_j$ 的二进网格，$a_j$ 为非增正权，$a_j\to0$，并有 $a_j\ge c(1+j)^{-p}$，$p>0$ 任意固定。为简洁假定权按相邻层缓变，即对[分盒上盖 (4)](../exchange/cut.md)中的 $\gamma>0$ 有 $a_l/a_j\le C 2^{\gamma(j-l)/2}$，$l\le j$。若只需要下面的多项式推论，可直接把权换成 $c(1+j)^{-p}$。取任意共同平移使 $\mu$ 不给每张网格壁质量，(1) 第二行的常数只改固定倍。

## 结论

对任一 $0<\nu\le\mu$，
$$
 \begin{split}
       &\frac1{a_j^2}\sum_{P\in\mathcal D_j}
                      \mathcal E_X(\nu|_P)\ \longrightarrow\ \infty,  \tag{2}\\
       &\mathcal E_X(\nu)=\iiint K(\operatorname{diam}_\infty(x,y,z))
                                   \,d\nu(x)d\nu(y)d\nu(z)<\infty .
 \end{split}
$$
从而在 $\mu$ 几乎处处，
$$
 \boxed{\quad
      \sum_j (k_j\mu(B_{r_j}(x)))^2<\infty,\qquad
      \limsup_j (1+j)^{p+1/2} k_j\mu(B_{r_j}(x))=\infty .
 \quad}                                                             \tag{3}
$$
特别 $\liminf_j \log(1/\mu(B_{r_j}(x)))/\log k_j=1$。由滑动幂，$\mu$ 无原子且与体积奇异，几乎处处的下局部维数在 $[\alpha,\beta]$ 内。此处没有假定 $\log k_j/(j\log 2)$ 本身收敛。两式对一般 $a_j$ 还有一项直接排除，即若正数列 $u_j$ 的平方尾 $\sum_{l\ge j}u_l^2=O(a_j^2)$，就不能在正 $\mu$ 质量集合上有 $k_j\mu(B_{r_j}(x))\le u_j$ 最终成立。

## 逐胞容量

任一 $0<\nu\le\mu$ 可选 $\nu_n\le\mu_n$ 弱收敛到 $\nu$，先把 $d\nu/d\mu$ 在 $L^1(\mu)$ 中逼近为 $[0,1]$ 内的连续函数，再选对角即可。由 (1) 的首行，对所有这些子源三次直径能量在近对角统一可去。确实按直径所在层分组后，每层以其中一个点为心取球即得上盖。用连续截断及弱收敛，得 $\mathcal E_X(\nu)<\infty$ 且 $\mathcal E_X(\nu_n|_P)\to\mathcal E_X(\nu|_P)$ 对每个固定胞成立，边界由网格的选取处理。对 $\mu$ 本身也有此结论，故无原子。反向把球势平方和按直径作几何级数求和，得到 (3) 首句。

在每个固定正质量胞内，$\nu_n|_P$ 的
$$
            \lambda_n=\sqrt{\nu_n(P)/\mathcal E_X(\nu_n|_P)}
$$
最终有限，且趋于正常数。实际切线的三次容量允许在 $h_n\mathbf1_P$ 中试用 $\lambda_n\nu_n|_P$，因为 $\lambda_n\le 1/t_n$ 最终成立，能量恰与质量相等。对最大范数和欧氏直径的转换只改常数，必要时再将 $\lambda_n$ 乘固定小常数。因此
$$
    Z_j(\nu):=\sum_{P\in\mathcal D_j}
                    \frac{\nu(P)^{3/2}}{\mathcal E_X(\nu|_P)^{1/2}}
          \le C\liminf_n T_j(h_n),\qquad
        T_j(h)=\sum_{P\in\mathcal D_j}Q_X(h\mathbf1_P).              \tag{4}
$$
空胞记零。每次只先固定 $j$，无需在移动胞上同时选取 $\lambda_n$。

## 权与尾部

抽公共子列使每个 $j$ 上 $E_j(h_n), T_j(h_n)$ 都收敛，记作 $E_j,T_j$。固定层有固定容量上盖，由 Fatou 有 $\sum_j a_j E_j<\infty$。按[分盒上盖 (4)](../exchange/cut.md)，
$$
               T_j\le C\left(1+\sum_{l\le j}E_l
                        +\sum_{l>j}2^{-\gamma(l-j)}E_l\right).
$$
在固定 $j$ 取极限时，(1) 第二行及 $a_l$ 的多项式下盖使几何尾统一可去。将此式乘 $a_j$，前段按可和列 $a_l E_l$ 控制，任一固定 $l$ 上的比值 $a_j/a_l$ 趋零，后段用缓变条件与同一可和列的尾。故 $a_j T_j\to0$。另一方面 Hölder 给
$$
     |\nu|\le Z_j(\nu)^{2/3}
                      \left(\sum_{P\in\mathcal D_j}\mathcal E_X(\nu|_P)
                       \right)^{1/3}.
$$
由 (4) 即得 (2)。

若 $k_l\mu(B_{r_l}(x))\le u_l$ 在正质量集合上的全部充分大层成立，先取一个共同起始层的正测子集 $S$，令 $\nu=\mu|_S$。按直径分组，胞内任一三标的直径至多 $r_j$，从而
$$
        \sum_{P\in\mathcal D_j}\mathcal E_X(\nu|_P)
                \le C |\nu|\sum_{l\ge j}u_l^2 .
$$
当右边为 $O(a_j^2)$ 时与 (2) 矛盾。特别取 $u_l=N(1+l)^{-p-1/2}$ 对各正整数 $N$，可得 (3)。第一句给 $k_j\mu(B_{r_j}(x))\to0$，第二句给沿某子列 $\mu(B_{r_j}(x))\ge k_j^{-1}(1+j)^{-p-1/2}$，故相对 $\log k_j$ 的下极限为一。

将 $k_j^{-1}\ge c 2^{-\beta j}$ 代入第二句，还可用覆盖直接见到奇异性。取无限多次满足 $\mu(B_{r_j}(x))\ge c2^{-\beta j}(1+j)^{-p-1/2}$ 的点。第 $j$ 层这类点可由至多 $C 2^{\beta j}(1+j)^{p+1/2}$ 个半径 $3r_j$ 的球覆盖，取极大不交子族即可。故该上极限集有 Hausdorff 维数至多 $\beta<3$，并有全 $\mu$ 质量。
