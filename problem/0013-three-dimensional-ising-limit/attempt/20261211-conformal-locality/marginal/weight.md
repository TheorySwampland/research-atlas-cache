# 无穷轨道上的负质量权

接[低质量端点](endpoint.md)。取 [07 轨道测度 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/average.md) 给的 $m$，记 $0<r<1$ 满足
$$
      \int b\,dm=1,\qquad\int b^{r/2}\,dm<\infty .
$$
这比[全轨道接触谱](../light/tail.md)需要的条件强，仍允许 $m$ 的总质量无穷。另用[单纤维全纯性](../light/ratio.md#带内估计)、[02 混合积分 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/mixed.md)与 [06 指数上盖 (1)](../../20261211-c4-06-exterior-response/light/exponential.md)。均按候选前提采用。

## 结论

沿用 $D=(1+M^2)^{1/2},\ A=2SM/(1+M^2)$。对任意 $0<s<1-r/2$，
$$
  \boxed{\quad
    \lim_{\delta\downarrow0}\sup_{R\ge1}
       R\left\|\mathbf1_{|A|>R,\ M\le\delta}
                                 M^{-s/2}DN_1\right\|^2=0 .\quad}    \tag{1}
$$
所以 $R\|\mathbf1_{|A|>R,\ M\le\delta}DN_1\|^2=o(\delta^s)$ 一致于 $R\ge1$，可以取 $s>1/2$。对[全轨道接触谱 (2)](../light/tail.md)中所列的每枚函数 $F$，在同一段 $s$ 上有
$$
   \lim_{R\to\infty}
       R\langle DN_1,M^{-s}F(M,A/R)DN_1\rangle
        =\frac B\pi\int_{[0,\infty]}u^{-s}H(du)
                        \int_{\mathbb R}F(u,x)\frac{dx}{x^2} .       \tag{2}
$$
右侧作迭代积分，左侧为谱测度积分。先截离 $M=0$，再用 (1) 及[负矩 (1)](endpoint.md)去截即得。相同结论用于 $Y_1^\natural=\mathscr R(1)N_1$ 时仅须将 $A$ 换号，极限不变。以下证明 (1)。

## 两个可积的上盖

写 $d=2^k$，定义
$$
       K(X)=\sum_{k\in\mathbb Z}
              \min(1,d)\|\mathbf1_{\Lambda>d} Z_X\| .
$$
有 $K\in L^r(m)\cap L^\infty(m)$。事实上按[混合积分](../../20261211-ising-c4-02-entropy/balance/mixed.md)，在 $M\in[a,2a]$，迹质量满足
$$
       \rho_{\ell,X}([a,2a])
              \le C a\, b(\sigma_{-\log a}X).
$$
将真空波 $J_\ell[\sin(d M)/(d M)]$ 按 $a\in2^\mathbb Z$ 分段，用 $r$ 次幂的次可加性和伸缩不变性，得到
$$
      \int\|\mathbf1_{\Lambda>d}Z_X\|^r dm
         \le C\sum_{a\in 2^\mathbb Z}a^{r/2}
                      \min(1,(d a)^{-r})\le C'd^{-r/2}.
$$
这里用[正长度上迹标签表示 (1)](../../20261211-ising-c4-02-entropy/balance/zero.md)。再取一次次可加性即得 $L^r$ 上盖，$L^\infty$ 上盖已在混合积分稿得到。

令 $I=[1/2,3]$。由 [02 角尾 (3)](../../20261211-ising-c4-02-entropy/balance/spin.md)，
$$
      \sup_{p\in I}\big(\|Y_{p,X}^\natural\|+\|N_{p,X}\|\big)
                           \le C K(X).
$$
取 $r<q<1$。存在 $J\in L^q(m)\cap L^\infty(m)$ 使
$$
        \sup_{1\le p\le2}
              \left\|\frac{d}{dp}Y_{p,X}^\natural\right\|\le J(X).
                                                                    \tag{3}
$$
仅在普通 Hilbert 范数下求导。在 $I$ 上由单纤维全纯性得任意给定整数 $n\ge2$ 的 $n$ 阶导数有与切线无关的上盖。在 $p,p+h,\ldots,p+(n-1)h$ 上用复现次数 $n-1$ 的一阶差分，误差 $O_n(h^{n-1})$，差分本身的范数由 $C_n K(X)/h$ 控制。取 $h=(2n)^{-1}\min(1,K(X)^{1/n})$，$K(X)=0$ 的情形直接取导数为零。故可取 $J=C_n K^{1-1/n}$，只需 $q(1-1/n)\ge r$。

## 角尾的逐纤维控制

对 $0\le h\le1/R$，由交换测度二阶矩 $\Lambda^2$ 有
$$
      \|N_{1+h,X}-N_{1,X}\|
        \le C\sum_{k\in\mathbb Z}\min(1,2^k)
                     \|\mathbf1_{\Lambda>R2^k}Z_X\|
        = C R^{-1/2} K(\sigma_{\log R}X)
                                                                    \tag{4}
$$
这里和式按长度 $[R2^k,R2^{k+1}]$ 分段，端点可取左开右闭。事实上 $|G(e^{ix}(1-e^{ihx}))|\le\min(2,h\Lambda)$。换元使用 [02 角尾 (4)](../../20261211-ising-c4-02-entropy/tail.md) 的 $\Lambda'=\Lambda/R$ 及正长度上的 $Z'=\sqrt R\,Z$。

由 $N_p=\mathscr R(p)Y_p^\natural$，在 $p=1+h$ 时可用 (3) 将输入换成 $Y_1^\natural$，费用至多 $J(X)/R$。作用在 $N_1$ 上的两次换轴之积为
$$
       \exp\left(i A\int_0^h
                 \frac{1+M^2}{(1+t)^2+M^2}\,dt\right).
$$
在 $|A|>R$，该乘子减一的模平方对 $0\le h\le1/R$ 的均值有绝对正下界。积分相位内的比值在 $[1/4,1]$，以该积分作变量后从下控制于 $R\int_0^{1/(4R)}|e^{iAu}-1|^2du$，而后者在 $|A|/R\ge1$ 的下确界为正。代回 (4)，得到
$$
     \sqrt R\,\|\mathbf1_{|A|>R}N_{1,X}\|
          \le C\big(K(\sigma_{\log R}X)+R^{-1/2} J(X)\big).
                                                                    \tag{5}
$$

## 在小质量截面相交

对 $0<u\le1/8$，$|A|>R,\ M\le u$ 蕴涵 $|S|>R(1+M^2)/(2u)$。06 的指数上盖在参数 $L=R/(2u)$ 给
$$
       \sqrt R\,\|\mathbf1_{|A|>R,\ M\le u} N_{1,X}\|
                                 \le C\sqrt u .                       \tag{6}
$$
因 $D\le\sqrt2$ 于此段，(5)–(6) 的较小值也控制带 $D$ 的量，常数可变。用 $\min(a,c)^2\le a^{2-q} c^q$，将 (6) 作 $a$，(5) 作 $c$。由 $K,J\in L^q(m)$ 与不变性，
$$
    \sup_{R\ge1} R\,
       \|\mathbf1_{|A|>R,\ M\le u} DN_1\|^2
                       \le C_q u^{1-q/2}.                            \tag{7}
$$
对给定 $s<1-r/2$ 选 $q>r$ 充分小，使 $1-q/2>s$，再按 $u=\delta,\delta/2,\ldots$ 分段乘 $(2/u)^s$ 求和，得 (1)。

**核验边界**　同一证明若只知 $\int\sqrt b\,dm<\infty$，则放宽到 $1<q<2$，(1) 对 $s<1/2$ 成立。它未给出任意无穷轨道的 $s=1$ 上盖，也未排除极限在某个正质量段非零。
