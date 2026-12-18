# 任意重数下慢轨道的方向与速度下界

沿用[有限阶归约](jet.md)的纸面候选前件。令
$$
   U=-H,\qquad \nabla U(x)=-f(x)+O(|x||f(x)|).
$$
$H$ 取自[解析势 (2)–(3)][H]，故 $U(0)=0$，零点的一、二阶导数均为零。本页用 [Choi 和 Hung 定理 7.1][CH]，及同文[引理 7.3 中的不等式 (7.6)][BL]。这里需要的是任意有限阶余项加相对扰动的版本，单有精确解析梯度轨道的割线定理还不够。

**二择。** 或者 $q_j$ 指数趋零，因而纯幂成立，或者存在单位向量 $u\in E$ 与一对 $(\ell,a)$，使
$$
 \begin{gathered}
   \ell\in\mathbb Q,\quad \ell\ge3,\quad a>0,\qquad
      \kappa=\frac1{\ell-2},\qquad b=(a\ell(\ell-2))^{-\kappa},\\
           x_j=bj^{-\kappa}(u+o(1)),\qquad
       w_j:=|f(x_j)|\ \ge\ c j^{-1-\kappa}\ \ge\ c j^{-2},\\
       \frac{w_{j+1}}{w_j}\to1,\qquad
       q_{j+1}-q_j=f(x_j)+o(w_j) .
 \end{gathered}                                                       \tag{1}
$$
$(\ell,a)$ 取值于由 $U$ 决定的一份有限集合。设 $U$ 的首个非零齐次项为 $U_p$。$u$ 是 $U_p$ 限制在单位球上的临界点，$U_p(u)\ge0$，$\ell\ge p$。$\ell=p$ 当且仅当 $U_p(u)>0$，此时 $a=U_p(u)$，且
$$
       f(x_j)=-\kappa b\,j^{-1-\kappa}(u+o(1)).                    \tag{2}
$$
即使 $\ell>p$，若 $|f(x_j)|$ 随方向剧烈改变，(1) 仍给**每一步**的下界。没有把 $x_j$ 的渐近式形式求差。

## 从离散步到连续曲线

若 $f$ 恒零，已由[有限阶归约 (10)](jet.md)得到指数分支。以下假设非指数。记 $r_j=|x_j|$。该式末段给出 $r_j>0$ 且任意固定 $N$ 有 $\lambda^j=o(r_j^N)$。于是
$$
  x_{j+1}-x_j=f(x_j)+O(r_j^2|f(x_j)|+\lambda^j),\qquad
    r_{j+1}\ge r_j-Cr_j^2 .
$$
取倒数求和得 $r_j\ge c/j$。由有限阶归约 (7)，$r_j\le C j^{-\delta}$，$\delta>0$。

在 $[j,j+1]$ 以三次 Hermite 多项式插值两端位置，端点导数各取 $f(x_j)$ 与 $f(x_{j+1})$，得到 $C^1$ 曲线 $y(t)$。因 $Df(x)=O(|x|)$，两端斜率与弦斜率之差均为 $O(r_j|f(x_j)|+\lambda^j)$。从线性插值扣去两端斜率修正，得到
$$
 |y(t)-x_j|\le C(|f(x_j)|+\lambda^j),\quad
 |y'(t)-f(x_j)|\le C(r_j|f(x_j)|+\lambda^j).
$$
再一次用 $Df(x)=O(|x|)$，有 $|y(t)|\sim r_j$，$|f(x_j)|\le C(|\nabla U(y(t))|+\lambda^j)$。故
$$
 \frac c t\le |y(t)|\le C t^{-\delta},\qquad
 |y'(t)+\nabla U(y(t))|
       \le C |y(t)|\,|\nabla U(y(t))|+C_N|y(t)|^N
$$
对每个 $N$ 成立。起点可平移回一。相对项符合所引定理的 A2，因为 $|y|\le |y|^\rho$ 对 $0<|y|\le1$ 和 $0<\rho<1$ 成立。由该定理给出 $x_j$ 的渐近、割线极限、$U_p(u)$ 的临界性及 $\ell=p$ 的取等规则。

因 $f(x)=O(|x|^{p-1})$，若 $\ell<p$，则 $\kappa(p-2)>1$。从 $j$ 到 $2j$ 的步长和将为 $O(j^{1-\kappa(p-1)})=o(r_j)$，而两端模之差为 $(1-2^{-\kappa}+o(1))r_j$。故 $\ell\ge p$。当 $\ell=p$，有 $\nabla U_p(u)=p a u$，代入 $f=-\nabla U+O(r|f|)$ 并用 $pa b^{p-2}=\kappa$，得到 (2)。

## 不对渐近等式求导

由 Taylor 公式及 $D^2U(x)=O(|x|)$，在充分晚时
$$
     U(x_j)-U(x_{j+1})\ge c w_j^2-C\lambda^{2j}
               \ge c'|x_{j+1}-x_j|^2-C'\lambda^{2j}.
$$
先求和到无穷，右侧平方只保留从 $j$ 到 $2j$ 的段。Cauchy 不等式给
$$
       U(x_j)\ge c j^{-1}|x_j-x_{2j}|^2-C\lambda^{2j}
                              \ge c_1 j^{-1-2\kappa}.
$$
由 Bochnak–Łojasiewicz 不等式 $r_j|\nabla U(x_j)|\ge c |U(x_j)|$，即得 (1) 的下界。又
$$
 \begin{aligned}
 |f(x_{j+1})-f(x_j)|&\le C r_j w_j,\\
 \|y_j^{\rm hyp}\|+\|y_{j+1}^{\rm hyp}\|
                +\|\psi(x_{j+1})-\psi(x_j)\|&\le C r_j w_j .
 \end{aligned}
$$
此处 $y_j^{\rm hyp}$ 是[有限阶归约 (8)](jet.md)的双曲残差，与插值曲线不同。得 (1) 余式。对每个 $\epsilon>0$ 亦得
$$
            w_i/w_j\le C_\epsilon e^{\epsilon |i-j|}               \tag{3}
$$
在一份充分晚的尾部成立。沿 $f(x_j)/w_j\to v$ 的任一列，对任意固定整数 $h$，$(q_{j+h+1}-q_{j+h})/w_j\to v$。

## 纯幂问题上的直接后果

慢支上只需将[有限阶归约 (2)](jet.md)中次数 $>\ell-2$ 的项删掉。若 $g$ 的首个非零齐次项为 $g_l$，且 $g_l(u)\ne0$，则对 $n\to\infty$，
$$
 \log A_{R_n}=
 \begin{cases}
   \displaystyle\frac{b^l g_l(u)}{1-l\kappa} n^{1-l\kappa}
                              +o(n^{1-l\kappa}),&l<\ell-2,\\
   b^l g_l(u)\log n+o(\log n),&l=\ell-2.
 \end{cases}                                                        \tag{4}
$$
若 $l>\ell-2$，则纯幂成立，亦包括所有这些低阶系数均为零的情形。$g_l(u)=0$ 时一般不能只用极限方向代替轨道。

特别是，若 $U_3$ 非零且球面上没有零值临界点，只有两种速度，指数或 $\kappa=1$。后者至多产生对数的幂级别的磁修正。对退化的 $U_3$，仍然只有有限个可能的首阶半径指数。这个指数是中心坐标的，不能直接当作磁振幅修正的完整指数表。

[H]: ../../20261211-ising-c4-07-radial-comparison/drift/potential.md
[CH]: https://arxiv.org/pdf/2405.17510#page=35
[BL]: https://arxiv.org/pdf/2405.17510#page=36
