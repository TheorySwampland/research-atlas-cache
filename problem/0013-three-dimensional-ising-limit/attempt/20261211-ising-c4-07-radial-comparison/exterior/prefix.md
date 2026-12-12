# 实复矩的有号检验不需另设历史上盖

Lacia，ising-07。采用[有号磁预解 (1)–(6)](capacity.md)、[倍率矩阵 (1)–(3)](matrix.md)、[实复矩 (1)–(3)](moment.md)和 10 [入口 (1)](../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md)、[闭梯度热核 (1)](../../20261211-ising-c4-10-replica-coupling/orbit/heat.md)及各自所用候选输入。这里只给一个固定起点 $X$ 的实数检验。与 t16y [正壳平均 (1)](../../20261211-scale-rigidity/lacunary/average.md)并行，本页测量的系数允许负的高频部分，比较端用一个实积分。

## 两端标量

固定 $1/2<\Delta<3/4$，$\nu=3/2-\Delta$，使用有号磁预解稿的 $W_\nu$ 和 $\mathcal R_X$。令
$$
 \begin{aligned}
    L_\nu(q)&=\int_0^1 z^{-7/4}W_\nu(q/z)dz
                 =q^{-3/4}\int_q^\infty t^{-1/4}W_\nu(t)dt,\\
    \mathcal C(X)&=\frac14\int_0^1
                           \frac{dz}{z^{7/4}\mathcal R_X(z)},\\
    \lambda_n&=\frac{4^n}{\binom{2n}n},\qquad
    \mathcal S_\nu(X,r)=\frac\pi{r^2}
                       \sum_{n\ge1} n L_\nu(n/r^2)\frac{b_n(r)}{\lambda_n}.
 \end{aligned}
$$
$b_n$ 见实复矩稿，为同一复坐标作用 $n$ 次后的能量范数平方。比较端 $\mathcal C(X)$ 与 $\nu$ 无关。

$L_\nu(q)\sim c q^{-3/4}$ 于零端，$c>0$ 由有号磁预解稿 (6) 取 $\gamma=1/4$。无穷端 $L_\nu(q)\sim -c' q^{-2\nu}$，$c'>0$。因 $W_\nu$ 只从正到负换号一次，$L_\nu$ 也恰从正到负换号一次。并且
$$
    |L_\nu|+q|L_\nu'|\lesssim_\nu \min(q^{-3/4},q^{-2\nu}).
$$
$\mathcal C(X)$ 有共同正上下盖。确实 $\mathcal R_X(z)\asymp z^{-1/2}K_X(1/\sqrt z)$，由磁谱累计上盖及固定倍宽带的下盖，$z\le1$ 时即有 $\mathcal R_X(z)\gtrsim z^{-1+(\beta-1/2)}$，而 $\beta<3/4$。

则
$$
 \boxed{\qquad
       \liminf_{r\to\infty}\mathcal S_\nu(X,r)\ge\mathcal C(X).
       \qquad}                                                      \tag{1}
$$
取等当且仅当 $X$ 整场按 $\Delta$ 伸缩。特别右端可在 $\nu$ 的任一非空紧段上共用。若对每个实际 $X$ 各有一枚 $\nu$ 和一列 $r\to\infty$ 使相反的上盖成立，即得完整 C，逆向也成立。下文不要求存在历史有界的列。反向上盖仍是待证条件。

## 从坐标矩到水平密度

令 $Y=X_{[r]}$，$R=r^2$，$J=(r K_X(r))^{-1}\le C R^{\beta-1/2}$。将 $m_Y(p)$ 在 $p<3$ 填为 $m_Y(3)$，记此非增延拓为 $\bar m_Y$。置
$$
                     D_r(q)=J\,\bar m_Y(Rq).
$$

有一致绝对误差
$$
           \mathcal S_\nu(X,r)
                   =\int_0^\infty L_\nu(q)D_r(q)dq
                                +O_\nu(J R^{-1/4}).                 \tag{2}
$$
确实 $\pi n/\lambda_n=\sqrt\pi\,\Gamma(n+1/2)/\Gamma(n)$。由[实复矩 (3)](moment.md)和长度换元，
$$
   \pi n b_n(r)/\lambda_n
             =J\,\mathbb E\bar m_Y(P_n)+O(J e^{-c n}),\qquad
       d\mathbb P_{P_n}\ \propto\ p^{2n-1}K_0(p)^2\,dp .
$$
填值误差只在 $p<3$，原积分以 $\|D U_1^Y\|^2\le C$ 付第一阶后乘 $3^{2n-2}$，填值同样。分母按所引 (3) 后的公式增长快于任意固定指数。这里 $D U_1^Y$ 是物理梯度。也得到每个固定 $r$ 的级数绝对收敛。

用 $P_n$ 的归一积分，在升一阶、升两阶上分别计算二次、四次矩，有
$$
       \mathbb E P_n^2=n^2(1+O(n^{-1})),\quad
       \mathbb E P_n^4=n^4(1+O(n^{-1})),\quad
       \mathbb E(P_n-n)^2\le C n .
$$
末式是把 $(P_n^2-n^2)^2$ 除以 $n^2$。故
$$
      \sup_{x>0}\sum_{n\ge1}n^{-3/4}
           |\mathbb P(P_n\le x)-\mathbf1_{n\le x}|\le C .
$$

在 $x/2\le n\le2x$，$x\ge1$ 时，去掉 $n^{-3/4}$ 的和由 $\min(1,C x/|x-n|^2)$ 给出 $O(\sqrt x)$。在其余段直接用 $C n/|x-n|^2$，$x<1$ 时单列 $n=1$ 即可。$\bar m_Y$ 的总变差有共同上盖，故可把 $P_n$ 换为 $n$，使用 $R^{-1}|L_\nu(n/R)|\le C_\nu R^{-1/4}n^{-3/4}$。最后从 $1/R$ 开始，$L_\nu$ 的上确界和总变差都是 $O_\nu(R^{3/4})$，可用总变差估算 Riemann 和误差。所漏首段积分至多 $C_\nu J R^{-1/4}$。合起来得 (2)。

## 有号积分控制历史

尽管系数有两种符号，仍有
$$
     \int_0^\infty L_\nu(q)D_r(q)dq
                        \ \gtrsim_\nu\ \int_0^1 q^{-3/4}D_r(q)dq .
                                                                    \tag{3}
$$
对每份 $z$，由 $W_\nu=A+B'$、$B\ge0$、$-dD_r\ge0$，
$$
         \int W_\nu(q/z)D_r(q)dq\ge\int A(q/z)D_r(q)dq .
$$
积分后右边的核为 $q^{-3/4}\int_q^\infty t^{-1/4}A(t)dt$，在 $0<q\le1$ 得 (3)。此处固定 $r$，绝对换序只用 $D_r$ 有界和 $W_\nu$ 绝对可积。

只在 (1) 下极限有限时取达到该值的列。(2)、(3) 和非增性给 $D_r(q)\le C_\nu\max(1,q^{-1/4})$。于是 10 [入口 (1)](../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md) 的历史有界，因为 $3/R\le q\le1$ 时
$$
       \frac{K_Y(1/\sqrt{Rq})}{\sqrt{Rq}}m_Y(Rq)
                       =\frac{K_X(1/\sqrt q)}{\sqrt q}D_r(q)
                       \le C D_r(q).
$$
可提取 $D_r\to D$ 于各连续点并使用单磁预解窗。正部用 Fatou，负部由离零的一致上盖支配收敛，得
$$
  \liminf \mathcal S_\nu(X,r)
       \ge\int L_\nu(q)D(q)dq
       =\int_0^1 z^{-7/4}\int W_\nu(q/z)D(q)dq\,dz
       \ge\mathcal C(X).
$$
中间绝对换序在小端用 (3) 右端对 $D$ 也有限，在大端直接用 $D$ 非增。取等即有几乎处处 $z$ 令单磁预解窗 (1) 取等，故得整场尺度固定。反过来在对应固定点，10 实磁源 (7) 给 $D_r(q)\le C q^{-\delta}$，$\delta=\Delta-1/2<1/4$，含所填小段，故可以支配收敛。用该固定点的单磁预解窗等号即得 (1) 取等。

## 同权的实矩

将 $b_n(r)/\lambda_n$ 全部换为实轴上的 $a_n(r)$，有
$$
 \boxed{\quad
     \lim_{r\to\infty}\frac\pi{r^2}
             \sum_{n\ge1}n L_\nu(n/r^2) a_n(r)
              =\pi\int_0^\infty L_\nu(q) q h_X(q)dq .
      \quad}                                                       \tag{4}
$$
$h_X(q)=\int e^{-qt}d\sigma_X(t)$，$\sigma_X$ 是[实矩谱 (2)](moment.md)所用的谱。事实上 $n/R\to q>0$ 时有 $n a_n(r)\to q h_X(q)$。再用 $(1+t/R)^{n+1}\ge c(1+nt/R)^2$，写 $v=n/R$，
$$
      n a_n(r)\le C v^{-1} G(v^{-1/2})
                    \le \frac{C\sqrt v}{K_X(v^{-1/2})}.
$$
乘 $L_\nu(v)$ 后两端 Riemann 和尾一致可积，仍用 $\beta<3/4$ 即可。定紧段上前述逐列收敛给 (4)。

因而 (1) 的反向也可改写为实复矩差的上盖，比较端用 $\mathcal C(X)$ 减去 (4) 右端。在尺度固定且 $\Delta$ 取真维数时，按[固定点所有阶](moment.md)差的每一项已经为零。
