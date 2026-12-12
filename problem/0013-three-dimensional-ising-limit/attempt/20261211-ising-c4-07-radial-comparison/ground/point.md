# 真磁点的一条实推进轨道

本端 ising-c4-07，Lacia。采用[紧外窗 (1)–(3)](gaussian.md)、05 [单磁标架 (3)–(5)](../../20261211-ising-c4-05/boost/spin.md)、[磁波粗界 (3)](../../20261211-ising-c4-05/energy/packet.md)、t16v [光向试探 (3)](../../20261211-tangent-uniqueness/shell/stationary/oscillator.md)、t16w [单条线段式 (1)](../../20261211-conformal-locality/light/single.md)和[中点回归 (1)–(5)](../../20261211-conformal-locality/escape/length/README.md)及各自候选上游。以下以 $K_X(1)=1$ 固定一条实际切线，$Q=D^*|y|^2D$ 为二次真面位置型，$A$ 是物理能量，$P$ 为任一水平轴动量，$p=|\mathbf P|$。本页直接使用正高度磁点 $u_t=e^{-tA}\xi(0)$，不用预解或多项式代替磁点。

## 结论

设 $J$ 是选定轴的自伴刚体推进，$i[J,A]=P$。对每个 $t>0$，
$$
 \boxed{\qquad
      \lim_{\theta\longrightarrow\infty}
        \frac{ Q[e^{-i\theta J}u_t]}{\cosh\theta}
           =-t^2 K_X'(2t)-4t\,P_X(2t,1/2).
         \qquad}                                                    \tag{1}
$$
$P_X(R,w)$ 是 t16w 所用的线段双原函数，端点取零。通过反射，$\theta\to-\infty$ 同式。左边也可写成真面真实范数的极限
$$
          \frac1{\cosh\theta}\,
           \left\||y|D\,e^{t\sinh\theta P}u_{t\cosh\theta}\right\|^2 .
$$
两侧有同一二点的能量恒等式
$$
       A[e^{-i\theta J}u_t]=-\cosh\theta\,K_X'(2t) .
$$
所以在所引上游下，完整 C 等价于每一条实际切线各自满足
$$
  \boxed{\qquad
        \lim_{\theta\to\infty}
           \frac{Q[e^{-i\theta J}u_{1/2}]}
                {A[e^{-i\theta J}u_{1/2}]}\ \ge\ \frac14 .
         \qquad}                                                    \tag{2}
$$
确实 (2) 恰为 t16w 的 $P_X(1,1/2)\le0$。反向在尺度律下 $P_X$ 为零。这里只给出极限与判据，未从位置型本身取得 (2) 的符号。

## 固定的光向磁波

按[推进坐标](channel.md)取 $r\to\infty$、$\epsilon=1/(\sqrt2 r)$，$U_\epsilon=e^{i\log(1/\epsilon)J}$，$2ab=M^2+k^2$，$k$ 为另一水平动量。给定 $c>0$，令
$$
       \psi_c=e^{-a-c b}\xi(0),\qquad
       V_{r,c}=U_\epsilon^*\psi_c
          =e^{lP}u_{r'},\qquad r'=r+\frac c{2r},\quad
                                  l=r-\frac c{2r}.
$$
这些波在物理谱上有固定参数的能量余量，固定 $r,c$ 时都可作 Schwartz 磁测试，故在位置型域。记 $Q_1,Q_2$ 分别为纵向、横向的真面位置平方。将证
$$
 \boxed{\quad
    \lim_{r\to\infty} r^{-1}Q_1[V_{r,c}]=0,\qquad
    \lim_{r\to\infty} r^{-1}Q_2[V_{r,c}]
                              =\mathcal Q[\psi_c],
          \qquad \mathcal Q=b(-\partial_k^2+\Lambda^2).
       \quad}                                                       \tag{3}
$$
固定 $c$，左边在充分大 $r$ 一致有界。只用一条切线内的收敛，但将在分环时对不同单位使用统一上盖。

对 $\chi\in C_c^\infty(0,\infty)$、$\omega\in C_c^\infty(\mathbb R)$，先在 $V_{r,c}$ 上乘 $m_r=\chi(P/r)\omega(k)$。在推进坐标中成为
$\chi(b-\epsilon^2a)\omega(k)e^{-a-cb}$。把 $e^{-cb}$ 换成 $e^{-c(b-\epsilon^2a)}$，差除以 $\epsilon^2$ 后在物理壳为有共同 Schwartz 延拓的测试。可在 $a\le -c_1$ 处截去，$c_1>0$ 取足够小使支撑上的 $b$ 仍有正下盖。因 $a\ge0$ 时 $b\ge b-\epsilon^2a$，若 $c$ 可变，任意固定半范数只多付 $(1+c)^D e^{-c_2 c}$，$c_2>0$ 与 $\chi$ 有关。由 05 粗界和[紧外窗 (1)](gaussian.md)，得 (3) 在这一截断后的版本，光面乘子为 $\chi(b)\omega(k)$。尤其对任意实际切线、$c>0$ 和 $r\ge1$，
$$
        r^{-1} Q[m_r V_{r,c}]\le C_{\chi,\omega} e^{-c_3 c}          \tag{4}
$$
其中 $c_3>0$ 固定。这个共同上盖也允许 $c$ 很小。

## 按半径只留一个角窗

下文固定 $c$，令 $r$ 足够大，使 $r/2\le l\le r$。以 $\varphi$ 表水平动量对所选轴的夹角。在协变 Fourier 梯度表示中，$Q$ 是该梯度像再作水平动量微分的平方。$Q[V_{r,c}]$ 的非负积分密度对 $p\,dp\,d\varphi$，将 $\varphi$ 与 $-\varphi$ 平均后，具有形式
$$
          e^{2lp\cos\varphi}
              \big[B_+(p)(1+\cos\varphi)+
                   B_-(p)(1-\cos\varphi)\big],
                        \qquad B_\pm(p)\ge0 .                     \tag{5}
$$
确实在 $p>0$ 上先把 $u_{r'}$ 的梯度像按角度酉旋回。两个导数分别为径向弱导数及乘 $1/p$ 的角向弱导数。对 $V_{r,c}$ 各自再加 $l\cos\varphi$ 和 $-l\sin\varphi$ 乘未微分梯度，最后乘同一指数。平方和中的纯指数导数平方与角度无关，交叉项只含两种一次三角函数。去掉奇部，所剩一次多项式在 $\cos\varphi=\pm1$ 皆非负，即得 (5)。可以先在固定环带作此计算，那里角度酉作用的图由分布导数给出；也可从旋转协变直接把未倾斜的三份梯度内积转回。式 (5) 只用于对称角集合。

令 $Z=lp\ge1$。对两种符号分别有
$$
 \begin{aligned}
   \int_{-\pi}^{\pi} e^{2Z\cos\varphi}(1\pm\cos\varphi)d\varphi
     &\le C\int_{|\varphi|\le 1/(2\sqrt Z)}
                    e^{2Z\cos\varphi}(1\pm\cos\varphi)d\varphi,\\
   \int_{|\varphi|>L/\sqrt Z} e^{2Z\cos\varphi}(1\pm\cos\varphi)d\varphi
     &\le C e^{-c_4 L^2}
              \int_{-\pi}^{\pi}e^{2Z\cos\varphi}(1\pm\cos\varphi)d\varphi .
 \end{aligned}                                                       \tag{6}
$$
分别提出 $e^{2Z}Z^{-1/2}$ 和 $e^{2Z}Z^{-3/2}$，用 $1-\cos\varphi\asymp\varphi^2$ 即可。因此整环代价可用靠近轴的一份位置能量支付，即便小角权前的常数消失也不例外。

对 $p\in[r x,2r x]$、$r\sqrt x\ge2$，按 (5)–(6)，只需 $P/(rx)$ 在某个共同正紧段、$|k|\le C\sqrt x$。取一枚固定紧外窗 $\chi(P/(r x))\omega(k/\sqrt x)$，在此区域的邻域恒一。因此该区域内的位置型积分等于乘窗后的对应积分，乘子的微分在那里为零。现以 $\lambda=1/\sqrt x$ 作新单位，$Y=X_{[\lambda]}$，$r_1=r\sqrt x$。由动量乘 $\lambda$、真面位置型在新单位除以 $\lambda$，以及
$$
    r(A-P)+\frac c{2r}(A+P)
       =r_1(A_Y-P_Y)+\frac{cx}{2r_1}(A_Y+P_Y),
$$
$V_{r,c}$ 在新场中正是 $g_X(\lambda)V^Y_{r_1,cx}$。由 (4)，原来的 $Q[V_{r,c}]$ 在该环的积分除以 $r$ 至多
$$
 \boxed{\qquad
       C g_X(1/\sqrt x)^2 e^{-c_3 c x}
            \le C\big(x^\alpha+x^\beta\big)e^{-c_3 c x}.
         \qquad}                                                    \tag{7}
$$
这里 $\lambda r_1=r$，没有再留一个半径因子。$\alpha,\beta$ 为滑动磁幂。在 $p\le 8/r$，改用 $\lambda=r$，给一枚固定水平低频盘加平顶窗。此时 $r_1=1$、参数 $c/r^2$，谱乘子 $e^{-(A_Y-P_Y)-c(A_Y+P_Y)/(2r^2)}$ 在这份紧水平频带上有共同 Schwartz 延拓。由 05 粗界在单位参数的版本，费用除以 $r$ 后至多 $C_c g_X(r)^2$，趋零。

## 撤外窗及常数

(7) 按 $x$ 的二幂环求和给 $Q[V_{r,c}]/r$ 一致有界，且 $p/r$ 的小端和大端都能一致舍去。在任一固定正紧段 $\alpha_0\le p/r\le\beta_0$ 内，(6) 给 $|k|>L$ 的代价至多 $C_c e^{-c_{\beta_0}L^2}$，也给 $P<p/2$ 的代价趋零。故任意精度下可先选 $\chi$ 在 $[\alpha_0/2,\beta_0]$ 为一，再选 $\omega$ 在 $[-L,L]$ 为一，使用值在 $[0,1]$ 的平滑截断。将 $V_{r,c}$ 换成 $m_r V_{r,c}$ 在位置根图中还需支付乘子微分。其费用在除以 $\sqrt r$ 后至多
$$
      \left(C_{\alpha_0,\beta_0}/r+C/L\right)
                              \sqrt{A[V_{r,c}]/r} .
$$
右侧的能量比有界，由 $U_\epsilon A U_\epsilon^*/r=b+\epsilon^2a$ 在 $\psi_c$ 上的期望即得。先送 $r\to\infty$ 再去截断，光面一侧在 $\mathcal Q$ 图中也收敛，因为 $b$ 截断与 $\mathcal Q$ 对易，$k$ 截断只付一次 $O(1/L)$。于是得 (3)。

取 $c=t^2/2$、$r=t e^\theta/2$。则 $r'=t\cosh\theta$，$l=t\sinh\theta$，$V_{r,c}=e^{-i\theta J}u_t$，由刚体在标量点上的作用。另一方面 t16v 光向试探 (3) 取 $R=2t$，给出
$$
       (\mathcal Q+2a)[\psi_c]=-2tK_X'(2t)-4P_X(2t,1/2),
                 \qquad 2\langle\psi_c,a\psi_c\rangle=-tK_X'(2t).
$$
末式用 $\|\psi_c\|^2=K_X(\sqrt{8c})$ 和改动 $a$ 的系数求导。故 (3) 给
$$
      \lim_{r\to\infty} r^{-1}Q[V_{r,c}]
                       =-t K_X'(2t)-4P_X(2t,1/2).
$$
由于 $r/\cosh\theta\to t$，即证 (1)。能量恒等式可在 $u_t$ 上用 $e^{i\theta J} A e^{-i\theta J}=A\cosh\theta+P\sinh\theta$ 和水平对称直接读出。

这里的外窗撤去依赖本端[对楔小槽](suppression.md)和[竖直线](vertical.md)的有号证明。$Q$ 在一般光滑能量向量上的类似极限并未声称。
