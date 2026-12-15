# 给圆头条的两片远弧各加一枚圆盘

沿用[两翼的四熵式 (1)–(4)](wing.md)。将[直边首矩 (1)–(6)](../../20261214-fixed-point-subtraction/work/pivot.md)的两根变分放在带附加参数的图上。这里用到[两处二次接触 (AA)–(AC)](arc.md)的原格局部切断证明，下面给出新图的对应运动。一切传递至未扰动格的结论只涉及熵与单根量。

## 圆弧接在什么地方

取 $0<\sigma<10^{-2}$，
$$
      0<u<\tau=\Lambda/100,\qquad 0<\Lambda<10^{-3}\sigma^2,
         \qquad l=ur,\qquad r=e^t .
$$
$\tau$ 是外翼的斜率参数，$l$ 是原格直长。上直边从 $(-l,r)$ 至 $(0,r)$。右盘心在原点，左盘心在 $(-l,0)$，左右对称。只先说右半边。对 $\theta\in[0,\pi]$，用 $n_\theta$ 作径向方向。引入参数
$$
      0.012<a<0.018,\qquad 0.65<b<0.70 ,
$$
最后各在区间内取固定光滑紧支概率平均。对 $\eta=\theta-\sigma$ 置
$$
 \begin{split}
     R_a(\eta)&=a\sin\eta+
                    \sqrt{(1-a/5)^2-a^2\cos^2\eta},\\
     U(\eta)&=1+\chi(\eta)
                [\max(1+\tau\eta_+,R_a(\eta))-1].
 \end{split}                                                        \tag{1}
$$
$0\le\chi\le1$ 是固定截断，在 $\eta\le0.95$ 取一，$\eta\ge1.2$ 取零，可取分段多项式。右侧以径长 $r U(\theta-\sigma)$ 代替 $r$。在左侧用左盘心和左向极角镜像改动，两中心间保留原矩形。得整图 $K^+$。只在右盘上作这一份改动得单盘图 $D R$，$R$ 为新增片。实际求导图取
$$
                        K=K^+\cap\{z>b r\}.                        \tag{2}
$$
两图从顶部直边至 $\theta=\sigma$ 都保留原圆弧。径长的折点在一阶换元中为零测。下面 $q_\theta=r n_\theta$，$p_v=(-v,r)$，$m(v)=\min(v,l-v)$。

$R$ 满足[两翼稿](wing.md)的角条件。的确 $R_a-1\le a(\eta-1/5)$，对 $\eta>0$ 有 $(R_a-1)_+\le 0.023\eta^2$，且 $\tau\eta_+\le \theta^2/100$。外翼不穿过水平支撑线。$\theta\le\sigma$ 时 $U=1$，$\eta\ge0.35$ 直至 $0.95$ 则是以 $ra(\cos\sigma,-\sin\sigma)$ 为心，半径 $r(1-a/5)$ 的真圆。$U$ 在 $K$ 所用的范围内非降，$\eta>0$ 处的导数至少为 $c\tau$，因为在这只真圆上 $R'_a(\eta)\ge c a$。底线左右端点都在这段真圆上，且 $\eta<0.95$。原盘和附加部分在上部给出连续图形，转折处允许有角。

## 远端改动的费用

记 $F_r$ 为直扫稿的原格函数，$W_\sigma$ 如两翼稿 (2)。以下先取非负光滑测试 $\psi(t)$，紧支在一个长度为一的区间 $I$，置
$$
    \mathcal B_\sigma(I)=
        \int_{I^+} W_\sigma(t)\,dt,\qquad
    \mathcal B_*(I)=
        \int_{I^+} [1+F_{\exp t}(C\exp t)]\,dt .
$$
$I^+$ 在两端各扩一个固定长度，包含下文切盘半径所在的紧倍率段。常数只须取够大一次。若远片的差写成绝对值，先取根读数的差，再积参数。省略的尖括号在本页总指 $a,b$ 的平均。取 $J$ 为整条上直边和两端 $0\le\theta\le\sigma$ 的两段弧。有
$$
  \int_I\left\langle
    r\int_J |H_{K_1}(z)-H_{K_2}(z)|\,ds_z
                        \right\rangle dt
                        \le C_1\mathcal B_*(I) .                    \tag{3}
$$
这里 $K_1,K_2$ 在包含 $J$ 且外延至下面的两枚固定端点再多一段的窗内均与 $K^+$ 相同，窗外任意。特别可比较 (2)、$K^+$ 以及两个不同的底线截高。**常数不依赖 $\sigma,\Lambda,u$。** 所需窗口只在顶边附近，无须伸到底线。

证明时把横坐标原点挪到直边中点，用物理倍率将 $r$ 除以 $\exp(\inf I)$。在右侧附加圆上取外法向 $n_\gamma$ 的点，$\gamma=0.55$，左边镜像。两点均在 (1) 的真圆部分且距底线有固定余量。固定两点与法向，变动半径 $r$，调整 $a$ 和整体竖直平移 $Z$。以 $r$ 为导数变量，用 $X=ra$，$\mathcal R=r-X/5$，保持 $u,\tau,\sigma$ 固定。方程为
$$
     ur/2 + X\cos\sigma+\mathcal R\sin\gamma
               =\text{常数},\qquad
     Z-X\sin\sigma+\mathcal R\cos\gamma
               =\text{常数}.
$$
因此
$$
    X'=-\frac{\sin\gamma+u/2}{\cos\sigma-\sin\gamma/5},
         \qquad Z'=X'\sin\sigma-(1-X'/5)\cos\gamma .
$$
$\mathcal R'>1$，$1+Z'>0.038$。原直线的法速就是 $1+Z'$。主圆及 $1+\tau\eta_+$ 部分的法速至少 $1+Z'-C(u+\tau)$，因按同极角变动径长，在原圆上法速是 $1+(u/2)\sin\theta+Z'\cos\theta$。附加圆处的法速是
$$
                      \mathcal R'(1-n\cdot n_\gamma)
$$
及其镜像。在固定点二阶消失，其余非负。由此在一小段参数内，图在两端内外都单调上升。各支在交接时取连续上图，分片的速度判据同样适用。初始截面和流参数的换元有统一的正上下界，因 $X$ 系数 $\cos\sigma-\sin\gamma/5$ 与零有固定间隔。在稍大的 $a$ 区间操作，用有限个小参数窗覆盖所需紧段。

与[两处二次接触](arc.md#先处理两个二次接头)一样，在窗内给定起始图下方，把两固定点内侧的扫入片作 $U_0$、外侧的扫入片和窗外一并作 $V_0$。逐根的条件都夹在只读 $U_0$ 既往的条件与再加全部 $V_0$ 的条件之间。扩到全部 $U_0$ 的根，上盖就是给定起始图的 $d(U_0:V_0)$。本处两枚接点都在外凸弧上。两处都用所引证明的凸端处理，每一端的两个近片能用给定切盘的普通直臂上盖。余项用[正距切断 (2)–(4)](../../20261214-fixed-point-subtraction/work/bridge.md)，分隔圈的横切位置选在两侧固定圆弧的内段或外段，离中心的新折角有固定余量。因而只付常数和固定倍率的 $d_s(Cs,Cs)\le F_s(Cs)$，切盘半径可作独立紧段平均。这里没有使用 $s L(s)$。在 $J$ 上法速有共同正下盖，按面积换元给 (3)。两枚附加圆的用途是使调节 $a$ 的区间长度固定；若以 $u$ 自身作这个调节，会损失所需的一份短直长。

## 退回原直边及原帽

记 $H_0=H_{T_l}$，$H_*=H_K$，
$$
     M_*(r,l)=\int_0^{l/2} v H_*(p_v)\,dv,\qquad
     M(r,l)=\int_0^{l/2} v H_0(p_v)\,dv ,
$$
$$
         \delta_*(\theta)=H_{D R}(q_\theta)-H_*(q_\theta),
                     \quad 0<\theta<\sigma .
$$
不要求 $\delta_*$ 有符号。由 (3) 与[四熵式 (3)](wing.md)，
$$
 \begin{split}
 \int_I\langle |M_*-M|\rangle\,dt
       &\le C u\,\mathcal B_\sigma(I),\\
 \int_I\left\langle r^2\int_0^\sigma
        \operatorname{dist}\big(\delta_*(\theta),
                  [\delta_u(\theta),\delta_\Lambda(\theta)]\big)
                            d\theta\right\rangle dt
       &\le C\mathcal B_\sigma(I).                                 \tag{4}
 \end{split}
$$
第一式先在 $K^+$ 的左端和右端各用一次四熵比较，读 $J_P$ 的整条直边，再乘 $l/2$。第二式中 $P$ 取 $T_l$ 的左臂和左外翼。用四熵式比较 $H_{DR}-H_{K^+}$ 和 $H_D-H_{DP}$。后者至少为 $\delta_u$。左侧 $1+\tau\eta_+$ 所给的外扩，在原方向的水平超长至多 $C\tau r$。具体对极角 $\theta$ 的新增径长 $dr_1$，相同高度下的水平超出量不超过 $[(r+dr_1)^2-r^2]/[(r+dr_1)\sin\theta]$，故 $3\tau r\theta/\sin\theta$ 足够。因 $\Lambda=100\tau$，这部分全在 $T_{\Lambda r}$ 中。

伸出该长臂的剩余只可能来自左边附加圆。在左盘心看极角至少 $1/5$，不超过 $1.21$。其向外径厚至多 $0.023r\theta^2$。改从 $(-\Lambda r,0)$ 量，径长不增，极角只改 $O(\Lambda)$，故仍符合两翼稿的固定角隙和径厚。用该稿最后一节的第二次比较，读 $J_P$ 上的 $q_\theta$，得到第二式的上界。两次都只对固定参数比等比放大作微分，时间积分可用稍大的光滑测试盖住 $I$。最后由 (3) 从 $K^+$ 换到 $K$。

## 同时改变根角和两枚附加圆的位置

在两根公式中先用[独立位置扰动](../../20261214-fixed-point-subtraction/work/pivot.md)，记两根条件互信息乘位置密度为 $K_2$，总以实际截短图 $K$ 为条件。置
$$
     w(\theta)=1-\cos\theta,\qquad
     \mathcal D=\partial_\theta+\partial_\sigma .
$$
$\partial_\sigma$ 固定 $r,l,\tau,a,b$，对 $r$ 取偏导时固定 $l,\sigma,\tau,a,b$。有
$$
 \begin{split}
  -\mathcal D\delta_*(\theta)
     &\ge \int_0^l m(v)K_2(q_\theta,p_v)\,dv
                         -C\,\partial_b H_*(q_\theta),\\
  -r\partial_r M_* &\le
       r^2\int_0^\sigma w(\theta)\int_0^l
                     m(v)K_2(q_\theta,p_v)\,dv\,d\theta
                      +C(\tau^{-1}\partial_\sigma+\partial_b) M_* .
                                                                    \tag{5}
 \end{split}
$$
右侧的三个补齐偏导 $\partial_b H_*$、$\partial_\sigma M_*$、$\partial_b M_*$ 非负。

第一式中，随 $\theta$ 变大把整图绕右圆心逆时针转以固定根，同时等量增大 $\sigma$。单盘参照 $DR$ 完全不动，这是 (1) 把整个外翼写成 $\theta-\sigma$ 的原因。实际右侧圆弧和外翼也不动。上直边法向速度是 $-v$。左外翼绕左圆心的旋转使径长的变化率为 $-r U'$，改 $\sigma$ 再给一份 $-rU'$。左圆心的速度为竖直向下 $l$，这一贡献也非正，因截在底线以上的外法向竖直分量为正。截线的速度绝对值至多 $Cr$，其不利部分用 $\partial_b H_*$ 支付。根位置固定时，熵增的导数为负的速度与两根核之积，故可把正项 $v$ 换成 $m(v)$。

第二式中固定整段上直边，即对 $r$ 运动另配竖向速度 $-1$。原两段上帽的速度为 $1-\cos\theta$，左右镜像将半条直边的两份积分合成一条的 $m(v)$。其余外翼的速度绝对值至多常数，$\sigma$ 增加时它们以至少 $c\tau r$ 的法速向内。底线用 $b$ 的偏导。对于折点和截线端点，分片一阶变分只有弧积分，因边界有界长度且运动在每个给定参数邻域中为 Lipschitz，端点的一阶面积为零。由此证 (5)。

引入 $P_0(r,l)=l\partial_l M-l^2 f_{rl}/8\ge0$，$f(r,l)=S(T_l)$，见[改长度 (2)](../../20261214-fixed-point-subtraction/work/correct.md)。记
$$
    B(t)=b_{\rm disk}(e^t),\qquad
    \mathcal H_u(t)=B(t)+2\pi M(r,ur),\qquad
    \dot{\ }=\partial_t\big|_{u,\sigma,\tau,a,b}.
$$
对 $\sigma,\Lambda,u$ 用紧支非负光滑密度 $\nu$，在上述开域内，$\Lambda=100\tau$。写 $d\mu=\nu\,d\sigma\,d\Lambda\,du$，可取未归一的密度，$d\mu_1=(\nu+\sigma|\partial_\sigma\nu|)\,d\sigma\,d\Lambda\,du$。定义
$$
    \mathcal E_u=\dot{\mathcal H}_u-\pi(y-x)
                       -2\pi P_0-\frac{\pi}{4}l^2 f_{rl}.
$$
由 (5)，对 $\psi\ge0$ 如前，
$$
\begin{split}
 -\int\psi\int\mathcal E_u\,d\mu\,dt
    \ \le{}&
       2\pi\int \psi\int r^2\int_0^\sigma
       \big(\nu\sin\theta+w(\theta)\partial_\sigma\nu\big)
          \langle\delta_*(\theta)\rangle\,d\theta
                              \,d\sigma\,d\Lambda\,du\,dt\\
   &+C\|\psi\|_{C^1}\int
       \left[\sigma^2\mathcal B_*(I)
          +\left(u+\frac{u}{\sigma\tau}\right)\mathcal B_\sigma(I)
                              \right]d\mu_1 .                      \tag{6}
\end{split}
$$
这里的有根量和势均可用原格版本，$P_0$ 在只用其非负性时可删去。具体地，
$$
    \mathcal E_u=2\pi r\partial_r M_*+2\pi\dot{(M-M_*)}.
$$
对最后的导数按时间分部用 (4)。将 (5) 两式合并，对 $\mathcal D$ 分部。在 $\theta=\sigma$ 这条界面，向量 $(1,1)$ 沿界面切向；在 $\theta=0$ 权为零。因此没有任何需要另估的接缝端值。$b$ 的角项按 $b$ 分部，先减去与 $b$ 无关的 $H_{K^+}$，用 (3) 及 $w\le\sigma^2/2$。另两项先减去与 $\sigma,b$ 无关的 $M$ 再分部，用 (4)。这就给出 (6)。若 $b$ 的测试有导数，(3)–(4) 对这份有界密度也成立。

按时间、参数分部以后，余下的 $l^2 f_{rl}$ 只须用熵的分布导数。有根及有限片熵按[两翼稿的传递说明](wing.md)去掉位置扰动。未扰动的 $P_0$ 也可按分布读取。确实由 $M$、$f$ 两项定义及分部有其分布极限，非负性保留。

最后一个替换特别有用。令 $\delta_*(\theta)$ 在 (6) 的第一项中换为 $\delta_\Lambda(\theta)$。所得上盖只须再加
$$
 \begin{split}
  C\|\psi\|_{C^1}\int \sigma\mathcal B_\sigma(I)\,d\mu_1
    + C\int\psi\int\int_0^\sigma
        (\theta/\sigma)[Z_\Lambda(t,\theta)-Z_u(t,\theta)]
                                           d\theta\,d\mu_1\,dt .   \tag{7}
 \end{split}
$$
这由 (4) 的第二式和 $w(\theta)/\sin\theta\le C\theta$ 得到。对 $\nu\sin\theta$ 项只用上端，对 $\partial_\sigma\nu$ 项须保留区间宽度。换完后 $\delta_\Lambda$ 与 $\sigma$ 无关，**不能**在 (6) 单独删去 $\partial_\sigma\nu$，因为它在分部后给出负的角端读数。实际有
$$
 \begin{split}
   &2\pi\int r^2\int_0^\sigma
       (\nu\sin\theta+w(\theta)\partial_\sigma\nu)
                     \delta_\Lambda(\theta)\,d\theta
                                  \,d\sigma\,d\Lambda\,du\\
   &\qquad=
        \pi\int\left[\int_0^\sigma Z_\Lambda(t,\theta)\,d\theta
                    - 2r^2 w(\sigma)\delta_\Lambda(\sigma)\right]d\mu
        \ \le\ \pi\int\int_0^\sigma Z_\Lambda(t,\theta)\,d\theta\,d\mu .
                                                                    \tag{8}
 \end{split}
$$
(6)–(8) 减去的全部直扫费用只落在 $0<\theta<\sigma$。其余角的正项在[口径平均](aperture.md)中支付 (2) 的角误差。
