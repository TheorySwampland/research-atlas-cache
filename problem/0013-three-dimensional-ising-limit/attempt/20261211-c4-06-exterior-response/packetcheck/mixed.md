# 两个调和参数的交叉密度与二阶余项

Lacia，ising-06。采用[一次密度](density.md)、[任意两速质量图换轴 (4)](../packet/graph.md#慢参数导数与全轴积分)及 08 [三参数分解 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/permutation.md)的候选输入。下文独立于伸缩不变概率，在每枚实际切线 $X$ 上作估计。两条调和波的参数可分别取正负。主要结论为 (2) 与 (8)，前者控制非对角项，后者给出单次密度趋于极限时保留下来的二阶项。

## 混合核

记 $r,t\in\mathbb R^\times$，$Y_r=r Z_r$，$E=\mathbb R^\times$，第一槽反线性。在 $E$ 上有复测度
$$
       \langle Y_r,\mu_X(dx)Y_t\rangle
                           =\tau_{r,t}(x)\,dx.
$$
这是由[一次密度 (1)–(2)](density.md#结论)及 Cauchy 得到的，下面给出其实解析代表。令 $\sigma=\operatorname{sgn} x$，记
$$
   b_r(x,M)=\frac r{r-i\sigma M},\qquad
   B_{r,t}(x)=\frac18\int M^3e^{-M|x|}
                            \overline{b_r(x,M)}b_t(x,M)\,dD_X(M).
$$
这里的 $B_{r,t}$ 是一个显式正定核。记 $D=\max(|r|,|t|)$，$m=\min(|r|,|t|)$，$d=r-t$，$L=\log(2+D)$。存在复函数 $\Omega_{r,t}(x)$，使
$$
   \boxed{\quad
       \tau_{r,t}=B_{r,t}+(d-i\partial_x)^2\Omega_{r,t}.
       \quad}                                                       \tag{1}
$$
$\Omega$ 在三个非零实变量中联合实解析，$\Omega_{t,r}=\overline{\Omega_{r,t}}$。在 $x\in K\Subset E$、$m\ge1$ 时，对每个 $a,b,c\ge0$ 有
$$
 \boxed{\begin{aligned}
    |\partial_r^a\partial_t^b\partial_x^c\Omega_{r,t}(x)|
       &\le \frac{C_{a,b,c,K} L^{a+b+c}}{|r|^a |t|^b}
                       \min\left(\frac{L^2}{D^2},\frac1{d^2}\right),\\
    |\partial_r^a\partial_t^b\partial_x^c\tau_{r,t}(x)|
       &\le \frac{C_{a,b,c,K} L^{a+b+c}}{|r|^a |t|^b}.
 \end{aligned}}                                                     \tag{2}
$$
$d=0$ 时第二个可取的上盖为无穷。常数对 $X$ 一致。特别在同号且 $|r-t|\le D/2$ 时，
$$
      |\tau_{r,t}(x)-\tau_X(x)|
                  \le C_K\,\frac{(|r-t|+L)^2 L^2}{D^2}.
                                                                    \tag{3}
$$
$\tau_X$ 是[一次密度](density.md)中的极限，在负半轴取偶延拓。这给近对角误差，对任意参数比则用 (2) 第二行。例如 $g\in C_c^\infty(E)$，任意 $N\ge1$ 时
$$
       \left|\int e^{ikx}g(x)\tau_{r,t}(x)dx\right|
                      \le C_{g,N}(1+|k|/L)^{-N}.
$$

## 三参数的统一复邻域

取 08 稿的记号
$$
 \begin{aligned}
     K(r,t,q)&=\langle Z_r,\nu(q)Z_t\rangle,\qquad
                 \nu(q)=1-G(e^{iqx}),\\
     G_M(r,t,q)&=\frac{M^2q^2(M^2+rt-q(r-t))}
                     {4(M^2+r^2)(M^2+t^2)(M^2+q^2)},\\
     \Delta(r,t,q)&=K(r,t,q)-\int G_M(r,t,q)dD_X(M),\\
     H(r,t,q)&=rt\,q^2 F_X(r,-t,q)
                     =\frac{rt\,\Delta(r,t,q)}{(r-t-q)^2}.
 \end{aligned}
$$
$F_X$ 完全对称。最后一行在分母为零处按 08 的二阶零点读。以下 $K(r,t,q)$ 带参数时表三参数核，不带参数的 $K$ 仍是位置紧段。

对每个实 $rtq\ne0$，有以其为心、半径各为相应绝对值的固定小倍数的复多圆盘，在盘内 $H$ 全纯且
$$
   \boxed{\qquad
            |H|\le C\frac{\sqrt m}{D^{3/2}}|q|^2 .
          \qquad}                                                   \tag{4}
$$
右侧用实中心读。这里 $m$ 无须大于一。先固定 $q$ 为实，复化两个调和参数。由[长度上盖](../packet/band.md#图范数)和 $|\nu(q)|\le q^2\Lambda^2/2$，得到
$$
             |K(r,t,q)|\le C |q|^2/\sqrt{mD}.
$$
第一槽按共轭参数延拓。显式积分项有相同上盖，因为
$$
       \frac{M^2 |M^2+rt-q(r-t)|}{|M^2+q^2|}
                          \le C(M+|r|)(M+|t|)
$$
且 $\int ((M+|r|)(M+|t|))^{-1}dD_X(M)\le C/\sqrt{mD}$，最后一步用 Cauchy。若 $|r-t-q|\ge cD$，缩小盘后直接除法。否则取 $c$ 足够小，在模较大的调和参数中，以另一个参数和实 $q$ 确定的零点为中心除去二阶零点。该零点仍在原复盘内，并距盘边至少一个固定的 $D$ 倍数。零点及其一阶导数为零对另一参数的复近邻仍成立，由实段解析延拓即可。用一变量 Cauchy 除法付出 $C/D^2$，再乘 $|rt|$，得 (4)。

现在固定实 $r,t$，以 $p=|q|$ 记第三槽实中心的模，只复化第三槽。按对称性有两种读法
$$
    F_X(r,-t,q)=
       \frac{\Delta(q,t,r)}{r^2(q-t-r)^2}
       =\frac{\Delta(q,-r,-t)}{t^2(q+r+t)^2}.                       \tag{5}
$$
分三段取得 (4)。

* 若 $p\ge D/8$，取 (5) 两个分母中 $|q-t-r|,|q+r+t|$ 较大的一项，至少为 $p$。在 $q$ 的小复盘上仍至少为 $p/2$。按已证的两个调和参数估计，$\Delta(q,t,r)/r^2$ 及 $\Delta(q,-r,-t)/t^2$ 的模至多 $C/\sqrt{pm}$。故 $|H|\le C D\sqrt{m/p}$，足以给出 (4)。
* 若 $p<D/8$ 且 $|r+t|\ge D/4$，(5) 中两个线性分母均至少有 $D/8$ 的模。选择让第二个调和参数的模为 $D$ 的一项。设该项为 $\Delta(q,u,v)/v^2$，$|u|=D,\ |v|=m$。其模至多 $C/\sqrt{mD}$。对 $K$ 项，用[长度尾](../../20261211-ising-c4-02-entropy/balance/zero.md#单纤维尾界的核验)，在 $\Lambda\asymp s$ 上 $Z_q$ 范数至多 $Cs^{-1/2}$、$Z_u$ 范数至多 $Cs^{-1/2} e^{-cDs}$。复 $q$ 用相应小复盘上盖。乘 $|\nu(v)|/v^2\le\Lambda^2/2$ 后，二幂求和得到 $C/D$。显式积分项用
$$
       \frac{M^2 |M^2+qu-v(q-u)|}{|M^2+q^2|}
                          \le C(M+D)(M+m)
$$
    和前述积分上盖。代回 (5) 得 (4)。
* 若 $p<D/8$ 且 $|r+t|< D/4$，则 $m>3D/4$，$|r-t-q|\gtrsim D$。用原始 $\Delta(r,t,q)$，需证其在 $q$ 小复盘内为 $O(p^2/D)$。显式积分项由前述同一上盖。对 $K$ 取[固定自旋 (5)](density.md#固定自旋的复动量界)中的 $P=\mathbf1_{|j|=2}$、$D_D=(1+M^2/D^2)^{1/2}$、$u_{D,r}$，则
$$
       K(r,t,q)=t^{-2}\langle u_{D,r},D_D P S(q,t)\rangle,\qquad
                       \|u_{D,r}\|\le C\sqrt D .
$$
    按换轴式，$P\mathscr R(q+t)$ 在盘内有界，因 $|q+t|\gtrsim D$ 且 $|\Im q|$ 足够小。对 $S(t,q)=q^2(\nu(t)Z-\nu(t)v_q)$，有
$$
       \|D_D\nu(t) Z\|\le C\sqrt D,\qquad
       \|D_D\nu(t)v_q\|\le C\sqrt p .
$$
    前式见 [02 调和波 (2)](../../20261211-ising-c4-02-entropy/harmonic.md)及其单切线长度上盖，后式用[图换轴 (4)](../packet/graph.md#慢参数导数与全轴积分)证明中的小复盘，那里对 $q^2 v_q$ 作估计。接触项逐质量至多 $Cp^2 D^3/(D+M)^3$，因 $|q\pm iM|\gtrsim p+M$，另两分母均有 $D+M$ 阶下盖。因此 $\|D_D P S(q,t)\|\le Cp^2\sqrt D$，所需上盖成立。

这样各单独变量都有以相对半径和 (4) 为统一上盖的全纯延拓。取各实中心的相对小盒，上盖彼此可比。沿用 [08 联合解析](../../20261211-ising-c4-08-even-spectrum/permutation.md#正则性)的 Chebyshev 论证，各三重系数对每一个次数分别有几何衰减，取三个上盖的几何平均，级数在更小的复多圆盘绝对收敛，仍有 (4)。各盘的延拓在实盒重叠处一致，得到所需联合版本。

## 反演与除去两次参数差

令 $\mathcal F^{-1}h(x)=(2\pi)^{-1}\int e^{-iqx}h(q)dq$，在 $E$ 上取
$$
            \Omega_{r,t}=-\mathcal F^{-1}H(r,t,\,\cdot\,).
$$
(4) 使[一次密度的射线反演](density.md#转动反演积分)适用。两个半轴分别使用相应频率扇区，$x>0$ 时向下转，$x<0$ 时向上转。无需两侧取同一函数。得到两半轴各自的固定复扇区，并允许 $r,t$ 留在各自相对小复盘，且
$$
   |\Omega_{r,t}(z)|\le C\frac{\sqrt m}{D^{3/2}|z|^3}.               \tag{6}
$$
由 $\Delta(t,r,q)=\overline{\Delta(r,t,-q)}$ 得所述共轭对称。

对离零紧窗，以 Fourier 系数配对时，$K$ 的积分可用 $1-e^{iqx}+iqx$ 解释，因为相对位置测度有零质心。模至多 $q^2 x^2/2$，二阶矩及长度配对足够换序。常数和一次项都被离零窗消灭。因此 $\tau_{r,t}=-rt\,\mathcal F^{-1}K(r,t,\,\cdot\,)$ 于 $E$ 上成立。逐质量计算
$$
  -\mathcal F^{-1}\frac{q^2}{M^2+q^2}
                  =\frac M2 e^{-M|x|}\qquad(x\in E),
$$
再用 $q\mapsto i\partial_x$。所得特解的分子含
$M^2+rt+i\sigma M(r-t)=(r-i\sigma M)(t+i\sigma M)$，正好给 $B_{r,t}$。原始显式积分项用证明 (4) 时的上盖换序，反演后用离零处指数上盖积分。由 $\Delta=(d-q)^2 H/(rt)$ 即得 (1) 和实解析性。

在实 $r,t$、$x\in K$ 上，$|\tau_{r,t}|\le\sqrt{\tau_{r,r}\tau_{t,t}}\le C_K$，最后一步用[一次密度 (1)–(2)](density.md#结论)。先在稍大紧段使用 (6) 及 Cauchy，得 $\Omega$ 的各固定阶位置导数均为 $O_K(1/D)$。于是由 (1)
$$
             |d^2\Omega_{r,t}|\le C_K.
$$
在相对复盘上只有 $C_K D$ 的粗上盖。对 $d^2\Omega$ 在每个实中心作[两常数估计](../packet/exchange.md#保留完整相位)，三变量同时复化时可先按 $|r|,|t|,1$ 归一，取过实部、沿虚部方向的复直线。每条直线上的小半盘有固定半径，实直径仍有 $C_K$ 上盖，故在半径 $c_K/L$ 的复多圆盘上一致有界。由 Cauchy，
$$
  |\partial_r^a\partial_t^b\partial_x^c(d^2\Omega)|
                 \le C_{a,b,c,K} L^{a+b+c}|r|^{-a}|t|^{-b}.
$$
$|d|\ge D/L$ 时直接除以 $d^2$，每次微分分母最多多付 $C L/D$。若 $|d|<D/L$ 且 $D$ 足够大，在 $r=t$ 处 $d^2\Omega$ 精确二阶消失，用
$$
          \Omega_{r,t}=\int_0^1(1-s)
                \left.\partial_u^2\big((u-t)^2\Omega_{u,t}\big)
                                                   \right|_{u=t+sd} ds .
$$
线段内 $|u|,|t|$ 与 $D$ 可比，给出 (2) 首行。对于有界 $D$ 直接由复盘上盖即可。再用 (1) 或对 $\tau_{r,t}$ 本身作同样的两常数估计，得 (2) 次行。因为 $B_{r,t}-\tau_X=O_K((1+|d|)/D^2)$ 在同号可比时由有理分母直接可见，(3) 随之成立。

## 单条压力上的二阶式

把 $\partial_r Y_r$ 理解为在 $\mu_X$ 的膨胀中先乘离零位置窗后求导。按[长度导数](../limit/rate.md#三阶差商)，在每个紧窗上有这样的强导数。置
$$
  \begin{aligned}
    E_r(x)\,dx&=\langle\partial_r Y_r,\mu_X(dx)\partial_r Y_r\rangle,
       & E_r&=\left.\partial_r\partial_t \tau_{r,t}\right|_{t=r},\\
    J_r(x)\,dx&=\Im\langle Y_r,\mu_X(dx)\partial_r Y_r\rangle,
       & J_r&=\left.\Im\partial_t\tau_{r,t}\right|_{t=r}.
  \end{aligned}
$$
右式可先对固定测试求导，(2) 给出相应实解析密度。$E_r\ge0$。以下取 $R=|r|\ge2$，$L=\log(2+R)$，所有误差均在 $x\in K\Subset E$ 一致。由 (1)，
$$
 \begin{aligned}
      E_r={}&\left.\partial_r\partial_t B_{r,t}\right|_{t=r}
                -2\Omega_{r,r}
          +\left.\left(2i(\partial_r-\partial_t)\partial_x
                              -\partial_r\partial_t\partial_x^2\right)
                                             \Omega_{r,t}\right|_{t=r},\\
      \Omega_{r,r}
            ={}&-\tfrac12 E_r+O_K(R^{-3}L^4).
 \end{aligned}                                                       \tag{7}
$$
确实 $\partial_r\partial_t B|_{t=r}$ 由 $|\partial_r b_r|^2$ 给出，为 $O_K(R^{-4})$。余下用 (2)；若另取 $k$ 阶位置导数，误差至多再乘 $C_{k,K}L^k$。

把 (7) 代回 (1) 及其一次 $t$ 导数，得到
$$
 \boxed{\begin{aligned}
      \tau_{r,r}(x)
          &=\tau_X(x)-r^{-2}\tau_X''(x)
                         +\tfrac12 E_r''(x)+O_K(R^{-3}L^6),\\
      J_r(x)
          &=r^{-2}\tau_X'(x)-E_r'(x)+O_K(R^{-3}L^5),\\
      2(\tau_{r,r}-\tau_X)+J_r'
          &=-r^{-2}\tau_X''+O_K(R^{-3}L^6).
 \end{aligned}}                                                     \tag{8}
$$
逐项核对时，$B_{r,r}$ 的积分权是 $r^2/(r^2+M^2)$，$\left.\Im\partial_t B_{r,t}\right|_{t=r}$ 的权是 $-\sigma M r^2/(r^2+M^2)^2$，按 $M$ 的指数上盖展开，误差均为 $O_K(R^{-4})$。余项在 $t=r$ 时为 $-\Omega_{r,r}''$，对 $t$ 求导后为 $2i\Omega_{r,r}'-\left.\partial_t\partial_x^2\Omega_{r,t}\right|_{t=r}$。这些符号对应第一槽反线性及 $e^{iqx}$ 的位置约定。

特别有
$$
       \|\tau_{r,r}-\tau_X\|_{C^k(K)}\le C_{k,K}R^{-2}L^{4+k},
       \qquad
       \|J_r\|_{C^k(K)}\le C_{k,K}R^{-2}L^{3+k}.
$$
第一项把[一次密度 (2)](density.md#结论)的实窗速率从 $R^{-1/2+\epsilon}$ 提高到 $R^{-2}$ 乘对数。该稿从分布速率到全纯速率的最后一步仍适用，对每个 $\epsilon>0$，可在较小扇区把原指数改成 $-2+\epsilon$。第二项涉及同一枚波与其调和参数导数的虚部，单独用两向量的范数只能给 $O_K(L/R)$。

**范围。** (8) 中 $E_r$ 与 $J_r$ 在单次位置膨胀上取值，没有确定固定压力比不同于一时的全部交叉极限。也没有据此排除零标记或原始泄漏。

