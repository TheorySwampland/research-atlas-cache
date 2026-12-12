# 去掉 Laplace 波的正则因子

本端 ising-c4-07，Lacia。采用[竖直线 (1)–(7)](vertical.md)、[实参数延拓 (1)–(3)](laplace.md)、05 [位置截断强极限 (1)](../../20261211-ising-c4-05/boost/strong.md)、[单侧粗界 (3)](../../20261211-ising-c4-05/energy/packet.md)和 t16w [磁质量图 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)及全部候选前提。以下不在质量变量留正则因子，也不用热时平均。只对正实热时取极限。

## 紧外窗

仍用 $a,b,k,\epsilon,U_\epsilon,\mathcal Q$ 和 $Q_\epsilon^\ell$ 的规范。$H\in C_c^\infty((0,\infty)\times\mathbb R)$。对任意固定 $s>0$，可取下列任一磁波
$$
       \psi=H(b,k)e^{-s a},\qquad
       \psi=H(b,k)e^{-s m^2},\qquad m^2=2ab-k^2 .
$$
也允许分别乘 $a$ 的任意固定次幂。则
$$
 \boxed{\qquad
        \lim_{\epsilon\downarrow0} Q_\epsilon^x[\psi]=0,\qquad
        \lim_{\epsilon\downarrow0} Q_\epsilon^y[\psi]=\mathcal Q[\psi].
        \qquad}                                                     \tag{1}
$$
上盖对全部实际切线、$0<\epsilon\le1$、$s$ 在任意正紧段上一致，$H$ 只需固定支撑和有限阶共同半范数。收敛在每条实际切线内取。第一类和第二类的 $H(b,k)$ 可以换成 $H(b-\epsilon^2 a,k)$，仍读同一个极限。任意固定有限组允许极化。

## 一枚特殊纵窗

先用[竖直线 (1)](vertical.md)，记 $h(b)=e^{-b^\gamma-b^{-\gamma}}$，$0<\gamma<1/2$。对 $c>0$ 固定，$n$ 充分大，
$$
 \boxed{\quad
   h(b)h_0(k)e^{-s a}
     =\frac{(n-1)!}{2\pi s^{n-1}}\int_\mathbb R
                   e^{(c+iT)s}\psi_{c+iT}\,dT .
       \quad}                                                       \tag{2}
$$
这是 $s^{n-1}e^{-(a+c)s}\mathbf1_{s>0}$ 的 Fourier 反演。按该稿 (1) 任取 $B>4$ 并固定 $n\ge n_0(B)$，右侧在两个位置根图中绝对收敛。普通能量图所需的竖线幂衰减直接用 $(a+c)^2+T^2$，外窗在 $b=0,\infty$ 任意次消失。每个固定 $\epsilon$ 用位置闭性即可在图内识别 (2)。对光面图也可用磁窗长度连续性，或将竖线稿的极限上盖用于各光面波后再取闭图。两槽同时用 (2)，由该稿的混合极限和可积支配即得 (1)。任意固定次 $s$ 微分只另需将 $B,n$ 一开始取得充分大，得带 $a$ 固定次幂的结论和对应的图连续性。$\epsilon$ 改变时一般的 $s$ 复邻域上盖未在此使用。

## 纵窗截断

取实或复 $\chi\in C_c^\infty(0,\infty)$。在 $h h_0 e^{-s a}$ 这份波上乘 $M_\epsilon=\chi(b-\epsilon^2a)$。推进前为 $\chi(\sqrt2\epsilon P)$，只作用在水平纵向动量。已有 (1) 及 05 位置截断极限，故未乘 $M_\epsilon$ 时，纵横位置的二阶矩尾沿 $\epsilon\downarrow0$ 一致消失。横位置乘法与 $M_\epsilon$ 对易，因而横位置的大值尾在乘后仍消失。纵位置导数多出 $O(\epsilon)$ 乘能量根图的缩放范数，故该矩仍趋零。对任一固定有界连续位置权，将 $M_\epsilon$ 在 $b+\epsilon^2 a$ 的根图中换为 $\chi(b)$，强误差趋零。用 05 有界位置极限及上面的尾，即证
$$
       Q^y_\epsilon[M_\epsilon\psi]\longrightarrow
              \mathcal Q[\chi(b)\psi],\qquad
       Q^x_\epsilon[M_\epsilon\psi]\longrightarrow0 .                \tag{3}
$$

在固定支撑上，$H_1(b)/h(b)$ 光滑，$H_1\in C_c^\infty(0,\infty)$。在 (3) 取这份商为 $\chi$，可将波中 $h(b)$ 换成 $h(b-\epsilon^2 a)$ 或将乘子 $\chi(b-\epsilon^2a)$ 换成 $\chi(b)$。两种替换在位置根图中都只付 $O(\epsilon)$。理由是差在物理壳提出 $\epsilon^2$ 后为共同 Schwartz 测试波，使用 05 单侧粗界。具体做普通延拓时把 $a$ 在 $-1$ 以下切掉，$h$ 在负轴延为零；支撑上 $b$ 至多 $C+\epsilon^2 |a|$，用 $e^{-s a}$ 及差商吸收所有多项式。由此得 (1) 的第一类在可分离外窗 $H_1(b)h_0(k)$ 上成立。取稍大支撑的两份平顶窗乘 Fourier 级数，所需有限阶半范数只随整数频率按多项式增长，故推广到全部 $H$。上述普通延拓的 $O(\epsilon)$ 也适用于整体的 $H(b-\epsilon^2a,k)$。

## 真实质量 Gaussian

在固定 $b,k$ 紧段写
$$
           H(b,k)e^{-s m^2}=H(b,k)e^{s k^2} e^{-2s b a}.
$$
取一枚标量 $l$ 变量的光滑平顶窗 $\omega(l)$，支在正紧段，在所用 $b$ 段上为一。对 $\omega(l)e^{-2s l a}$ 作 $l$ 的 Fourier 级数，再令 $l=b$。级数在两份位置根图中一致可和。具体对第 $j$ 项先保留 $e^{i c j b} H(b,k)e^{s k^2}$ 的外窗，$c>0$ 为周期参数。前节所需半范数代价至多 $C(1+|j|)^D$，$D$ 只取决于固定的外窗图估计。为避免对 $l$ 分部时增加外窗所需的阶数，此处把 $l$ 导数带来的 $a^m$ 全部放在 (2) 内部处理。对一枚特殊纵窗 $h$，外部乘子 $\chi(b-\epsilon^2a)$ 的根图上盖只需 $\chi,\chi'$，其余 $h_0$ 在固定 $k$ 紧段。换回 $\chi(b)$ 的粗界只用 05 给定的固定半范数阶数，不因乘 $a^m$ 而改变落在 $\chi$ 上的导数阶数。对不可分的 $H$，亦可先对 $H(b,k)e^{s k^2}$ 作固定的两变量 Fourier 展开，再把 $j$ 加到纵频上。这样 $D$ 不依赖分部次数。取超过 $D+2$ 阶 $l$ 导数，用 (2) 对相应次数及紧时间段的统一上盖，即得所称可和性。逐个固定时间的混合配对可先在有限和中取极限，再对 $l$ 积分。普通范数及光面图识别同一极限。

最后若把质量 Gaussian 的 $H(b,k)$ 换成 $H(b-\epsilon^2a,k)$，在 $a\ge0$ 且差商不为零处，$b$ 有正下盖且 $b\le C+\epsilon^2 a$，故 $e^{-s m^2}=e^{-s(2ab-k^2)}$ 仍给 $a$ 的共同快降。以普通 Schwartz 延拓和粗界完成证明。有限组混合时，(3) 中可用两槽各自的尾和 Cauchy，故不要求两份外窗或热参数相同。

这里保留正热时，不包含纯相位窗。下一步在真正的虚位移点上去掉外窗时，还需另外支付低纵向动量与横动量尾。
