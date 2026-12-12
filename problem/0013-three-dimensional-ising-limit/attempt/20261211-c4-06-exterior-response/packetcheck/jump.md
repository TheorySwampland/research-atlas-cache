# 固定位置输入在剪切谱上的复质量跳跃

Lacia，ising-06。采用 02 [双动量核 (1)–(4)](../../20261211-ising-c4-02-entropy/infinite/kernel.md)、[单零槽条带 (1)](../../20261211-ising-c4-02-entropy/pencil/axis.md)、03 [旋转参数平方 (1)、(6)](../../20261211-ising-c4-03-even-channel/balance/rotation.md)、本端[奇压力下盖 (1)](../pencil/subnet.md)及各自上游候选。定量常数另用[固定倍率积分 (1)–(11)](limit.md)、[模共轭差 (3)](reflection.md#两支作为同一谱的乘子)、08 [两种传递 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/radial.md)与各自上游。沿用奇剪切为反射实结构下纯虚的相位，$v_p=J_t[p^2/(p^2+M^2)]-J_w[pM/(p^2+M^2)]$。内积第二槽线性，$\sigma=\sqrt{\pi/2}$。

## 一枚谱密度

写 $N_{-1}=(1-\mu(e^{-ix}))Z$，在正质量轴定义两份普通谱读数 $n_t,n_w$。对实光滑紧支质量测试 $f$，
$$
        n_j[f]=\int_S\langle J_{j,X}f,N_{-1,X}\rangle_Xdm(X),
          \qquad j=t,w .
$$
两份都是实局部有限测度，允许变号。令 $g_-=(n_t+i n_w)/2$，$g_+=(n_t-i n_w)/2$。下标按与 $p\mp iM$ 相同的分母标记。两者都对 $dM$ 有密度，此后仍写为 $g_\mp(M)$。这些密度从 $M>0$ **全纯延拓到 $\Re M>0$**。若 $B>0$，则
$$
 \boxed{\qquad
       \liminf_{\epsilon\downarrow0}
          -\Im g_-\big(e^{i(\pi/2-\epsilon)}\big)>0 .
       \qquad}                                                      \tag{1}
$$
允许正无穷。在该圆弧上有更精确的相位关系，
$$
 \boxed{\qquad
        -\Im g_-(e^{i(\pi/2-\epsilon)})
            \ \sim\ -\frac{\epsilon^2}{16\pi}\,
                            P_+\big(i(\pi-\epsilon)\big),
        \qquad
        \frac{\Re g_-}{\Im g_-}\longrightarrow0 .
       \qquad}                                                      \tag{2}
$$
这里 $P_+(s)$ 为[两动量核](../../20261211-ising-c4-02-entropy/infinite/kernel.md#两个核)在 $p=e^{s/2},r=e^{-s/2}$ 的同号值，按[条带稿](../../20261211-ising-c4-02-entropy/pencil/axis.md#结论)延拓。$m$ 有限且某一倍率段的奇压力积分有界于子列时，
$$
 \boxed{\qquad
             \lim_{\epsilon\downarrow0}g_-(e^{i(\pi/2-\epsilon)})
                                   =-\frac i8 C_* ,
       \qquad}                                                      \tag{3}
$$
$C_*$ 是[剩余谱矩 (2)](limit.md#结论)。每一倍率段积分都趋于无穷时，(1) 左端为正无穷。$m$ 无穷时 (1)–(2) 仍成立。对任意 $p>0$，(1) 的左端还至少是
$$
                   \frac{p}{8\pi\sigma^2}\int q_p(X)dm(X),
$$
其中 $q_p$ 是[实轴的饱和差 (3)](sector.md#两个读数)。

因在实质量轴上 $g_-(M)=\overline{g_+(M)}$，将 $g_-$ 在负实轴按 $g_-(-M)=g_+(M)$ 延拓，其左右半平面的自然解析代表满足 $g_-(-\bar z)=\overline{g_-(z)}$。若 $B>0$，这两枚代表在 $z=i$ 处不可能有共同的有限极限。此处是固定的一份 $N_{-1}$，不需要先对其自旋、动量或位置插入求导。

## 从实谱到两个解析分支

$D_X([0,L])\le C L$ 及 $\int\|N_{-1,X}\|dm<\infty$ 给两份测度的总变差在 $(0,L]$ 上至多 $C\sqrt L$。具体先在每枚切线上对 $|f|\le1$ 的窗用 Cauchy，再积分中心。实性来自楔实结构与横反射的复合，亦可在 $v_p$ 的两种符号上分别读实配对再取和差。对 $p\in\mathbb R^\times$，令 $Q(p)$ 是 02 双动量核的 $Q(p,1)$。有
$$
     Q(p)=B-\int_0^\infty
            \left(\frac p{p-iM}dg_-(M)
                           +\frac p{p+iM}dg_+(M)\right) .           \tag{4}
$$
这就是 $Q=B-\int\langle v_p,N_{-1}\rangle dm$，分母合并给 $(p^2dn_t-pMdn_w)/(p^2+M^2)$。无穷端由变差上盖按二幂段求和绝对收敛。(4) 在左右两开半平面分别全纯，记对应的代表为 $Q_{\rm R},Q_{\rm L}$。

令 $s=\log p$ 取 $|\Im s|<\pi$，以 $\widetilde Q_{\rm R}$ 表右分支在去负实轴平面的延拓。类似对 $s=\log(-p)$，以 $\widetilde Q_{\rm L}$ 表左分支在去正实轴平面的延拓。02 的核公式与齐次性给
$$
 \boxed{\begin{aligned}
      \widetilde Q_{\rm R}(e^s)
          &=\tfrac12 e^{-s/2}\coth^2(s/2)P_+(s),\\
      \widetilde Q_{\rm L}(-e^s)
          &=\tfrac12 e^{-s/2}\tanh^2(s/2)P_-(s).
 \end{aligned}}                                                      \tag{5}
$$
$P_-(s)$ 用 $r=-e^{-s/2}$。首式零点取可去值，因 $P_+(s)$ 在零点至少二阶消失。次式说明物理左分支在 $p=-1$ 至少二阶消失。两式都是先用实 $s$，再用已知条带及一元唯一性。

在 $p=i x$、$x>0$，两枚延拓均已越过该竖线。由 (4) 的 Cauchy 跳跃，
$$
 \boxed{\qquad
        g_-(z)=\frac{\widetilde Q_{\rm L}(iz)-
                            \widetilde Q_{\rm R}(iz)}{2\pi i z},
             \qquad \Re z>0 .
       \qquad}                                                      \tag{6}
$$
具体先对 $x$ 紧支在正半轴内的测试，将 $(B-Q(p))/p$ 在 $p=a+ix$ 和 $p=-a+ix$ 的值相减。第一分母给核 $2a/(a^2+(x-M)^2)$，第二分母给 $2a/(a^2+(x+M)^2)$。当 $a\downarrow0$，前者收敛到 $2\pi$ 乘该测度，后者给零。远端用变差上盖，一致越线的值即为密度，证 (6)。在该半平面 $iz$ 在上半平面内，故解析性明确。另一行用共轭反射即得。整套推导不要求单枚切线有绝对连续的剪切谱。

## 同号压力必有的负端

记 $K=P_- -P_+$。03 的[逐频率平方 (6)](../../20261211-ising-c4-03-even-channel/balance/rotation.md#逐频率的平方)给
$$
          \widehat P_+\le\widehat H-\tfrac12\widehat K,\qquad
          |\widehat H(\xi)|\le\frac{C}{\cosh(\pi\xi)} .
$$
这里 $H$ 只在本节表示该稿的显式上盖，Fourier 变换取 $e^{-is\xi}$。确实 $(P_-+P_+)/2$ 的变换在 $\widehat H$ 以下。取 $s=i(\pi-\epsilon)$，用正 Fourier 权积分，得
$$
             P_+(s)\le O(1/\epsilon)-\tfrac12K(s) .
$$
可在任一闭子带取反演，指数可积性来自同稿的旋转上盖，也可沿 02 的条带水平线用 $e^{-|\Re s|/2}$ 移线获得。由[奇压力下盖 (1)](../pencil/subnet.md#结论)，若 $B>0$ 则
$$
                  \liminf_{\epsilon\downarrow0}
                      -\epsilon^2 P_+(i(\pi-\epsilon))>0 .          \tag{7}
$$
取 $z=e^{i(\pi/2-\epsilon)}$，$p=iz=e^s$。由 (5)，$\widetilde Q_{\rm L}(p)=O(\epsilon^2)$，$\coth^2(s/2)=-\tan^2(\epsilon/2)$。代入 (6) 即得
$$
     g_-(z)=\frac{i e^{3i\epsilon/2}}{4\pi}
                      \tan^2(\epsilon/2)P_+(s)+O(\epsilon^2).
$$
因 $P_+$ 实偶，虚轴取实值。按 (7) 得 (1)–(2)。若每个倍率段积分都趋于无穷，按[奇压力密度 (1)](frequency.md#结论)即有 $\epsilon^2 K(i(\pi-\epsilon))\to+\infty$，同一计算给正无穷。

## 与逐条饱和差的比较

只须考虑某一倍率段的积分有有限下极限的情形。由[固定倍率下界 (3)](limit.md#结论)及[奇压力密度 (1)](frequency.md#结论)，
$$
        \liminf_{\epsilon\downarrow0}
            \epsilon^2 K(i(\pi-\epsilon))\ge4\sigma^2 C_* .
$$
事实上在负半轴用 $y=\epsilon|\xi|$，按 $|\Gamma(3/2+i\xi)|^2=\pi(\xi^2+1/4)/\cosh(\pi\xi)$，正紧段上的权趋于 $4\sigma^2 y^2e^{-y}$。用分段常数下盖和固定倍率式，再穷尽正半轴，$\int y e^{-y}dy=1$。故 (2)、(7) 前的 Fourier 上盖给 (1) 左边至少 $C_*/16$。

此时 $P J_w=J_w$，$P$ 为整锥标准部分投影。因而 $q_p$ 是实外窗下 $\|\mathcal J_+\psi_p+\psi_p\|^2$ 的一半。对[模共轭差 (3)](reflection.md#两支作为同一谱的乘子)取 $t=0$、质量函数 $(M^2+p^2)^{-1/2}$ 和单位实外窗，用[单条大长度稿末节](../pencil/arrival.md#放开输出窗及等号)的外窗无关性，得
$$
       \frac p{\sigma^2}\int q_p(X)dm(X)
          =\int_0^\infty(1-e^{-\pi\alpha})^2d\rho(\alpha)
          \le\frac\pi2 C_* .
$$
这里先在质量紧段读数，解除截断时，单中心由线性累计谱上盖，整份差由模共轭差给出的参考二次上盖收敛。右侧已用详细平衡，最后一步是 $\tanh(\pi\alpha/2)\le\pi\alpha/2$。这证明所述比较。

## 有限测度下两份剪切的首阶相同

以下取 $m$ 有限。令 $\mathcal H_t=\mathcal H$ 为 08 的三半阶变换，$\mathcal H_w=\mathcal S$，$u_j$ 表 $J_j\mathcal H_j$ 的[角传递 (1)](../../20261211-ising-c4-08-even-spectrum/radial.md#内部长度)。$u_t$ 在此处用三半阶，须与[余弦输入](boundary.md)区分。写 $J_j^*J_j=D I$，$a=3/2+i\xi$，
$$
             \kappa_j(\xi)=\frac{D-\|u_j(a)\|^2}{2}\ge0 .
$$
$\kappa_w$ 就是[固定倍率稿](limit.md#结论)的短端平方 $k(3/2+i\xi)$，区别于本稿 (5) 所用的双动量核。由该稿，在 (3) 的假设下 $P J_w=J_w$，且两伸缩的差 $L=D_+-D_{\rm g}$ 在该列的压缩谱有一阶绝对矩，带号一阶矩为 $C_*$。整锥标准部分、$L$ 的谱投影都与平移和 Lorentz 群对易，故在 $J_t$ 上有相同结论。这里两列压缩可在正时间样壳上按动量分解，静止系转角 $\pi/4$ 交换两个实剪切方向，在适配标架中只依赖速度。严格地可将速度分成小片，在每片使用一份固定的 Lorentz 变换，按协变性解出旋转后的系数，再令分片直径趋零。等价地，压缩在两列上先对动量乘子分解，按推进、零旋转去掉外部依赖，由静止转动对称知两对角相等。

有
$$
          \lim_{R\to\infty}\int_{d_1R}^{d_2R}\kappa_j(\xi)d\xi
                           =C_*\log(d_2/d_1)
                           \qquad(0<d_1<d_2).                      \tag{8}
$$
奇列即[固定倍率的等号](limit.md#中心总量有限时的极限)。偶列说明该证明所需的变化。参考内部算子换成 $h_2=\mathcal H r^2\mathcal H=-\partial_M^2+2/M^2$，光滑紧支 $F$ 仍离质量零点。该稿 (10) 直接用真实生成元同参考生成元的期望差，参考侧额外势 $2/M^2$ 与相位乘法交换，费用为 $O_F(1/R)$。按[三半阶长度乘子](../../20261211-ising-c4-08-even-spectrum/radial.md#二次型与额外上界)，长度平方的差在 Mellin 线上为 $2\kappa_t(\xi)$ 乘参考振幅模平方。其前因子 $m_t(a)$ 的模平方为 $\xi^2+9/4$，取代奇列的 $\xi^2+1/4$，不改变该稿 (11) 的首项。故按同一正测度紧段上盖和驻相证明得 (8)。

直接求同号长度核的 Fourier 变换，
$$
 \begin{aligned}
    \widehat P_+(\xi)
       &=\sigma^2|\Gamma(a)|^2
          \left(\frac{|a|^2}{|a-1|^2}\|u_t(a)\|^2
                                    +\|u_w(a)\|^2-2D\right)\\
       &=-2\sigma^2|\Gamma(a)|^2(\kappa_t+\kappa_w)
                   +2\sigma^2|\Gamma(a-1)|^2\|u_t(a)\|^2 .
 \end{aligned}                                                       \tag{9}
$$
为证，正 $p$ 时 $Z_p$ 的奇行是 $\sigma J_w\mathcal S[p e^{-pr}]$，偶行在正长度上为
$$
            \sigma J_t\mathcal H[(r^{-1}+p)e^{-pr}].
$$
在任一正长度带可将 $r^{-1}$ 从零端截去，用[径向稿 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/radial.md#内部长度)及 $\mathcal H\mathcal C=P_{\rm Hardy}-I$ 即得。用长度一次图读时，输入乘 $r$ 后已平方可积，故可放开截断。两枚输入的 Mellin 系数分别是 $\Gamma(a)p^{1-a}$ 和 $a\Gamma(a-1)p^{1-a}$。在 $p=e^{s/2},r=e^{-s/2}$ 的两槽，长度配对按对数伸缩等距，去掉参考平坦项 $2D\sigma^2|\Gamma(a)|^2$，即得 (9)。

令 $s=i(\pi-\epsilon)$，用 (8) 及 $|\Gamma(a)|^2=\pi(\xi^2+1/4)/\cosh(\pi\xi)$，
$$
           \epsilon^2 P_+(s)\longrightarrow -4\sigma^2 C_*,
              \qquad \epsilon^2 P_-(s)\longrightarrow0 .
$$
具体将 (9) 的第一行损失逐项在 $\xi>0$ 以 $\epsilon\xi=y$ 换元。偶性合并两个半轴后，每份贡献为 $-2\sigma^2 C_*\int_0^\infty y e^{-y}dy$。由 (8) 每个充分大二幂带的积分有共同上盖，故可去掉两端。最后一项因 $|\Gamma(a-1)|^2=\pi/\cosh(\pi\xi)$ 只付 $O(1/\epsilon)$。$P_-$ 用 $\widehat K=4\sigma^2|\Gamma(a)|^2\kappa_w$ 即得。代回 (6)，由 $\sigma^2=\pi/2$ 证 (3)。

**范围。** 这里用同一实测试在固定的一份 $N_{-1}$ 上得到两条解析代表。没有证明右半平面代表能在 $M=i$ 处按带号质量的实反射与左半平面粘合。实际投影在该点的相容性正是尚待处理的障碍之一。
