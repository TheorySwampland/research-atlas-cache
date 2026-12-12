# 固定测试的角变化平方至少为一次阶

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的一枚实际磁切线，在增广网上采用[公共倍数](multiple.md)、[真荷两侧的光滑向量](cut.md)、[角变化](variation.md)及其候选前提。以下的测试取自真实低光荷空间。和[主端双端反解 (3)–(7)](../dilation.md)一样在半轴作 Fourier 运算，但这里只反演有限谱段上的一份标量 Volterra 积分。

## 一枚和两枚测试

令 $n$ 为基准方向，$Q=Q_n$，$Q_\theta=U_\theta Q U_\theta^*$，$U_\theta$ 为转角 $\theta$ 的空间旋转。用上半面变量 $w$、实边 $L^2(dw)$ 和物理 Hilbert 空间值的上 Hardy 空间 $\mathscr H$。设 $d>0$，$P_\theta$ 投到
$$
     e^{idw Q_\theta}\mathscr H
                \ \cap\ e^{-idQ_{-\theta}/w}\mathscr H .
$$
$P_0$ 投到共向乘子的像。以下下盖还适用于 $\theta\ne0$ 时将两项系数各自加大，因交相应缩小。尤其适用于[横向大推进](../strip.md#共向极限) 的 $d=1/4$，实际系数为 $(1+R^{-2})/4$，$\theta=2\arctan(1/R)$。

取标量函数 $k\in\mathscr H_{\rm scalar}$，其酉 Fourier 变换是 $\sqrt2 e^{-s}\mathbf1_{s>0}$。令 $P_+$ 为到单份 $e^{idwQ}\mathscr H$ 的投影，$\mathcal I f(w)=w^{-1}f(-1/w)$ 是酉。对 $0<a<L$，取非零 Lorentz 群光滑 $h$，$Q$ 谱支在 $[a,L]$。令
$$
 \begin{aligned}
   g(h)&=P_+(k h)=k(w)e^{idw Q}e^{-dQ}h,\\
   f(h)&=e^{-idL/w}g(h),\\
   V&=U\left(\begin{pmatrix}1&-1\\0&1\end{pmatrix}\right).
 \end{aligned}                                                       \tag{1}
$$
实矩阵为[复群稿](multiple.md#复方向曲线)的二重覆盖坐标，$V$ 是固定轴的零旋转，保持 $Q$。因此 $f(Vh),\mathcal I f(h)$ 都在 $P_0\mathscr H$。确实从 $f(h)$ 提出 $e^{-idQ/w}$ 后留下 $e^{-id(L-Q)/w}$，在所用谱段上为解析收缩。

对所有充分小的 $\theta>0$，有

$$
 \boxed{\qquad
     \|(1-P_\theta) f(Vh)\|^2+
        \|(1-P_\theta)\mathcal I f(h)\|^2\ \ge\ c_{h,d,L}\,\theta .
       \qquad}                                                      \tag{2}
$$

若用真实横反射，还能让两项相等。于是存在一枚固定 $f_*\in P_0\mathscr H$，使
$\langle f_*,(P_0-P_\theta)f_*\rangle\ge c\theta$。
这与[角变化稿 (1)](variation.md#结论) 的稠密族上任意阶消去并存。即使只要求在所有固定向量上有界的二阶平方差商，也不可能成立。

说明非零输入存在。按[真荷门槛的低侧 (3)](cut.md#上半面和下半面的局域表示)，可在 $Q<L$ 上选取稠密群光滑向量。可使它们同时为 Poincaré 群光滑，在局域卷积时也加入小实平移即可。证明中推进伴随作用在平移 Lie 代数上仍只花 $1,H,H^{-1}$，故各阶域的同一计算适用。写 $b$ 为正光向动量，$Y$ 为横位置，$G=bY$，则 $Q=b(Y^2+\Lambda^2)$。再乘两份紧支在非零段的光滑函数 $\chi(b)\chi_1(G)$，保持 $Q<L$，同时 $Q\ge G^2/b$ 给正下界。$b,G$ 强对易，与 $Q$ 强对易，分别是平移和零旋转生成元，故光滑谱窗以 Schwartz 核群积分表示，群伴随矩阵多项式增长，保持群光滑性。由 $b,Y$ 的连续谱及任一非零单磁波所在的光向表示，可使这样的向量非零。这里 $a,L$ 只须选一对合适的常数。

## 单侧有限谱反演

以 $s$ 表实边的 Fourier 变量，令
$$
       F_\phi(s)=\mathbf1_{\{dQ_\phi\le s\}},\qquad
       F(s)=F_0(s).
$$
在 $(s,Q_\phi)$ 联合谱中，乘子 $e^{idw Q_\phi}$ 的像是 $F_\phi(s)$ 的像，等号边在乘积测度下无影响。因此 $\widehat g(h)(s)=\sqrt2 e^{-s}F(s)h$ 于 $s>0$。取任意 $T>0$，则
$$
 \begin{aligned}
   \left(\int_0^T\|
      (F_\theta(T)-F_\theta(s))F(s)v\|^2ds\right)^{1/2}
       &\le C_{T,d,L}\|(1-P_\theta) f(v)\|,\\
   \left(\int_0^T\|
      (F_{-\theta}(T)-F_{-\theta}(s))F(s)v\|^2ds\right)^{1/2}
       &\le C_{T,d,L}\|(1-P_\theta)\mathcal I f(v)\|.
 \end{aligned}                                                       \tag{3}
$$

证明第一式。在 Fourier 半轴上，标量乘子 $e^{-idL/w}$ 为恒等加因果卷积，其卷积核在 $t>0$ 为
$$
                 \sum_{j=1}^\infty
                   \frac{(-dL)^j t^{j-1}}{j!(j-1)!}.
$$
取 $w=iz$ 后用 Laplace 变换即得。它在每个 $0<s<T'$，$T'\le T$ 上的反演都是将 $-dL$ 换为 $dL$，算子范数至多
$\sum_{j\ge0}(dLT)^j/(j!)^2$。因为因果性，反演不需要区间右端以后的数据。在 $dQ_\theta\le T$ 的每个谱纤维上，用 $T'=dQ_\theta$。在这个区间内 $f(v)$ 的 Fourier 变换正是投到第一份单侧像的正交补后的值。反演并在 $[0,T]$ 去掉 $\sqrt2 e^{-s}$ 给第一式。第二式先作 $\mathcal I$ 再用另一单侧。这里没有在 $Q_\theta$ 无上界时使用统一逆。

## 同时保持两轴的实群元

关键是选择会按相反倍率搬运两个门槛的 Lorentz 元。令
$$
 \begin{gathered}
    m=e^{-\theta/2},\qquad \mu=m^2=e^{-\theta},\\
    V_\theta=U\left(\begin{pmatrix}
           e^{\theta/4}&(e^{-\theta/4}-e^{\theta/4})\cot(\theta/2)\\
           0&e^{-\theta/4}
        \end{pmatrix}\right).
 \end{gathered}
$$
该矩阵保持 $(1,0)^t$ 和 $(\cos(\theta/2),\sin(\theta/2))^t$ 两条直线，特征值分别为 $e^{\theta/4}$、$e^{-\theta/4}$。由推进齐次性及同轴零旋转保持 $Q$，得到
$$
       V_\theta^*Q V_\theta=mQ,\qquad
       V_\theta^*Q_\theta V_\theta=m^{-1}Q_\theta,\qquad
       \|V_\theta h-Vh\|=O_h(\theta).
                                                                    \tag{4}
$$
最后一式用矩阵在零处有可去奇点和 $h$ 群光滑。这里的倍率取自真实光荷的 Lorentz 协变。尤其不能把有限角度的 $Q,Q_\theta$ 当作同一算子。

固定 $0<s_0<da/3$、$S>2dL$，下文二次范数取在 $I=[s_0,S]$ 上，用 $ds/s$。写
$$
        D_+=\|(1-P_\theta) f(Vh)\|,\qquad
        D_-=\|(1-P_\theta)\mathcal I f(h)\| .
$$
则在 $I$ 上，
$$
 \boxed{\begin{aligned}
       \|(F_\theta(S)-F_\theta(\mu s))F(s)h\|_2
                       &\le C (D_++\theta),\\
       \|(F(2S)-F(s))F_\theta(s)h\|_2
                       &\le C (D_-+\theta).
 \end{aligned}}                                                     \tag{5}
$$

在 (3) 第一行取 $T=2S$，$v=V_\theta h$，右侧由 (4) 可将 $v$ 换为 $Vh$，误差 $O_h(\theta)$。左侧以 $V_\theta^*$ 搬回并将原变量取为 $m s$，上端 $F_\theta(2m S)$ 可缩到 $F_\theta(S)$，因 $m>1/2$。下端恰为 $F_\theta(\mu s)$，右因子是 $F(s)$。第二行在 (3) 取 $v=h,T=2S$，左侧以 $U_\theta$ 搬回，两谱投影方向从 $-\theta,0$ 变成 $0,\theta$。将 $U_\theta h$ 换回 $h$ 只付 $O_h(\theta)$。固定段上两种测度等价。

## 两次错开同一门槛

令 $L_\theta(s)=F_\theta(s)-F_\theta(\mu s)$，则
$$
      J_\theta=\int_{s_0}^S
               \langle h,L_\theta(s)h\rangle\frac{ds}{s}
                   =\theta\|h\|^2+o_h(\theta).
                                                                    \tag{6}
$$
确实整段的差只剩上端 $[\mu S,S]$ 减下端 $[\mu s_0,s_0]$ 的两项。前者对 $h$ 一致趋于恒等，后者一致趋零，由谱间隙及 $U_{-\theta}h\to h$ 即可。

把 (6) 第一槽拆成 $F(s)h$ 和 $(1-F(s))h$。第一项的绝对值至多
$$
        \|L_\theta(s)F(s)h\|_2\|L_\theta(s)h\|_2
                 \le C(D_++\theta)\sqrt{J_\theta}.
$$
第二项先把第二槽的 $L_\theta$ 展开，再对减去的那一项取 $r=\mu s$。两次出现 $F_\theta$，一正一负，得到
$$
 \begin{aligned}
    &\int_{s_0}^S
       \langle (F(s/\mu)-F(s))h,F_\theta(s)h\rangle\frac{ds}{s}\\
    &\qquad+\int_{\mu S}^{S}
       \langle (1-F(s/\mu))h,F_\theta(s)h\rangle\frac{ds}{s}
       -\int_{\mu s_0}^{s_0}
       \langle (1-F(s/\mu))h,F_\theta(s)h\rangle\frac{ds}{s}.
 \end{aligned}
$$
上端严格为零，下端为 $o_h(\theta)$，由 $F_\theta(s)h\to0$ 的一致性。中间主积分中 $F(s/\mu)-F(s)\le F(2S)-F(s)$，第一槽的二次范数至多 $\sqrt\theta\,\|h\|$，按 $Q$ 谱逐层积分即可。用 (5) 第二行，得主积分绝对值至多 $C\sqrt\theta(D_-+\theta)$。因此
$$
          \theta\|h\|^2+o_h(\theta)
              \le C\sqrt\theta(D_++D_-+\theta).
$$
这给 (2)。上述第二次换元不能省略。只由一次低侧到高侧的代价，不能直接用有限谱段上未证的光滑稠密性来消去反向交叉项。

## 横反射和生成元

记 $\mathcal T$ 为横坐标反射的酉实现。它保持 $Q$，交换 $Q_{\pm\theta}$，并满足 $\mathcal T V\mathcal T=V^{-1}$。因此 $V^{-1}\mathcal T$ 是保持 $Q$ 的酉对合，保留 Lorentz 光滑性。取上述某枚非零 $h$ 在此对合下的非零正或负分量，即得 $\mathcal T h=\pm Vh$。当两系数都等于 $d$ 时，$\mathcal I\mathcal T$ 保持 $P_\theta\mathscr H$，且 $\mathcal T f(h)=\pm f(Vh)$。故 (2) 的两项相等，任取一项即为所求单向量的下盖。若系数只知各自至少 $d$，用交的包含保留下盖即可。

(4) 给出逼近两轴时一种无需无界乘积的混合导数。记 $U_\theta=e^{i\theta J}$。对任意有界可微实函数 $F$，若 $xF'(x)$ 在正轴有界，则对 Lorentz 光滑输入的弱导数有
$$
      V^*\,i[J,F(Q)]\,V-i[J,F(Q)]
                         = Q F'(Q).                                \tag{7}
$$
确实由 (4)，
$$
   V_\theta^*(F(Q_\theta)-F(Q))V_\theta
                     =F(m^{-1}Q_\theta)-F(mQ).
$$
两边扣去 $F(Q_\theta)-F(Q)$ 再除 $\theta$。左边使用有界 $F(Q)$ 的旋转型导数，$V_\theta$ 所引入的两份输入导数因中间差在零角为零而取消。右边倍率导数由 $xF'(x)$ 的有界性和谱支配收敛给出，其中两项各付一半。式 (6) 是相同倍率在锐截断上的整段读法。这里没有把 (7) 写成两份无界光荷乘积的交换子，也未声称由 (2) 得到磁波包本身的误差下盖。

**自核。** 只核验了实双覆盖矩阵的两倍率、紧谱 Volterra 逆、两次门槛换元、下端误差和横反射的方向。
