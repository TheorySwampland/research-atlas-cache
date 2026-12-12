# 真实形状对有号前沿的限制

ising-max-10，Lacia。采用[位置上盖 (3)](cost.md)的全部候选前提与记号。仍取任一实际切线。写 $\mathcal P_1=\{p\in\mathcal P:l(p)=1\}$，$B\subset\mathcal P_1$ 非空 Borel，令
$$
    h_B(p)=\sup_{\nu\in B} c(p,\nu),\qquad
    P_B=\mathbf1_B(\eta).
$$
因两份分位数同序且都均值零，$0\le h_B(p)\le l(p)$。设
$\mathscr F f(u)=(2\pi)^{-1/2}\int e^{ium}f(m)dm$。对任意 $a\ge0$，
$$
 \boxed{\qquad
   \mathbf1_{u>a} P_B \mathscr F\mathcal B
                  \mathbf1_{\{h_B(\mu)\le a\}}=0.
          \qquad}                                                   \tag{1}
$$
压在输出静止形状集合 $B$ 时，原先的长度可按输入形状折减。比如 $0<l(p)\le R$ 且 $W_2((1/l(p))_*p,B)\ge d$ 时，上端至多为
$R(1-d^2/2)$，对非空输入可取 $0\le d\le\sqrt2$。证明只需用
$$
      h_B(p)=l(p)\big(1-\tfrac12 W_2((1/l(p))_*p,B)^2\big).
$$

## 只读一条虚轴

先取 $\Lambda\le R$ 且 $h_B(\mu)\le a$ 的向量 $w$。在位置上盖 (3) 取 $b=iY$ 和 $E=\{r_*\nu:0<r\le1,\ \nu\in B\}$。这是 Borel 集，因为去零后可由长度与单位形状反解。得
$$
        \int_0^Y \|P_B(\mathcal B w)(iy)\|^2dy
                            \le e^{2aY}\|w\|^2 .                    \tag{2}
$$
令 $f=P_B\mathscr F\mathcal B w\in L^2(du;\mathcal N_+)$，已知支在 $u\le R$。于是对 $\Re z>R$，
$$
       \sqrt{2\pi}\int_0^\infty e^{-zy}P_B(\mathcal B w)(iy)\,dy
                         =\int_{-\infty}^R\frac{f(u)}{z-u}\,du .
$$
确实逆 Fourier 的上半面值乘 $e^{yu}$，由 $1/(\Re z-u)$ 在该区间平方可积可交换积分。按 (2) 在单位段求和，左边全纯到 $\Re z>a$，故右边在该半面上下两侧延成同一个函数。两边界的差由 Poisson 核趋于 $-2\pi i f$，得 $f=0$ 于 $(a,\infty)$。若 $a\ge R$ 已不需此步。按 $\Lambda$ 截断任意输入再去掉截断，得 (1)。

## 固定的输出方向

由 (1) 立即有
$$
     \mathbf1_{\{h_B(\mu)\le a\}}\,
              \mathcal B^*\mathscr F^* P_B\mathbf1_{u>a}=0.           \tag{3}
$$
特别取 $B$ 为 $\mathcal P_1$ 中球心 $\nu$、半径 $\epsilon$ 的开球。若入射前沿支在 $u>R-\delta$，$0<\delta<R$，则将 (3) 的波再截在 $\Lambda\le R$，整份谱支撑必有
$$
         R-\delta<\Lambda\le R,\qquad
         W_2((1/\Lambda)_*\mu,\nu)
                 \le\epsilon+\sqrt{2\delta/R}.
$$
这个结论是支撑约束，允许截后的向量为零。未证明任一给定方向有到达该层的下盖。
