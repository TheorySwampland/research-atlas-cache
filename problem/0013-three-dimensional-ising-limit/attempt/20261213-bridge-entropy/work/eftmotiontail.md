# 实临界磁尾的精确鞍点、最终严格对数凹及两种次阶代价

采用[强实倾斜 (1)–(7)](eftmotion.md)、[条件局部极限 (1)–(6)](eftmotionlaw.md)及其候选前提。另在第 3 节分别调用[横截过零曲面](rampsurface.md)和[对偶均匀源](analyticsmooth.md)。$N=L^3$，$p_X$ 为均匀实压，$P_X$ 为零场的磁源压力。以下均为纸面候选。

## 1　用真实实压给出相对误差

先保留多维与 $h=t\cdot f$ 满足 $|f|\le C|h|$ 的条件。记
$$
       w=Da(t),\qquad a(t)=\int p_X(t\cdot f),\qquad
       a_L(t)=N^{-1}P_X(t\cdot f(\cdot/L)).
$$
则存在唯一 $t_L$ 使 $Da_L(t_L)=w$，并有 $t_L=t+o(1)$。确实 $D^2 a_L$ 在 $t$ 的统一小邻域内有正下界，中心梯度误差趋零，故 $a_L(s)-s\cdot w$ 在该球内有极小点。由倾斜律同真空等价、线性无关方向方差严格正，极小点全局唯一。

记 $Q_L$ 为零场下 $U_L/N$ 的密度。则
$$
 \boxed{\quad
     Q_L(w)=(1+o(1))\frac{(N/2\pi)^{d/2}}
                 {\sqrt{\det D^2 a_L(t_L)}}\,
                        \exp[-N a_L^*(w)] .
 \quad}                                                            \tag{1}
$$
指数的共轭取**真实**压力。分母可换成 $\sqrt{\det D^2a(t)}$。相伴地，直接对密度在该点评价有
$$
 \nabla\log Q_L(w)=-Nt_L+o(\sqrt N),\qquad
 \nabla^2\log Q_L(w)=-N[D^2a_L(t_L)]^{-1}+o(N).                      \tag{2}
$$
只需在 $t_L$ 下对中心涨落使用[局部极限 (2)](eftmotionlaw.md)的无观测特例。事实上在固定 $t_L$ 下，对任意 $u$，
$$
 Q_L(u)=N^{d/2} e^{-N[t_L\cdot u-a_L(t_L)]}
                              q_{L,t_L}(\sqrt N(u-w)),
$$
$q_{L,t_L}$ 记此倾斜下中心涨落的密度。取值与求导得 (1)–(2)，没有对渐近等式的误差求导。

单变量 $t>0$ 时，令 $W=U_L/N$，有
$$
   \mathbb P(W\ge w)= (1+o(1))\frac{Q_L(w)}{Nt_L},\qquad
       \mathcal L(Nt_L(W-w)\mid W\ge w)
                   \xrightarrow{\rm TV}\operatorname{Exp}(1).     \tag{3}
$$
因为在同一倾斜下 $q_{L,t_L}$ 全轴有共同上界、在零处有正下界。用 $u=w+x/(Nt_L)$，受积式除以 $Q_L(w)$ 后至多 $Ce^{-x}$，且对固定 $x\ge0$ 渐近等于 $e^{-x}$。对[条件局部极限 (3)](eftmotionlaw.md)的全部观测资料，尾事件也有与精确取值 $w$ 同一高斯桥因子（该式中取 $z=0$，参考律取 $t_L$）。只须在固定 $x$ 段用该稿对 $z=x/(\sqrt N t_L)$ 的一致性和高斯密度的一致 Lipschitz 性，再用此指数尾去截断。超额的指数变量与观测资料渐近独立，亦为总变差意义。

## 2　任一固定光滑磁窗的远尾

固定任意非零实 $f\in C_c^2$，允许变号和任意零集。记 $D_X$ 为 $X(f)$ 的真空密度，
$$
      B_X(\lambda)=P_X(\lambda f),\qquad
      B_X'(\lambda_s)=s,\qquad I_X(s)=\lambda_s s-B_X(\lambda_s).
$$
对 $s\to+\infty$ 取 $r=g_X^{-1}(s)$、$Y=S_rX$、$L=1/r$。则
$$
   \boxed{\quad
      D_X(s)\sim\frac{e^{-I_X(s)}}{\sqrt{2\pi B_X''(\lambda_s)}},
         \qquad
      \mathbb P(X(f)\ge s)\sim D_X(s)/\lambda_s ,
      \quad}                                                       \tag{4}
$$
且
$$
 \begin{split}
      (\log D_X)'(s)&=-\lambda_s+o(B_X''(\lambda_s)^{-1/2}),\\
      (\log D_X)''(s)&=-(1+o(1))/B_X''(\lambda_s),\\
      \lambda_s&\asymp L^3/s,\qquad
      B_X''(\lambda_s)\asymp s^2/L^3 .
 \end{split}                                                       \tag{5}
$$
特别两端都**最终严格对数凹**，尽管没有假定真空律对数凹，也没有要求 Lee–Yang 可用的同号窗口。对实际切线的统一性保留至这些结论。

事实上精确换元给 $X(f)\stackrel{\rm law}=sY(f(\cdot/L))/N$。在 $Y$ 上取 $w=1$，唯一 $t_*$ 满足
$$
                       \int f\,p_Y'(t_* f)=1.
$$
$t_*$ 在正紧段内，因 $p_Y'$ 的一致小量界和大幅超线性，选 $|f|$ 有正下界的开集看大幅下界即可。于是 (1)–(3) 适用，$\lambda_s=Nt_L/s$，$B_X''(\lambda_s)=(s^2/N)a_{L,Y}''(t_L)$。在目标点附近固定此次换元的 $s,L$ 作空间值导数，即得 (4)–(5)。若 $g_X(r)=r^{-\Delta}$ 且 $X$ 为全尺度固定点，则对数曲率绝对值为常数乘 $s^{3/\Delta-2}$ 乘 $1+o(1)$，$\lambda_s\sim t_* s^{3/\Delta-1}$。一般情形系数受移动切线控制。

## 3　尾部可见的过零修正

回到第 1 节单变量，$t$ 在正紧段内，$w=a'(t)$。记
$$
     D_{L,X}(u)=N[a(u)-a_L(u)]\ge0 .
$$
有两个不带误差的夹界
$$
   D_{L,X}(t)\le N[a_L^*(w)-a^*(w)]\le D_{L,X}(t_L).                 \tag{6}
$$
分别在最大化中代入 $t$，以及对 $t_L$ 丢掉非正的均匀压力取等差。故可在**不求导次项**的情况下转移两种过零展开。

* 若 $f$ 满足[过零曲面 (1)](rampsurface.md)，且 $\Sigma$ 非空，取 $\ell M_X(\ell)=L$，$Y=S_\ell X$，则
$$
 -\log Q_L(w)=N a^*(w)
       +(L/\ell)^2\left[\int_\Sigma\tau_Y(t|\nabla f|)\,dA+o(1)\right].  \tag{7}
$$
$\tau$ 为该稿曲面系数。其证明对 $u f$ 的 $u$ 取正紧段一致，因截顶界和正规坐标余量共同，沿任意 $u_j\to u$ 可取同一极限。$\tau_Y$ 在非零紧段一致连续也由[梯度自由能的 Hessian](rampward.md)或该稿的截顶尾界和有限窗连续性。故 (6) 两端给同一首项。
* 若 $v\in C_c^2$ 非零，$f=q_X(v)$，$q_X=(p_X')^{-1}$，取 $t=1$，则
$$
 -\log Q_L(w)=N a^*(w)
                      +L\left[\int_{v\ne0} Z_X(v)|\nabla v|^2+o(1)\right].
                                                                    \tag{8}
$$
确实[对偶均匀源 (7)–(11)](analyticsmooth.md)的证明可同时用于 $u f$，$u$ 在 $1$ 附近。固定高度段给 $\int K_X(u f)u^2|\nabla f|^2$ 的对应截断。小高度档中 $|v|\asymp g(R_a)$、$|\nabla(uf)|\lesssim |\nabla v|/V(R_a)$，故同一 (10)–(11) 支配尾部。$u\to1$ 时得到所写系数。允许 $f=q_X(v)$ 随 $X$ 变动，因[对偶均匀源 (5)](analyticsmooth.md)给共同 $C^2$ 上界且在 $|v|$ 离零的一块开集有共同下界。

两式中 $-\log Q_L(w)$ 也可改为 $-\log\mathbb P(W\ge w)$，因为 (1)、(3) 的对数前因子仅 $O(\log L)$。在 (4) 的固定磁窗描述中，若 $f$ 满足横截条件，令 $X$ 换成 $S_r X$ 再用 (7)，可见尾部探测了两个尺度。体代价读 $S_r X$，首个修正读 $S_{r\ell}X$。在全倍率固定点情形，体项为 $s^{3/\Delta}a^*(1)$，曲面项为
$$
       s^{2(3-\Delta)/[\Delta(4-\Delta)]}
          \tau_X(1)\int_\Sigma(t_*|\nabla f|)^{2/(4-\Delta)}\,dA .
$$
没有得到一般切线上这两个系数各自的极限。

