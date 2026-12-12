# 反向零面混合实性的完整剪切分布

本端 Lacia，条件证明。使用[剪切接触 (1)–(9)](cusp.md)的全部记号、候选输入和实源 $w$。这里把所有多项式矩合成一个有限阶实分布，不用任何自旋矩施于 $w$。所涉及的是两磁词以及源的横窗支在两端横坐标闭凸包之外的情形。

## 完整的读数

固定 $h,\eta$ 如前稿。在 $g\in C^\infty(\mathbb R)$ 上定义
$$
    T(g)=\int_{\mathbb R}
         \big\langle \widehat h(k)w,\
                    \mathscr R(k)\widehat{g(Y)\zeta}(k)\big\rangle
                                                        \frac{dk}{2\pi},
                                                                    \tag{1}
$$
仍先在质量带内积 $k$，再按质量加和。则 $T$ 是支在 $[y_-,y_+]$ 的有限阶实分布，
$$
                           T(1)=0,\qquad T(Y^l)=T_l(h,\eta).
$$
固定任意实 $t$，记 $Z_t$ 为 $u_1=t y,\ u_2=t z,\ v_1=v_2=0$ 的二磁波，取 $f_\epsilon(u,v,y_0)=q(u)\theta_\epsilon(v)h(y_0)$。则
$$
  \boxed{\qquad
    \lim_{\epsilon\downarrow0}\Im\langle W(f_\epsilon), Z_t\rangle
         =\frac14\, T\left(Y\longmapsto
                                 \int_{-\infty}^{tY}q(u)du\right).
       \qquad}                                                      \tag{2}
$$
$\theta$ 只需实光滑紧支且积分一。右端不依赖于它。保持 $q,h$ 后，极限在紧 $t$ 区间上对任意固定阶 $t$ 导数也成立。$T$ 可插实中心乘子，所有结论按对应直积分理解。以下不要求在质量带中选取 Lebesgue 密度。

任意固定 $t\ne0$ 和全部实 $q$ 可测出整个 $T$。给定 $g$，先令光滑紧支 $G$ 在 $t[y_-,y_+]$ 的邻域等于 $g(u/t)$，再取 $q=G'$ 即可。因而下列三项等价。

* 在一枚固定 $t\ne0$ 上，(2) 左端对所有 $q$ 为零。
* $T=0$。
* 前稿所有 $T_l(h,\eta)$ 为零。

最后一个等价用紧支分布的 Fourier 变换为整函数及 $T(1)=0$。若 $q$ 的支撑在 $t[y_-,y_+]$ 之外，(2) 自动为零。否则让 $u$ 穿过两端的投影区间，可读到同号条件单独不曾检验的部分。$u_i=c+t y_i$ 只须平移 $q$，故同式适用于任意两端的仿射纵移。

## 从移频到任意窗

对 $s\ge0$，在 (1) 的右槽额外乘
$\overline{\widehat\theta(s(M^2+k^2))}$，记为 $T_s(g)$，所以 $T_0=T$。这里 $s$ 不表示质量型的阶数。对 $g(Y)=e^{i rY}$，横频换成 $k-r$。用 (1) 中 $\mathscr R$ 的精确反射式及[剪切接触稿 (1)](cusp.md#约定和可测的量)，在实轴上有
$$
 \begin{aligned}
 \mathscr R(k)\widehat\zeta(k-r)
   &=\mathscr R(k)\mathscr R(k-r)\widehat\zeta(k-r)\\
   &=\exp\!\left(iS\int_{k-r}^k\frac{2M}{M^2+x^2}\,dx\right)
                                               \widehat\zeta(k-r).
 \end{aligned}                                                       \tag{3}
$$
这一步只在 $\widehat\zeta$ 上换轴。不能在 $g(Y)\zeta$ 上直接使用原来的反射不变性。

记 $P_A=\mathbf1_{\{A\le M<2A\}}$，$A\ge1$。令 $m(k,M,S)$ 为 (3) 的指数乘上 $\theta$ 的乘子。任意固定整数 $d\ge0$ 有
$$
        |\partial_k^d m(k,M,S)|
           \le C_d A^{-d}(1+|r|)^d(1+|S|/A)^d                       \tag{4}
$$
于该质量带上一致成立，包含 $s\ge0$ 全部范围。确实相位积分的 $j$ 阶导数由 $C_j |r| A^{-1-j}$ 控制，先将积分改写为固定长度的平移窗即可。其余由前稿对 $\theta$ 的导数估计。

将 $m$ 在 $k=0$ 展至 $d-1$ 阶。因为 $\widehat\zeta(k-r)$ 的反变换仍在 $[y_-,y_+]$ 内，所有多项式项都与 $\widehat h$ 配对为零。可先只在测试槽取有限自旋，再按前稿 (8) 去掉。余项经 (4) 及该式控制，
$$
 \begin{split}
 \big|T_{s,A}(e^{irY})\big|
    &\le C_d A^{\sigma-d}(1+|r|)^d
       \int |\widehat h(k)|\, |k|^d
       (1+A+|k-r|)^{c_0}
           \big(1+(1+|k-r|)/A\big)^d\,dk\\
    &\le C'_d A^{\sigma+c_0-d}(1+|r|)^{2d+c_0}.
 \end{split}                                                         \tag{5}
$$
$T_{s,A}$ 表该带的贡献。低端 $M\le1$ 用 (3) 左边和酉性，得 $C(1+|r|)^{c_0}$。因此对任意 $N$，各高带有 $C_N A^{-N}(1+|r|)^{m_N}$ 上盖，$m_N$ 为固定有限整数。对 $g$ 先在 $[y_-,y_+]$ 外截到固定紧支，再作 Fourier 反演。于是
$$
      |T_s(g)|\le C\sum_{j=0}^m\|g^{(j)}\|_{L^\infty(I_*)},\qquad
                         T_s(g)\longrightarrow T(g)\quad(s\downarrow0)
                                                                    \tag{6}
$$
对任意稍大固定开区间 $I_*$ 成立。极限先在每枚带内对 $k$ 作支配收敛。支撑和多项式矩的等式也按带成立。由 $\mathscr R\widehat\zeta=\widehat\zeta$ 得 $T(1)=0$。前稿 (4) 给各矩实值，故 $T$ 与其复共轭有相同的全部矩，即 $T$ 实。

若 $h$ 在 $[y_-,y_+]$ 左侧，(1) 还只读 $S>0$，右侧只读 $S<0$。事实上在固定质量带和固定输出自旋 $j$ 上，$((k-iM)/(k+iM))^j$ 的逆 Fourier 变换，$j>0$ 时支在 $Y\le0$，$j<0$ 时支在 $Y\ge0$，$j=0$ 时只支在零。用各自的单侧指数核或直接展开极点即可。乘子所在的自旋是 $\mathfrak r$ 作用后的自旋。由 (5) 与实轴酉性恢复全带。这里的分侧只用于 $s=0$，不把 $\theta$ 的乘子视为保单侧支撑。

## 从纵向频率撤回

先取 $\int q=0$。由 $a$ 标架上的波和[剪切接触稿的撤窗](cusp.md#撤源窗和读出接触)，
$$
   \langle W(f_\epsilon),Z_t\rangle
        =\frac1{4\pi}\int_0^\infty
                       \overline{\widehat q(a)}
                            T_{\epsilon/(2a)}(e^{itaY})\frac{da}{a}. \tag{7}
$$
固定 $\epsilon$ 时可先限正紧 $a$ 带，再据 (6) 及 $\widehat q(a)=O(a)$ 撤去限制。每一 $t$ 导数仅在 $T_s$ 的测试中多一份 $iaY$。在紧 $t$ 段上，一切所需固定阶半范数都只多付 $a$ 的固定幂。用 (6) 在 (7) 先撤 $\epsilon$，再将 $T$ 送到积分外。

由 $T$ 实及
$$
    \int_0^\infty
         \Im\left(\overline{\widehat q(a)}e^{i a h_0}\right)
                    \frac{da}{a}
       =\frac\pi2\int\operatorname{sgn}(h_0-u)q(u)\,du ,
$$
即得 (2)。后一恒等式可先用 $e^{-\lambda a}$ 及实反正切，再取分布极限。右端已与光滑 $q$ 卷积，在 $h_0$ 的固定紧段上各阶导数的极限也由左侧直接给出。

一般 $q$，固定测试所需的紧 $t$ 区间，在所有 $t[y_-,y_+]$ 的右侧取积分一的实光滑紧窗 $q_0$，保留严格余量。以 $q-(\int q)q_0$ 代入前段。被扣去的 $q_0$ 对 (2) 右端为零，对左端因一侧实性在 $\epsilon$ 充分小时恒为零，导数同样。这一步避免在 $a=0$ 给没有普通积分的公共纵坐标常数项指定值。

(2) 是源窗撤去后的反向零面接触判据。它没有声称从这一零面恢复任意磁词，也没有证明 $T$ 消失。
