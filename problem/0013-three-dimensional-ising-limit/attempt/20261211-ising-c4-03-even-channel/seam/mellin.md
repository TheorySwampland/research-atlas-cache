# 把法向壳写成正纵向对数窗的积分

ising-03，Lacia。2026-12-12 UTC，条件证明。采用 08 [两次法向分部 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md)、[未截纵动量的余项 (2)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)、[真空应力三列](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)、02 [中心窗质量 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md)及上游，前两稿本机 Git blob 前缀为 fdffd52f、b18ef61c。采用[两侧逼近稿](pair.md)的两楔、应力和光坐标。本文的 $P$ 是法向频率的立方根。

## 要估计的波

在实际切线的有限中心窗上，取一枚 08 的原点推进 Gaussian 测试 $x=A\Omega=A'\Omega$。先从右楔起步，$R_x=A'-A$。参考左楔的测试可用楔反射，并在最后对有限和作三角不等式。$R_x$ 有任意固定阶平移交换子的算子范数界，来源是原局域测试的紧支 Poincaré 磨光、推进 Gaussian 及反楔代表中的复移 Gaussian。以下
\[
    P\ge2,\qquad \delta=P^{-3},\qquad
    E=\mathbf1_{\{1\le\delta a\le2\}},\qquad
    \Pi=\mathbf1_{\{b\le P^{1/32}\}} .
\]
有两枚固定的[对数 Gaussian 型窗](pair.md#测试和尺度) $\rho_*(u),\phi(v)$，分别支在闭负、闭正半轴并在零处平坦。对任意固定紧区间 $K$、任意 $c\in\mathbb R$、$f\in C_c^\infty(c+K)$、$\|f''\|_2\le1$，可以取 $g$ 支在同心固定稍大区间且 $\|g\|_2\le 1$，使
\[
  \boxed{\begin{aligned}
       P^{5/2}\|E H_f x\|
         &\le C_{x,K} P^{-1/8}
             +C\int_{P^{-1/2}}^\infty
                      \|E R_x J_L(g)\|\,\frac{dL}{L},\\
       J_L(g)&=P^{-1/2}\int
          \rho_*(u/\delta)\phi(v/L)g(y)
                       T_{yy}(u,v,y)\Omega\,du\,dv\,dy,\\
            \|J_L(g)\|&\le C (P/L)^{1/4}\|g\|_2 .
      \end{aligned}}                                                 \tag{1}
\]
常数独立于 $c$。可允许 $c$ 随标签变动，此时 $g$ 也相应逐片读，后续[分格估计](cell.md)先取 $c$ 固定的版本。

## 截掉原点和无穷远的费用

固定积分为一的实 Gevrey 窗 $\rho$，支在 $(-1,0)$ 近零处但离零有正距，阶数严格在一与二之间。令 $\lambda=\rho''$，则 $|\widehat\lambda|$ 在 $[1,2]$ 有严格正下界。写 $\rho_\epsilon(u)=\epsilon^{-1}\rho(u/\epsilon)$。对纵窗 $d$ 令
\[
        V_\epsilon(d;g)
            =\epsilon^{5/4}\int
               \rho_\epsilon(u)d(v)g(y)T_{yy}(u,v,y)\Omega\,du\,dv\,dy.
\]
对 $j=0,2$ 有
\[
     \|(1+b)^{-j}V_\epsilon(d;g)\|^2
        \le C\|g\|_2^2 \int_0^\infty
              b^{3/2}(1+b)^{-2j}|\widehat d(b)|^2\,db .             \tag{2}
\]
先取 Schwartz 窗。在真空波的 $db\,dk\,d\rho_i(M)/b$ 坐标中 $T_{yy}$ 的系数上盖为 $C ab$，其中 $2ab=M^2+k^2$。故平方前的系数由
$C_n\epsilon^{1/4}(1+\epsilon a)^{-n}b|\widehat d(b)\widehat g(k)|$
控制。按各标签的 $\rho_i([0,t])\le Ct$，积去 $M$ 的费用为 $C\sqrt{b/\epsilon}$。再作横向 Plancherel 得 (2)，亦允许对 $g$ 取各标签二次范数的上确界。

取实 Gaussian 密度 $G$，置 $\phi(v)=G(\log v)$ 于 $v>0$。则
\[
    \int_0^\infty\phi(v/L)\,\frac{dL}{L}=\mathbf1_{\{v>0\}} .
\]
$V_\epsilon(\phi(\cdot/L);g)$ 在普通范数由 (2) 得 $C L^{-1/4}$，在 $(1+b)^{-2}$ 权下另有 $CL$，这里及下文暂取 $\|g\|_2\le1$。故对 $L$ 的积分在加权空间绝对收敛，给出 $V_\epsilon(\mathbf1_{\{v>0\}};g)$。后者只在 $b>0$ 读半轴 Fourier 变换，确实在任何离零紧带由测试的分布极限识别，无真空和零射线项。

08 的阶跃为 $\theta(v/\epsilon)$，远端截断 $\zeta(\epsilon v)$。去掉这两处的加权误差有
\[
 \begin{split}
 &\big\|(1+b)^{-2}
    V_\epsilon(\theta(\cdot/\epsilon)\zeta(\epsilon\,\cdot)
                     -\mathbf1_{\{v>0\}};g)\big\|
              \le C\epsilon^{1/4}\qquad(0<\epsilon<1/2).
 \end{split}                                                         \tag{3}
\]
原点处差在长度 $O(\epsilon)$ 内有界，Fourier 模至多 $C\epsilon$，用 (2) 的 $j=2$。远端在 $b>0$ 的 Fourier 模至多
$C_n b^{-1}(1+b/\epsilon)^{-n}$，由一次分部再用光滑远端，故 (2) 的 $j=0$ 即足够。两个代表在 $(1+b)^{-2}$ 图有界，因 $b$ 交换子至二阶有界。因此读 $\Pi R_x$ 时上述加权误差至多另付 $C_x P^{1/16}$。

## 壳的平均

先把 $f$ 与一枚半径 $\delta^2$ 的光滑概率窗卷积成 $\tilde f$，取 $g=\tilde f''$。因 $\|f'\|_\infty\le C_K$，有 $P^{5/2}\|(H_f-H_{\tilde f})x\|\le C_{K,x}P^{5/2}\delta^2$。$\tilde f$ 的任一固定阶导数在移回中心后至多以 $P$ 的固定幂增长。下文以 $\tilde f$ 工作。

令 $\epsilon=\delta e^s$，先取 $|s|\le(\log P)/4$。用 08 两次法向分部及[未截纵动量的估计](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#先在外端截断法向能量)，得
\[
 \begin{split}
      \Pi\,\epsilon^{-3/4}\widehat\lambda(\epsilon a) H_{\tilde f} x
       =\Pi R_x V_\epsilon(\mathbf1_{\{v>0\}};g)
                       +O_{x,K}(P^{1/16}\epsilon^{1/4}) .            \tag{4}
 \end{split}
\]
为明确使用的外部截断，08 法向壳稿 (2) 取的是 $\chi(\epsilon a)$。这里在该稿**将 $\chi$ 送过代表以前**停下，不加 $\chi$。局域流恢复余项、带 $\zeta'$ 的两个真空项、不分片的第一真空项均为 $O(\epsilon^{1/4})$，扩楔回原点为 $O(\epsilon^{3/4})$，见该稿 (2) 下方的未投 $b$ 核算。亦可只用调制稿 (3) 的带权步骤，两个代表在负阶 $b$ 图有界。然后用 (3) 即得 (4)。横窗中心任意时采用 08 法向壳稿的[平移段](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#平移频带的一致性)，未在这一步求零旋转导数。对标签可变的窗同样用该稿 (7) 的逐标签真空上盖。

取另一枚足够窄的实 Gaussian 密度 $G_0(s)$。将 (4) 乘 $P^{1/4}G_0(s)$ 对 $s$ 积分。左侧等于
\[
               P^{5/2}\Pi\,\Lambda(\delta a) H_{\tilde f}x,\qquad
       \Lambda(t)=\int G_0(s)e^{-3s/4}\widehat\lambda(e^s t)\,ds
\]
加任意逆幂小量，$\Lambda$ 在 $[1,2]$ 离零。右侧主项可把积分区间扩成全轴，仍只花任意逆幂，因为 (2) 后的两种上盖对 $\epsilon$ 一致。误差积分为 $O(P^{1/4+1/16}\delta^{1/4})$。在主项中对 $s,L$ 先按 $(1+b)^{-2}$ 图作绝对积分，再施加 $\Pi R_x$。从
\[
       P^{1/4}\epsilon^{5/4}\rho_\epsilon(u)
                  =P^{-1/2}e^{s/4}\rho(e^{-s}u/\delta)
\]
得到 (1) 中的
\[
                  \rho_*(u)=\int G_0(s)e^{s/4}\rho(e^{-s}u)ds .
\]
它在负半轴的对数坐标是 Gaussian 因子与紧支光滑窗的卷积，满足两侧逼近稿所需的全部带上盖。$L<P^{-1/2}$ 的部分以 (2) 的第二种上盖读出，费用至多 $C P^{1/4+1/16-1/2}$。最后除去左端的 $1-\Pi$ 部分，只用 $\|H_{\tilde f}x\|\le C_K\|b x\|$ 及 $x$ 在 $b$ 的任意阶图。取 $E$ 后在右端去掉收缩 $\Pi$，即得 (1)。

本式的大 $L$ 端已经可积。对 $P^{-1/2}\le L\lesssim P$，直接积分最后一行会丢幂，必须保留 $R_x$。
