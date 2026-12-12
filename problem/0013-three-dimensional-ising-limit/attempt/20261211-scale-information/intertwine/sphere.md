# 使整张动量球面附近的互谱趋于一

ising-c4-04，Lacia。沿用[频点稿](anchor.md)、[精度幂界](rate.md)与[厚板校正 (1)](panel.md)所列的候选前提。$X,Y$ 是任意两条方差一实际切线，单位与[共同强实现](realize.md)相同。以下给两层真实磁场的一份平移不变耦合。没有假设两条切线已有尺度律。

## 结论

对几乎每个 $l>0$，存在同一份平移及旋转不变的耦合，归一化互谱 $r$ 实值且
$$
 \boxed{\qquad
    \operatorname*{ess\,sup}_{\big||p|-l\big|<\epsilon}
                     (1-r(p))\le C_{X,Y,l}\,\epsilon^{1/7},
                        \qquad 0<\epsilon<\epsilon_0 .
       \qquad}                                                       \tag{1}
$$
按[频点稿 (1)](anchor.md)的约定，$r$ 以两份原场二点谱的几何平均归一化。与有限枚频点的构造相比，这里能同时处理整个球面的所有方向。$\epsilon$ 的选择不改变耦合。还可对每对切线选 $l\in[5/4,7/4]$，使 $C_{X,Y,l},\epsilon_0$ 在全体切线对上共同适用。

## 构造

取满足[小精度 (5)](mix.md)的共同半径 $l$，各层用[频点稿 (2)](anchor.md)的时钟
$$
          s=1-\widehat B_{Z,t}(l)/k_Z(l),\qquad
          t=t_Z(s),\quad v_Z(s)=t'_Z(s),\quad 0<s<1 ,
$$
此处径向函数也直接用半径记。写
$$
  d_Z^2=\frac{v_Z}{k_Z(l)t_Z^2},\qquad
  H_Z(s,z,p)=\sqrt{v_Z/k_Z(l)}
                    \int C^Z_{t_Z}(z,w)e^{ip\cdot w}\,dw .
$$
于是 $E|H_Z(s,z,p)|^2=1$ 于 $|p|=l$，如[频点稿](anchor.md)所证。取固定
$0<\delta<2-3/p_-$，$p_-=3-2b>3/2$ 沿用[偶混合稿](mix.md)的滑动幂，令
$$
                  G(s)=\sum_Z d_Z(s)^{2+\delta}(1+r_{t_Z(s)})^3.
$$

先取 $N\in\mathbb N$、$R>0$，用[厚板校正稿](panel.md)的分割，大块长 $2^N$、横截面边长 $R$。以一个大块内的均匀偏移平移整个分割，作为独立的初始资料。把 $(0,1)$ 分为长度至多 $1/N$ 的有限时段。第一段与最后一段取独立布朗噪声，其余时段在左端 $s_*$ 按两层当前的 $H_Z(s_*,\cdot,p)$ 在每个大块取[厚板校正 (1)](panel.md)中的 $T_D$，直和为 $T$。给定全部过去，在这一段中用一份新的白噪声布朗增量 $dW$，对两层测试分别使用
$$
                     dW_X(f)=dW(f),\qquad dW_Y(g)=dW(Tg).
$$
在各层应用[共同强实现](realize.md)的本层时间换元。由于 $T$ 正交，各层布朗运动在共同过滤中仍是白噪声驱动，各自与初始网格独立。构造所需的算子按输入可测。每层在每一个时段左端的场和后验都保持本层原律。空间平移时各块的原点同步移走，各列以当前子块中心定相位，构造随平移交换。按时段归纳得到终端场对的平移不变性。

先对每个 $N$ 取 $R\to\infty$ 的任一联合弱极限，再取 $N\to\infty$ 的任一联合弱极限。两边际固定确保紧性。记最后这一份的归一互谱为 $r_0$，尚不施加旋转。下面在全部方向上估计其平均亏损。

## 从块内平面波到终端谱

对固定 $N,R$，该耦合的终端二次损失乘子记为
$$
       D_{N,R}(p)=x+y-2\sqrt{xy}\Re r_{N,R}(p),
             \qquad x=\frac{k_X(p)}{k_X(l)},\quad
                    y=\frac{k_Y(p)}{k_Y(l)} .
$$
取定 $0<c<e<1$，在 $p$ 的固定正紧环带上讨论。当 $N$ 足够大，覆盖 $[c,e]$ 的时段均使用正交校正。首段与尾段的费用合计至多
$$
       B_{c,e}(p)=2\sum_Z
      \frac{k_Z(p)-\widehat B_{Z,t_Z(c)}(p)+\widehat B_{Z,t_Z(e)}(p)}
                                                      {k_Z(l)} .    \tag{2}
$$
这是两层自身鞅增量的方差之和乘二。

中间段对每个时段左端 $s_*$ 记
$$
   F_{s_*}(p)=\frac1{|D|} E\|H_X(s_*,\cdot,p)
                            -T_D H_Y(s_*,\cdot,p)\|_{L^2(D)}^2 .
$$
可先固定网格取任意大块，再求条件期望。按整块平移等变，各大块的条件均值相同。按初始偏移平移全部输入时，使用的 $H_Z$ 只多一个共同相位，因此该均值也不依赖偏移。于是几乎每个 $p$ 满足
$$
        D_{N,R}(p)\le B_{c,e}(p)+
                     2\int_c^e F_{s_*}(p)\,ds+o_N(1) .             \tag{3}
$$
$o_N(1)$ 对 $R$ 和该频环一致，$s_*$ 是 $s$ 所在时段的左端。

为说明 (3)，在 Lebesgue 点 $p$ 上，用 $f(z)=e^{ip\cdot z}\phi_M(z)$，$\phi_M(z)=M^{-3/2}\phi(z/M)$，$\phi$ 为 Fourier 紧支的 Schwartz 窗且 $\|\phi\|_2=1$。先固定 $N,R$ 令 $M\to\infty$，终端的 $E|X(f)/\sqrt{k_X(l)}-Y(f)/\sqrt{k_Y(l)}|^2$ 正好收敛至所记乘子。按[频点稿 (3)–(4)](anchor.md)，在正紧时间段内可把每一层的随机积分系数换成 $\phi_M H_Z(s,\cdot,p)$，再把 $\phi_M$ 换成大块平均。因 $N,R$ 固定，这两项二次费用都趋零。再以 $s_*$ 代替 $s$，费用在 $N\to\infty$ 后趋零。此时只用[单行稿 (4)](row.md)的二次连续性及位移矩给的动量连续性，按单层边际在紧区间一致。每块上的 $\phi_M$ 平均值可在 $T_D$ 外提出，按平方和不超过 $|D|^{-1}$ 求和，得到 (3)。每个替换的误差都能按两份单层二次范数支付。先送 $M$ 再送 $R$ 的顺序避免把横向单一格距的 Fourier 列直接当作连续谱值。

## 分成角带

以下取 $0<\epsilon<\epsilon_0$，$|h-l|<\epsilon$，以 $\omega\in S^2$ 表方向。对 $\tau=2^{-j}$，$j\ge1$，记
$$
                 E_\tau=\{\omega:\tau<|\omega_1|\le2\tau\}.
$$
只考察 $\tau\ge\epsilon^{1/7}$。在 $p=h\omega$、$\omega\in E_\tau$ 时，横向投影 $q=h(\omega_2,\omega_3)$ 所成的 $J$ 可取稍大的 $J'$，符合[厚板校正 (1)](panel.md)的条件且
$$
         |\sqrt{h^2-|q|^2}-\sqrt{l^2-|q|^2}|
                                       \le C\epsilon/\tau .
$$
因 $\epsilon=o(\tau^2)$，$J$ 的闭包与两圆周都有正距。由 $dq=h^2|\omega_1|d\omega$ 且两个符号计入，得到
$$
     \limsup_{R\to\infty}\int_{E_\tau}F_{s_*}(h\omega)\,d\omega
        \le C_\delta \tau^{-1} G(s_*)\,(\epsilon/\tau+2^{-N}).
                                                                    \tag{4}
$$
在紧时间与动量段，$F_{s_*}$ 按单层二次矩一致有界。故可在 (3) 先对 $E_\tau$ 积分，并对 $h$ 乘任一非负有界权积分，再用 (4) 取极限。

说明极限的两处细节。第一，在两层固定边际下，联合弱收敛使 $D_{N,R}$ 按紧环上任意一次可积权收敛。先对光滑频率窗的平方用二次矩收敛，再据乘子一致有界逼近即可。第二，$r_t$ 的选解不必随 $t$ 连续。可把 $G$ 中的 $1+r_t$ 直接上盖为 $C(1+t^{-1/p_-})$，记结果为 $\overline G$，它在固定正紧时间段连续，左端 Riemann 和可取极限。于是依次令 $R\to\infty,\ N\to\infty$，因 $x,y$ 有统一正下界，$x+y-2\sqrt{xy}\Re r_0\ge2\sqrt{xy}(1-\Re r_0)$，对几乎每个上述 $h$ 有
$$
   \int_{E_\tau} (1-\Re r_0(h\omega))\,d\omega
       \le C \tau B_{c,e}(h)+
                    C_\delta \epsilon\tau^{-2}\int_c^e\overline G(s)\,ds .
                                                                    \tag{5}
$$
此处 $B_{c,e}$ 径向，任意有界非负 $h$ 权允许得到几乎处处的上盖。

## 两端与幂次

对白报告精度截止 $0<t_0<1$，取
$$
      c=\max_Z\big(1-\widehat B_{Z,t_0}(l)/k_Z(l)\big)
                                             \le C t_0^{1/2}.
$$
两层 $t_Z(c)\ge t_0$。由[频点幂界 (3)](rate.md)，
$$
        \limsup_{e\uparrow1} B_{c,e}(h)
                 \le C(t_0^{1/2}+\epsilon t_0^{-1-1/p_-}).
$$
另有 $d_Z\lesssim1+1/t_Z$。事实上 $d_Z^{-1}$ 是 $t_Z$ 乘未放大的单行 Fourier 变换的二次范数，至少为 $t_Z\widehat B_{Z,t_Z}(l)$。精度至多一时用 $\widehat B_{Z,1}(l)$ 的正下界，精度至少一时用[逆后验谱 (7) 及其后](../fisher/precision.md#每个有限动量的严格方差)换单位，$l r_{t_Z}$ 有界，故 $t_Z\widehat B_{Z,t_Z}(l)$ 有共同正下界。由 $d_Z^2ds=dt_Z/(k_Z(l)t_Z^2)$，
$$
   \int_c^1\overline G(s)\,ds
        \le C_\delta\int_{t_0}^\infty
               t^{-2}(1+t^{-1})^\delta(1+t^{-1/p_-})^3\,dt
        \le C_\delta t_0^{-3} ,
$$
最后用 $\delta+3/p_-<2$。将这些代入 (5)，沿可数列令 $e\uparrow1$，得
$$
 \begin{split}
      \int_{E_\tau}(1-\Re r_0(h\omega))\,d\omega
         &\le C\big(\tau t_0^{1/2}
                             +\epsilon \tau^{-2}t_0^{-3}\big)\\
         &\le C\epsilon^{1/7}\tau^{4/7},
                   \qquad t_0=(\epsilon/\tau^3)^{2/7}.             \tag{6}
 \end{split}
$$
由于 $\tau\ge\epsilon^{1/7}$，选取的 $t_0$ 一致趋零。对这些二幂角带求和，剩余角带的总面积至多 $C\epsilon^{1/7}$，用亏损至多二即可。最后对终端联合场施加同一独立均匀旋转。边际有旋转不变性，互谱变为原互谱的球平均，按实场的共轭对称性为实数。由 (6) 得所需结论，先对二幂 $\epsilon$ 取共同满测集，再补到全部 $\epsilon$。

若 $l$ 按[体积稿首节](volume.md#选取一致的频点)选取，则小精度上盖、二点谱及其局部光滑上盖均对全部切线一致。其余估计只用共同的正紧半径区间、固定指数和单层统一矩。时间网格对每一对切线单独送极限，不要求时间连续模一致。因此 (1) 可用共同常数。

这里得到的是趋向球面时的互谱饱和。在给定正厚度的球壳上仍只有非零误差上盖。
