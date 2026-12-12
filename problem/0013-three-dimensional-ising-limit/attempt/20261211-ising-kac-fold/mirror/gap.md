# 两侧高类空差不需要纵向消矩

采用[实核 (1)–(6)](real.md)、[面能量及探测器 (1)–(5)](energy.md)、t16w [相反调制 (1)–(9)][beat]、[法向间隙 (1)][half]、[点型及倾楔 (1)–(4)][tilt]和[异带任意转移 (7)][negative]的候选输入。取固定实际切线和 $1/2<\alpha_0\le\beta<3/4$ 的滑动幂，$\delta=\beta-1/2$。$a,b,k$ 为物理动量，$\alpha,\gamma,\kappa$ 表其有号转移，光向相位 $au+bv-ky$。

## 结论

在[点型及倾楔 (1)][tilt]中取 $n=0$，即纵窗 $h=\delta_0$，横窗 $f$ 光滑紧支，$K=cR$，$c>0$ 固定，$R\ge2$，$\chi$ 实光滑紧支在 $(c^2,\infty)$。记
$$
 \begin{gathered}
   F(z)=\int \frac{\chi(d)}{z+d}\,dd,\qquad F_*(z)=F(z-c^2),
          \qquad g(y)=e^{iK y},\\
   B_R^\sigma=-c^{-2}\left(
        i[H_g,T_{R,F_*}^\sigma(\overline g f,\delta_0)]
                         +T_{R,F}^\sigma(f,\delta'_0)\right),\qquad
   A_R^\sigma=(B_R^\sigma+B_R^{\sigma *})/2 .
 \end{gathered}
$$
这里 $T_{R,F_*}^\sigma$ 用 $F_*(2(\alpha+i\sigma0)(\gamma-i\sigma0)/R^2)$ 乘在磁场转移上。作相反调制的奇部也适用下式。令 $0<\zeta<1$ 固定，
$$
      P=\mathbf1_{\{a\le R^{1+\zeta},\,b\le L\}},\qquad
                    1\le L\le R^{(1-\zeta)/2}.
$$
对每个 $\eta>0$，有固定有限的 $m$ 满足
$$
 \boxed{\qquad
       \|P(B_R^+-B_R^-)P\|+\|P(A_R^+-A_R^-)P\|
                 \le C_{\eta,\zeta,c,\chi,f}
                        (1+L)^m R^{-1/20+\eta} .
 \qquad}                                                           \tag{1}
$$
对 $f$ 只需固定的支撑盒和上确界。也可将 $h$ 取成任意固定的光滑紧支纵窗，不规定任何矩。最后两槽改用普通能量的充分高次图亦有 (1) 中的 $R$ 次幂。未证明 $A_R^\sigma$ 自身的图上盖在 $R$ 一致，或单磁内部波的无损极限。

## 只保留必要的中间带

由实核的两岸差，记
$\Delta T=T_{R,F_*}^+(\overline g f,\delta_0)-T_{R,F_*}^-(\overline g f,\delta_0)$。它与其伴随只读
$$
                -2\alpha\gamma/R^2\in I\Subset(0,\infty).
$$
$T_{R,F}^\sigma(f,\delta'_0)$ 之差在两原带间恰为零，当 $R$ 充分大时 $L R^{1+\zeta}=o(R^2)$。在对易子第一项要将 $\Delta T P$ 配到 $H_g^*P$ 上，第二项将 $(\Delta T)^*P$ 配到 $H_g P$。二者估计相同。中间槽只读
$$
                        b\le L,\qquad |k|\le C_c R .
$$
事实上 $H_g=b e^{iK Y}\mu(e^{iKx})$ 的横向动量只平移 $K$，$Y=i\partial_k$，而原带满足 $|k|\le \sqrt{2 L R^{1+\zeta}}=O(R)$。因此 $\Delta T$ 的横向转移也只需 $|\kappa|\le C'_cR$。这是纵频接近零时仍能在下文取固定测试的原因。

$|\alpha|\gtrsim R^2/L\gg R^{1+\zeta}$，所以 $\alpha>0$、$\gamma<0$。用固定光滑二幂分割令 $-\gamma\asymp G,\ 0<G\le 2L$，记该段为 $\Delta T_G$，令 $Q=R^2/G$。中间槽在 $a\asymp Q$。按[半阶保图][half]，在该带有
$$
       \|\mathbf1_{a\asymp Q} H_g^{(*)}P\|
            \le C(1+L)^m \min(1,\sqrt G).
                                                                    \tag{2}
$$
确实在正 $b$ 纤维对 $H_g^{(*)}$ 乘 $\sqrt a$，至多付 $C(1+L)^m(\sqrt{R^{1+\zeta}}+K)$，另一端除以 $\sqrt Q$。$G\ge1$ 时直接用 $H_g$ 保 $b$ 且范数至多 $L$。下文所报 $\Delta T_G P$ 均投影到上述中间槽，$m$ 可更换。

## 极小的纵向转移

按[异带任意转移 (7)][negative]，
$$
                  \|\Delta T_G P\|\le C(1+L)^m Q^{\delta/2}.        \tag{3}
$$
其使用不需任何 $G^{-1}$ 的额外费用。先对固定 $b\le L$ 两槽取纵频为一的光滑窗，在 $[-L,L]$ 为一，支撑在 $[-2L,2L]$，只付 $L$ 的多项式。两端 $a$ 取相隔的带，$a_{\rm in}\ll Q$。用该稿 (7) 的共轭版本，横窗在换元后的积分中只取二次范数，故相位 $e^{-iKy}$ 不增加费用。所余转移乘子在 $\alpha/Q,\gamma/G$ 上是一枚固定紧支光滑窗，具体为 $\chi_*(-2(\alpha/Q)(\gamma/G))$ 乘二幂分割及固定常数，其中 $\chi_*(d)=\chi(d+c^2)$。因此反变换一次范数有共同上盖。把两能带间的块按这个核平均平移共轭，范数只多固定因子。高端 $a\asymp Q$ 只需有限个二幂带。投影到 $k$ 带不增加代价。证得 (3)。

用 (2) 后，在 $G\le R^{-4/5}$ 的总费用为
$$
    C(1+L)^m R^\delta
                 \sum_{G\le R^{-4/5}} G^{(1-\delta)/2}
       \le C'(1+L)^m R^{\delta-(2/5)(1-\delta)} .
                                                                    \tag{4}
$$
因 $\delta<1/4$，指数小于 $-1/20$。

## 其余的纵向转移

在 $R^{-4/5}<G\le 2L$ 上，改用不等长的法向与纵向单位，
$$
 (u',v',y')=(Q u,Gv,Ry),\qquad
 (a',b',k')=(a/Q,b/G,k/R).
$$
这是换至长度 $1/R$ 的实际归一切线加纵轴推进，磁场点只付一次 $g_X(1/R)$。$a'$ 转移在正紧段，$b'$ 转移在负紧段，$\kappa/R$ 可乘一份固定的紧支光滑截断。可先在有限转移矩形检验插入此截断，再把所需的输出投影保留至取范数前。故该块来自
$$
    \frac{g_X(1/R)}{R}
              \int_{RI_f} f(x/R)e^{-icx} B(x)\,dx,                  \tag{5}
$$
其中 $I_f$ 是 $f$ 的支撑盒。$B(x)$ 是在新单位中的一枚共同 Schwartz 磁窗的横向平移，频率测试取上一节的固定乘子乘横频截断。$h=\delta_0$ 不加任何纵频因子。对普通光滑 $h$，$\widehat h_+(G\gamma')$ 各固定阶费用最多为 $1+L$ 的多项式。式 (5) 是[相反调制 (8)][beat]的另一种缩放，特别是横向尺度取 $R^{-1}$，不是 $Q^{-1/2}$。

令 $D'=b'+c_1 a'$，$c_1>0$ 充分小且固定。$B(x)$ 将 $D'$ 至少降低固定常数，$B(x)^*$ 消灭原输入，因为原输入的 $a'\le G R^{-1+\zeta}=o(1)$。输入 $D'\le C(1+L/G)$。对其中单位向量 $\xi$ 用[面能量稿 (5)](energy.md)，有
$$
         \int\|B(x)\xi\|^2 dx
                          \le C(1+L)^m(1+L/G)^{1+2\beta/3}.
$$
$\|(5)\xi\|^2$ 中的近区 $|x-x'|\le R^{2\eta}$，用上述积分及 Young 不等式，积分核额外付 $C R^{2\eta}$。远区用 $B(x)^*\xi=0$，内积只剩交换子。由同一面能量稿 (5) 的证明，模至多为
$C_n(1+L)^{m_n}(1+L/G)^{2\beta/3}(1+|x-x'|)^{-n}$。故取 $n>1+1/(2\eta)$，支付支撑长 $O(R)$ 后仍不超过近区上盖。取平方根得到
$$
     \|\Delta T_G P\|
          \le C_\eta(1+L)^m R^{-1+\eta}g_X(1/R)
                         \max(1,G^{-1/2-\beta/3}).                  \tag{6}
$$
这个估计没有使用 $B^*$ 消灭整个探测器归纳中的较低带，只在取 (5) 自身平方的远区使用。

乘 (2) 并对 $G$ 求和，在 $G\ge1$ 的有限对数损失并入 $1+L$ 的幂，小于一的段由首端支付。所得代价至多
$$
       C_\eta(1+L)^m R^{\beta-1+(4/5)\beta/3+\eta}.
$$
指数不超过 $-1/20+\eta$。合并 (4) 得 (1)。较小的 $R$ 用[倾楔稿][tilt]的粗图上盖。要用普通能量图时，例如固定 $\zeta=1/2$，先对两槽普通能量上限的较大者 $L\le R^{1/4}$ 用 (1)，其余段以任意增高的图阶吸收粗图上盖的 $R$ 固定幂即可。按纵向平移，取任意固定纵坐标的点质量时上盖不变。

[beat]: ../../20261211-conformal-locality/light/beat.md
[half]: ../../20261211-conformal-locality/light/gap.md
[tilt]: ../../20261211-conformal-locality/light/tilted.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
