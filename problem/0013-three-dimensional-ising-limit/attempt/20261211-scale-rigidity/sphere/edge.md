# 不预设同半径核的带边磁幅度

用 10 [带边系数 (3)–(7)][anchor]的求导办法，改用[水平指数矩 (1)–(3)](tube.md)、[角频率 (1)–(5)](radial.md)、t16w [磁质量 (1)][mass]和 t16x [单点通量][point]的候选输入。全部实际切线按 $K_X(1)=1$。记 $g=\sqrt K$，滑动上幂 $\beta<3/4$，$\delta=\beta-1/2\in(0,1/4)$。以下 $\delta$ 是共同上盖中的数，不要求二点是幂。

## 判据和误差

在一枚实际切线上，$\lambda=\lambda_{X,1}$，$v_1$ 是半径一的递增非真空单位首态，$\xi_X$ 是平面磁迹，$P_X$ 为沿一根水平轴的动量。令
$$
 \begin{gathered}
  \epsilon=e^{-\eta},\qquad r=\cosh\eta,\qquad l=\sinh\eta,\qquad
  \Phi_X(\eta)=r^{-\lambda}
                   \langle \xi_X(0), e^{(l/r) P_X}v_1\rangle .
 \end{gathered}
$$
$\eta$ 是推进参数。每次计算先求导，再把长度单位改为 $1/r$，在新切线 $Y(x)=X(x/r)/g_X(1/r)$ 上写 $P,k$ 为两个水平动量，$A$ 为物理时间生成元，$Q$ 为二次位置权，$J$ 为对应 $P$ 的推进。置
$$
   Z=r^{-\lambda}g_X(1/r)e^{lP}v_r^Y,\qquad
   \mathcal E(\eta)=\epsilon^{\delta-1/2}\|(A-P)^{1/2} Z\| .
$$
$Z$ 的范数一般不固定。对任意 $\kappa<1-2\delta$，有
$$
 \boxed{\qquad
      |\Phi_X'(\eta)|\le C_\kappa\epsilon^\kappa(1+\mathcal E(\eta))
                             \qquad(\eta\ge1).
       \qquad}                                                      \tag{1}
$$
若[角频率上盖 (3)](radial.md)在 $X$ 的半径一成立，则 $\mathcal E$ 一致有界。故 $\Phi_X(\eta)$ 有有限实极限，尾差为 $O_\kappa(e^{-\kappa\eta})$。还可只要求
$$
        \int_1^\infty e^{-\kappa\eta}\mathcal E(\eta)\,d\eta<\infty
                              \quad\text{对某个 }\kappa<1-2\delta .
                                                                    \tag{2}
$$
同半径条件未使用。对满足同一角频率常数的切线族，极限连续。尚未确定该极限的数值。即使它不为零，也不能在这里直接套用 t16v [幅度取等][full]，那里还需要与磁二点相配的实际定标及取等。

## 用两根水平动量支付高质量

沿用 10 [换元与求导 (3)–(4)][anchor]，以 $\xi=\xi_Y$，有
$$
 \begin{aligned}
     \Phi_X&=\langle\xi(0),Z\rangle,\qquad
     \Phi_X'=r^{-1}\langle\xi(0),PZ\rangle
                     -\lambda(l/r)\langle\xi(0),Z\rangle,\\
        (A+Q+2i l J-\lambda r)Z&=0
                                \qquad \text{在型对偶中}.
 \end{aligned}                                                       \tag{3}
$$
第一行只微分最初定义中的已固定向量和显式参数。第二行由水平平移的本征式及 $r^2-l^2=1$，无须对角假设。

记 $\omega=1+|k|+\epsilon|P|$。对每个整数 $N\ge0$，
$$
      \|\omega^N Z\|\le C_N\epsilon^{-\delta},\qquad
      \|\omega^N(A-P)^{1/2-\nu}Z\|
            \le C_{N,\nu}\epsilon^{1/2-\nu-\delta}
                            (1+\mathcal E) \quad(0<\nu<1/2).       \tag{4}
$$
首式在两轴同时再作固定小常数 $c$ 的位移，即把 $(l,0)$ 改成 $(l\pm c\epsilon,\pm c)$。这些位置到管边的相对距离可比于 $\epsilon^2$。故[水平指数矩 (3)](tube.md)给每个移后首态的范数上盖 $C r^{\lambda-1/2}$，再用 $g_X(1/r)\le C r^\beta$ 及四种符号。这里以半径一单位读指数矩，常数对 $\lambda$ 的实际紧段一致。次式由谱 Hölder，在 $\|(A-P)^{1/2}Z\|$ 与足够高的 $\|\omega^{N'}Z\|$ 之间插值。若有[角频率上盖](radial.md#上端只付一个常数的后果)，则按同稿 (5) 使用半径一单位，$A-P$ 在本页新单位中还乘 $1/r$，故 $\mathcal E\le C$。

点配对用磁单粒子的累积质量
$$
    \rho_Y([0,L])\le C L^{2\delta}\quad(L\ge1),\qquad
    d\mu=\frac{dP\,dk}{E}\,d\rho_Y(m),\quad E=\sqrt{P^2+k^2+m^2} .
$$
在此表示中 $\xi(0)$ 是常数波，$A$ 是 $E$。点波乘 $\omega^{-N}$ 后平方范数至多 $C\epsilon^{-2\delta}$（$N$ 充分大）。事实上对 $R\ge1$，
$$
          \int\frac{d\rho_Y(m)}{\sqrt{R^2+m^2}}\le C R^{2\delta-1};
$$
在 $P,k$ 都小于一时直接按二维可积的 $1/\sqrt{P^2+k^2}$ 支配低质量，余下先沿 $k$ 积分再用 $|P|^{2\delta-1}$。所以固定 $\eta$ 的 (3) 中点配对合法，且绝对值连同 $P$ 乘 $\epsilon$ 后的版本都至多 $C\epsilon^{-2\delta}$。

## 多高度消去

取任意固定大整数 $n$。选实常数 $a_j$，$1\le j\le n$，满足
$\sum a_j=1,\ \sum a_j j^l=0$ 对 $1\le l<n$（例如 $a_j=(-1)^{j-1}\binom nj$）。令
$$
        u_t=e^{-tA}\xi(0),\qquad U_t=\sum_j a_j u_{jt},\qquad
        V_t=\sum_j j a_j u_{jt}.
$$
$U_t-\xi(0)$ 和 $V_t$ 的磁谱系数分别由 $C_n\min((tE)^n,1)$、$C_n\min((tE)^{n-1},1)$ 控制。后者在 $n=1$ 时读为常数。对任意固定 $\sigma>0$ 取 $t=\epsilon^{1+\sigma}$。对 $W_t=\xi(0)-U_t$ 或 $V_t$，相应阶数记作 $h=n$ 或 $n-1$。则对 $j=0,1$ 和 $n\ge2$ 有
$$
 \boxed{\quad
   |\langle W_t,(\epsilon P)^j Z\rangle|
      \le C_{n,\nu}\big[
              \epsilon^{-2\delta}(t/\epsilon)^h+
              \epsilon^{-\delta-\nu}t^{1-\nu-\delta}
                    (1+\mathcal E)\big] .
       \quad}                                                       \tag{5}
$$
为证，把磁谱分成 $E\le 4(1+|P|+|k|)$ 和其余部分。在前者 $tE\le C(t/\epsilon)\omega$，用 (4) 首行和点波的加权范数。后者 $E-P\asymp E$，用 (4) 次行。此时高质量给另一槽的平方上盖（任意充分大 $N$）
$$
   \int_{\rm 后者}
      \omega^{-2N} \min((tE)^{2h},1)
                       (E-P)^{-1+2\nu}\,d\mu
             \le C\epsilon^{-1}t^{2-2\nu-2\delta} .
$$
确实 $m\asymp E\gtrsim1$，先依质量二幂分带，在 $1/t$ 处分开，再用 $\int\omega^{-2N}dP\,dk\le C_N/\epsilon$。选 $0<\nu<1/2-\delta$，$h\ge1$ 足够。这证明 (5)。

同法还有
$$
 \begin{split}
   r^{-1}|\langle (A-P)U_t,Z\rangle|
        &\le C_{n,\nu}\epsilon^{1-\delta-\nu}
                   t^{-\delta-\nu}(1+\mathcal E).                  \tag{6}
 \end{split}
$$
这里另一槽的平方上盖为
$\int\omega^{-2N}e^{-2tE}(E-P)^{1+2\nu}d\mu\le C\epsilon^{-1}t^{-2\delta-2\nu}$，用 $(E-P)/E\le2$ 即可。只有确定的低端磁波需要此积分，高端 $Z$ 的非磁分量不用选取任何内部坐标。

按 t16x [逐槽强入口的末段][point]，有 $\|Q u_t\|\le Ct g_Y(t)$。具体中心盘用高度单位下的单点通量上盖再乘 $t g_Y(t)$，外环 $d\ge t$ 用 03 [分环 (7)][ring]的法向版，每环至多 $C g_Y(t)d(t/d)^{3/2}$，可直接求和。因而
$$
        r^{-1}|\langle Q U_t,Z\rangle|
                       \le C_n\epsilon^{1-\delta}t^{1/2-\delta}.    \tag{7}
$$
这里用磁点端的算子值，不用两端的型范数分别估计。

最后 $J u_t=i t P u_t$。以 $U_t$ 测 (3) 得
$$
  r^{-1}\langle U_t,P Z\rangle-\lambda\langle U_t,Z\rangle
   =-r^{-1}\langle(A-P+Q)U_t,Z\rangle
                         -2lt\,r^{-1}\langle V_t,P Z\rangle .
$$
后项用 (5)，还乘 $O(t/\epsilon)$，所以其低端小量仍为 $(t/\epsilon)^n$。将其余两项中的 $U_t$ 换回点波也用 (5)。$|1-l/r|=O(\epsilon^2)$，其余费用由 (6)–(7) 支付。给定 $\kappa<1-2\delta$，先取 $\sigma,\nu>0$ 充分小，使 $1-(2+\sigma)(\delta+\nu)>\kappa$，再取 $n$ 使 $n\sigma-2\delta>\kappa$。以上每项都至多 $C_\kappa\epsilon^\kappa(1+\mathcal E)$，证 (1)。固定 $\eta$ 的连续性由首态强连续、实平移与指数矩上盖延至水平管内部，点波用上述加权谱尾逼近，或同 10 [带边稿末段][anchor]。统一收敛给极限连续。

[anchor]: ../../20261211-ising-c4-10-replica-coupling/orbit/anchor.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
[point]: ../../20261211-ising-kac-fold/generator/strong.md#中心圆盘
[ring]: ../../20261211-ising-c4-03-even-channel/plane/strong.md
[full]: ../../20261211-tangent-uniqueness/shell/ground/anchor.md
