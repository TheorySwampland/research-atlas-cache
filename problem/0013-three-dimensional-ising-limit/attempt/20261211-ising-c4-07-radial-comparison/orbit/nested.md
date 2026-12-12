# 三个迹的真实零向跳跃消失

Lacia，ising-c4-07。取[三应力稿 (1)](triple.md)的前提，特别是有正迹平均 $A>0$ 的不变概率及 $K_*=0$。再取[真实跳跃 (1)、(6)](cut.md)的候选前提。这里 $A$ 恢复为迹质量谱常数。

## 结论

取 $p,l$ 为未来类时，$p^2=M^2,\ l^2=N^2,\ k=p-l$，$X=-k^2$。在 $M,N$ 的正紧片内若 $|M-N|$ 有正下界，则当 $X\downarrow0$ 时，
$$
 \boxed{\qquad
   \langle\Omega,\Theta(-p)\Theta(k)\Theta(l)\Omega\rangle
                              \longrightarrow 0
     \qquad\text{于实 Wightman 密度}. \qquad}                      \tag{1}
$$
已去掉共同的平移动量守恒因子，最左端为输出 $p$ 行，转换号与[真实跳跃](cut.md)一致。结论也适用于各个真空动量紧片上带原文光滑权的测试。由此，若[零轴稿 (1)](deficit.md)和[实轴稿 (6)](cut.md#真实软窗)都成立，则
$$
   \boxed{\quad
       \mathcal D(\xi)=c,\quad c>0,\qquad
       J_\ell^*\kappa J_\ell=A(-\partial_M^2+2/M^2)-c/M^2
                 \quad\text{于正质量紧支光滑波的型上}.
        \quad}                                                      \tag{2}
$$
特别在 $\Re r>0$，
$$
                    W(M,r)=\frac{c}{16}(M^2+r^2).
                                                                    \tag{3}
$$
没有从 (2) 得到 $\kappa$ 自身约化 $J_\ell$ 的像。本页将这一分支的未知压缩降为常数，未从此消去该常数。

## 各边的 Fourier 核

在前向管内对按时间顺序的一条边取
$$
           D_\Delta(x)=(-x^2)^{-\Delta}
$$
的 Wightman 支，约定 $x=-i t e_0,\ t>0$ 时等于 $t^{-2\Delta}$，以 $e^{-ip\cdot x}d^3p$ 合成。令 $H_p=\mathbf1_{p\in V_+}$，$S_p=p^2 H_p$，$\delta_p=\delta_+(p^2)$ 表正频零壳，$\delta'_p=-\Box_p\delta_p/2$。四种核除去共同因子 $1/(2\pi_{\rm c})$ 后为
$$
 \begin{array}{c|rrrr}
 \Delta& -1/2 & 1/2 & 3/2 & 5/2\\ \hline
              &-4\delta'_p&2\delta_p&H_p&S_p/6 .
 \end{array}                                                        \tag{4}
$$
确实 $H_p(p^2)^{\Delta-3/2}$ 在 $x=-it e_0$ 的积分为 $2\pi_{\rm c}\Gamma(2\Delta-1)t^{-2\Delta}$，$\Delta>1/2$。$\delta_p$ 的该积分为 $\pi_{\rm c}/t$。Lorentz 协变和管内解析性给相应全式。乘 $-x^2$ 给动量上的 $\Box_p$，在零壳顶点外 $\Box_p\delta(p^2)=-2\delta'(p^2)$。这也确定了顶点延拓。

另一种核对顶点的约定如下。对紧支光滑 $G$，$s\downarrow0$ 时
$$
 \langle\delta'_p,G\rangle
      =-[s^1]\int \mathbf1_{p^0>0}\,\delta(p^2-s)\,G(p)\,d^3p .
                                                                    \tag{5}
$$
方括号取 $\sqrt s$ 展开的一次 $s$ 项，必须先扣掉 $\sqrt s$ 项。用 $t=p^0$ 及空间极角，右边取系数前为
$$
       \frac12\int_0^{2\pi_{\rm c}}\!\!\int_{\sqrt s}^\infty
                 G(t,\sqrt{t^2-s}\,\omega)\,dt\,d\omega .
$$
空间角平均后对空间半径平方光滑到零，故给出此展开，系数为连续温和分布。在负虚时间和未来类时方向上插入指数测试，积分为 $\pi_{\rm c}e^{-t_0\sqrt s}/t_0$，$t_0$ 为虚时间固有长度。可先加紧截断，余项的系数由指数尾控制。故负的一次 $s$ 系数为 $-\pi_{\rm c}t_0/2$，恰等于 $-\Box_p\delta_p/2$ 的变换。由正能管的唯一性得 (5)。

三点的实际 Wightman 核由[欧氏三迹式 (1)](triple.md)在严格正虚时间序上的值唯一确定。该式中每个单项分别为三条边的 (4) 的管内乘积。过到谱侧可先在三条独立的未来动量上作分布张量积，再推到 $(p,l)$。这个推前在谱支撑上是固有的，因为三份能量分别被 $p^0+l^0$ 上盖。因此没有任意增加的接触分布。

## 将两锥的包含关系取极限

由两端交换并取伴随只须 $M>N$。在 $l$ 静止系写
$$
       l=(N,0,0),\qquad k=(H,K,0),\qquad
       H=\frac{M^2-N^2+X}{2N},\qquad K=\sqrt{H^2+X}.
$$
令 $\lambda=(M^2-N^2)/(2N)>0$，故 $H,K\to\lambda$。引入共同边 $c$，另两条边
$$
                       b=l-c,\qquad a=p-c=b+k .
$$
在 $X=0$ 时，$b$ 在未来锥保证 $a$ 也在其中。不能仅凭此包含就把全部奇异分布的限制代入，下面保留 $X>0$ 再取极限。

除掉 (4) 的三个共同因子及三迹总系数，(1) 左侧的密度是下式按 $d^3c$ 的积分，
$$
       -\frac19\sum_{\rm cyc}\delta'_a S_b S_c
       -\frac13\sum_{\rm cyc}\delta_a(S_b H_c+S_c H_b)
       -\frac23H_aH_bH_c .
                                                                    \tag{6}
$$
此处 $H_a$ 仍指指示函数，与 $H$ 表能量分开。把 (6) 读成推前时，$\delta'_a$ 项可先用另外两份 $S$ 的光滑近似，离其顶点后只须一次导数，各阶跃所在的锥面在 $\delta_a$ 上是零测集。$\delta_a$ 项只需有界近似。对 $X>0$ 的严格参数片，顶点 $a=0$、$b=0$ 分别有另一条边严格不在未来锥，在 $c=0$ 时两条边严格在未来锥。由此顶点片用 (5)，其它片可对零壳以一次分部及支配收敛计算。该读法给出实际推前的局部密度，并非把原点三条奇异核作未经检验的点乘。

含 $\delta_a$ 或 $\delta'_a$ 的项都趋零。确实在正 $a$ 零壳上置 $a=(t,t\omega)$，若 $b$ 在未来锥，则 $t\ge H$ 且
$$
                   b^2=-X-2t(H-K\cos\theta)\ge0 .
$$
故 $\theta$ 只占 $O(\sqrt X)$ 的角宽。$c$ 在未来锥给上端紧支，$H$ 有正下界。对 $\delta'_a$ 项按 $\delta'(a^2)=(2a^0)^{-1}\partial_{a^0}\delta(a^2)$ 分部后只对 $S_b S_c$ 及 $(2a^0)^{-1}$ 求一次导数，所得仍在同一小角带上一致有界。其余部分以下分别积分。

## 三份普通边界

锥体积给
$$
            V=\lim\int H_a H_b H_c\,d^3c
                =\pi_{\rm c}\int_0^N\min(t,N-t)^2dt
                =\frac{\pi_{\rm c}N^3}{12}.
$$
对 $b$ 或 $c$ 取零壳的普通项，用壳上能量 $t$ 的测度 $dt\,d\theta/2$。按 $b$ 的零壳，$c^2=N^2-2Nt$，取极限后 $a^2$ 的角平均为 $2\lambda t$。按 $c$ 的零壳，$b^2=N^2-2Nt$，$a^2$ 的角平均为 $N^2-2Nt+2\lambda(N-t)$。所有指示函数按几乎处处取极限。于是
$$
 \begin{aligned}
   A_b&=\lim\int\delta_b(S_aH_c+S_cH_a)d^3c
        =\pi_{\rm c}(N^3/4+\lambda N^2/4),\\
   A_c&=\lim\int\delta_c(S_aH_b+S_bH_a)d^3c
        =\pi_{\rm c}(N^3/2+3\lambda N^2/4).
 \end{aligned}                                                      \tag{7}
$$
这里每行 $t$ 都从零积到 $N/2$。

## 零壳的两份导数

先取 $b$ 的导数。在 $b^2=s$，$t=b^0$ 的变量中，
$$
       a^2=s-X+2Ht-2K\sqrt{t^2-s}\cos\theta,\qquad
       c^2=N^2-2Nt+s .
$$
固定 $X>0$ 时原点附近 $S_a=0$。在 (5) 对 $s$ 微分，因两端的 $S$ 因子为零，移动的积分边界无额外项。置
$$
      T=\frac{X}{2(H-K\cos\theta)},\qquad
      E_X=\{\theta:H-K\cos\theta>X/N\}.
$$
按 $d^3 c$ 积分，有
$$
 \begin{split}
   \int\delta'_b S_a S_c
     =-\frac12\int_{E_X}\int_T^{N/2}
        \left[
          \left(1+\frac{K\cos\theta}{t}\right)(N^2-2Nt)
                     -X+2t(H-K\cos\theta)
        \right]dt\,d\theta .
 \end{split}                                                        \tag{8}
$$
除 $K\cos\theta\,N^2/t$ 外，其余部分直接收敛，给 $-\pi_{\rm c}(N^3/4+\lambda N^2/4)$。被单列的一项为
$$
      -\frac12 K N^2\int_{E_X}
             \cos\theta\log\frac{N(H-K\cos\theta)}{X}\,d\theta
                     \ \longrightarrow\ \pi_{\rm c}\lambda N^2 .
$$
在 $E_X$ 上 $H-K\cos\theta$ 与 $1-\cos\theta$ 一致可比。去掉的小弧长为 $O(\sqrt X)$，故常数对数项不贡献。剩下用支配收敛及
$\int_0^{2\pi_{\rm c}}\cos\theta\log(1-\cos\theta)d\theta=-2\pi_{\rm c}$
即可，最后的积分按 $\sin\theta$ 分部直接得到。因此
$$
           B_b=\lim\int\delta'_b S_a S_c\,d^3c
                         =\pi_{\rm c}(-N^3/4+3\lambda N^2/4).
                                                                    \tag{9}
$$
若把 $X$ 先放成零再形式微分，易漏掉 (8) 的下端项。

对 $c$ 的导数，$c=0$ 附近 $a,b$ 严格在未来锥，统一可用 (5) 的顶点约定。远离此点只积分普通一次导数，指示函数几乎处处收敛，允许直接取 $X\to0$。极限中 $b$ 在未来锥时 $a$ 也在其中，故用 $t=c^0$ 及角平均有
$$
  B_c=\lim\int\delta'_c S_a S_b\,d^3c
     =-\pi_{\rm c}[s^1]\int_{\sqrt s}^{N/2+s/(2N)}
       (N^2-2Nt+s)(N^2-2Nt+s+2\lambda(N-t))\,dt .
$$
积分到上端时被积式在 $s=0$ 为零。若下端取零，所需系数为 $N^3/2+3\lambda N^2/4$。扣去 $[0,\sqrt s]$ 后还须减去 $s=0$ 时原被积式对 $t$ 在零点的一阶导数的一半，即加上 $2N^3+3\lambda N^2$。故
$$
                  B_c=-\pi_{\rm c}(5N^3/2+15\lambda N^2/4).         \tag{10}
$$

## 合并

将 (7)、(9)、(10) 及锥体积代回 (6)，
$$
             -\frac{B_b+B_c}{9}-\frac{A_b+A_c}{3}-\frac{2V}{3}=0 .
$$
$N^3$ 与 $\lambda N^2$ 的系数分别消尽。上述上盖在 $M,N$ 正紧带且 $M-N$ 有正下界时一致，故对平滑测试亦成立。$N>M$ 用两端互换及共轭，证 (1)。

在 $X>0$ 时反顺序的真空波为零，故 (1) 与[真实割边 (1)、(6)](cut.md)给
$$
                     \sinh^2 s\,\mathfrak d(s)=0
                                  \qquad\text{于 }s\ne0 .
$$
$\mathfrak d$ 的支撑包含于单点零，其 Fourier 变换 $\mathcal D$ 只能是多项式。由[损失稿 (1)](deficit.md)，它为实偶且增长至多二次。因 $K_*=0$，同稿 (4)、(11) 禁止正的二次项，非负性禁止负的二次项，故为常数。由同稿 (8) 该常数严格正。代入同稿 (1)、(2) 即得 (2)、(3)。
