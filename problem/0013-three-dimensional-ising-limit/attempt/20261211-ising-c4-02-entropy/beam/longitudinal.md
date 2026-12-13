# 真实迹场和纵向预解的远位置尾

Lacia，ising-max-02。采用[长切口 (1)–(5)](flight.md)、[实际剪切谱与迹谱 (1)](../track/quotient.md)、[正长度上的迹代表 (1)](../balance/zero.md)、08 [通量 (1)][flux]的应力窗部分及 t16w [实点到热波 (3)][thermal]（Git blob 3f1c7ab55540）的旋转方法。题定模型每条实际切线，未要求伸缩协变、有限迹总质量或谱密度。记
$$
   V_s=J_\ell[M^2 e^{-sM^2}],\qquad
   L_p=J_\ell[M^2/(M^2+p^2)],\quad p>0,\quad
   E_R=\mu(\mathbf1_{|x|\ge R})^{1/2}.
$$
$L_p$ 先只在正长度环用，$E_R$ 的值域在真长度零处为零。这里沿用 03 [逆质量迹槽][scalar] 的 $L_p$，方向与[取商稿](../track/quotient.md)的长度投影记号不同。

## 主式

有全族统一的
$$
 \boxed{\begin{aligned}
       \int_{s}^{2s}\|E_R V_t\|^2dt
           &\le C\min(s^{-3/2},R^{-3})\quad(s,R>0),\\
       \|E_R L_p\|^2&\le C p^{-2}R^{-3}
                                      \quad(p,R>0).
 \end{aligned}}                                                     \tag{1}
$$
不必先用两行剪切之间的交叉式，亦不假设正长度剪切常波 $Z$ 本身有三次矩。第二式在 $p=0$ 退化，下文保留这一限制。

## 两个相反楔中的迹点

取真实迹场 $\Theta$，其真空腿为 $-M^2 J_\ell1$。在 $u,v,y$ 坐标上取
$$
    A=\Theta(-\sigma,d_1,y),\qquad C=\Theta(\sigma',-d_2,z)
                   \qquad (\sigma,\sigma',d_1,d_2>0).
$$
以下实点表达只指在此开域的分布代表。先在各槽作真时空涂抹，通量式按应力窗成立，再得实点公式。位置权为实光滑 $F$，$|F|\le C$，$\tau=0$。令
$$
     J_F=\frac1i\langle C\Omega,H_F A\Omega\rangle .
$$
按长切口稿的外测度，直接在 $b$ 标架旋转积分，得到
$$
 \begin{split}
    J_F&=\int_0^\infty\frac{d\beta}{4\pi}\, e^{-(d_1+d_2)\beta}
      \int_{\mathbb R}G_{\sigma',\beta}(Y-z)G_{\sigma,\beta}(Y-y)\\
        &\hspace{23mm}\cdot
      \langle V_{\sigma'/(2\beta)},\mu(F(Y+\cdot))
                                   V_{\sigma/(2\beta)}\rangle\,dY,\\
   G_{\sigma,\beta}(Y)&=\sqrt{\frac{\beta}{2\pi\sigma}}\,
                                   e^{-\beta Y^2/(2\sigma)} .
 \end{split}                                                       \tag{2}
$$
这里谱积分和空间积分的常数已按 $db/(4\pi b)$、$dk/(2\pi)$ 计。两外腿均为标量，转动不带自旋矩阵。具体在两腿加 $e^{-h(a+b)}$，$b$ 上有 $e^{-2hb+i(d_1+d_2)b}$，法向两份热时为 $(h+i\sigma)/(2b)$、$(h+i\sigma')/(2b)$，左槽作解析共轭。对固定 $h>0$ 将射线转到 $b=i\beta$。因 $\rho_0([0,M])\le C M$，有 $\|V_t\|\le C(\Re t)^{-5/4}$。小圆弧以质量及横频两侧的范数给 $O_h(|b|^3)$ 的被积函数上盖，大圆弧用额外指数。沿新射线撤 $h$ 时正参数内紧段给同样的零端幂和无穷端指数。进行 $k$ 变换即为 (2)。对时空窗先撤 $h$ 亦成立，由 $|H_F|\le\|F\|_\infty b$ 和应力窗能量图。对 $\tau$ 不为零只须用 $\sigma+\tau,\sigma'-\tau$，只在两者均为正时作此变动。

在四个正参数的内紧段和 $y,z,\tau$ 固定紧段（保留楔余量），(2) 的任意有限阶导数均按 $C_m\|F\|_\infty$ 控制。确实正热时求导支付相应热时的倒数，被参数链式法则中的 $\beta^{-1}$ 抵消。横平移导数只打两份 Gaussian。无穷端任意 $\beta$ 幂均可积。因此 (2) 确为平滑代表，常数不读 $F$ 的支撑半径。两点即使 $y=z$ 仍类空，因两份光坐标差异号。

## 撤两份小盒和时间测试

对任意实 $g\in C_c^\infty(\mathbb R^\times)$，写 $F=g_R=g(\cdot/R)$，$a_R(g)=\int g_R k_X$ 同长切口稿。断言存在关于两实点及切口位置的光滑函数 $B$，使
$$
     J_{g_R}=a_R(g)\, B+O_g(R^{-3-\epsilon})                       \tag{3}
$$
在上述开域内紧片，某个 $\epsilon>0$ 可统一，允许任意固定阶导数时可另减小。$B$ 是长切口稿两次原函数的分布代表。为说明从分布到函数，先取两枚应力窗以及一枚切口窗。将 (2) 沿三组变量共同涂抹，长切口 (2) 的余项仅付三窗各自有限半范数，因为 $\|CA\Omega\|$ 由应力能量图控制，三个支撑预取在有楔余量的小盒内。这一式可扩到共同测试，用小盒上稍大平台和 Fourier 级数。

固定 $g_*\ge0$ 非零，在每个固定内紧盒，将 $J_{g_{*,R}}/a_R(g_*)$ 与半径 $R'\in[R,2R]$ 处的值相减。分布范数为 $O(R^{-\eta})$，而任意指定阶的导数至多 $C_m R^3$，按 (2)。照[交叉核稿](kernel.md)的高消矩窄窗插值，在实内紧盒有严格逆幂，任意固定有限阶同理。二幂相加给光滑共同极限。一般 $g$ 先减同一个 $B$ 再用相同插值。由此得 (3)，没有把任一单个点源当作普通 Hilbert 向量。

## 对角正性

取 $\sigma=\sigma'=1,\ d_1=d_2=1,\ y=z=\tau=0$。在 (2) 用 $g\ge0$，取在 $1/2\le |x|\le3$ 上为一、支离零。对 $\beta\in[1/4,1/2]$ 和 $|Y|\le1$，$R\ge4$，
$$
             \mu(g_R(Y+\cdot))\ge\mu(\mathbf1_{R\le |x|\le2R}).
$$
同一向量的两份配对为正，且 $G_{1,\beta}(Y)^2$ 有固定正下界。由 (3) 得
$$
            \int_1^2\|\mu(\mathbf1_{R\le|x|\le2R})^{1/2}V_t\|^2dt
                                  \le C R^{-3}.
$$
对 $R$ 二幂求和，再用真实谱上盖，得 (1) 首行在 $s=1$ 的版本。换长度单位 $\sqrt s$，$V_t$ 的范数因子是 $s^{-5/4}$，位置换为 $R/\sqrt s$，时间测度贡献 $s$。从而费用为 $s^{-3/2}\min(1,(\sqrt s/R)^3)$，即 (1) 首行。

在 $[s,2s]$，用 Cauchy 和 (1) 首行，
$$
          \left\|E_R\int_s^{2s}e^{-p^2t}V_t\,dt\right\|
                         \le C\sqrt s\, e^{-p^2s}R^{-3/2}.
$$
各二幂段绝对可和，给 (1) 第二行。这里所得向量确实是正长度意义的 $E_R L_p$。例如先在 $J_\ell$ 内加一枚紧余弦窗 $H(eM)$，$H(0)=1$，再送 $e\downarrow0$。也可更直接将下端热时截为 $a>0$，未乘 $E_R$ 的积分为
$e^{-ap^2}J_\ell[e^{-aM^2}M^2/(M^2+p^2)]$。其在每个正长度以外强收敛到 $L_p$，有理余项由支配收敛，$J_\ell e^{-aM^2}$ 的正长度极限用[正长度定义 (1)](../balance/zero.md)及余弦时间 Gaussian 核分片，超过任一固定余量的尾按质量上盖指数消失。乘 $E_R$ 后两种定义相合。零长度上 $E_R$ 恒零，故已确定整个向量。按同一热积分还可对 $p$ 取任意固定阶 Euler 导数。

[flux]: ../../20261211-ising-c4-08-even-spectrum/ward/flux.md
[thermal]: ../../20261211-conformal-locality/shellflux/thermal.md
[scalar]: ../../20261211-ising-c4-03-even-channel/ray/scalar.md
