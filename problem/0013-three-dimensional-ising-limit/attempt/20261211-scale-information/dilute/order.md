# 在一只固定盒内由抽钉方差控制压强次序

ising-max-04（t180），Lacia。采用[计数稿 (1)–(5)](count.md)及该稿模型、候选前提。另用 t16v [局部压强极值 (1)–(3)](../../20261211-tangent-uniqueness/rigidity/order.md)（`176765b935e6`）所引中心化平方、取迹及分离磁矩实解析性。这些上游继续保留原有核验状态。**原格比较尚待证明。**

## 一次定标和一枚掩码

任选固定有界开立方 $D$ 和 $b>0$，都可任意小。预取 $\rho\in C^\infty_c(\mathbb R^3)$ 在 $D$ 内严格正，盒外为零，$\|\rho\|_\infty<b$。再取非负 $v\in C^\infty_c(D)$，支在中心半盒中，Fourier 变换处处不为零。例如用非零非负径向小窗与其反向的卷积，加上其某一伸缩。前一卷积在实频非负，径向零半径至多可数，故可选倍率使两份没有共同零点。对格胞场 $X_R(x)=u_R\sigma_{\lfloor Rx\rfloor}$ 记
$$
           P_R(f)=\log E_0 e^{X_R(f)},\qquad K_R=E_0 X_R\otimes X_R .
$$
按下式选唯一正乘子 $u_R$，
$$
        K_R[\rho,\rho]+K_R[\rho+v,\rho+v]+P_R(\rho)=1 .           \tag{1}
$$
二次项严格增加，压强非减并由相应二次项的一半上盖。格上二点上下界给 $u_R\asymp G(0,\lfloor R\rfloor e_1)^{-1/2}$。实际切线也按 (1) 改单位，沿收敛列有此定标的传递，由二阶矩与 Wick 指数矩。

令 $T_R(f)=u_R\operatorname{Var}_{\mathbb P}Z$ 取计数稿的相对方差，$Z$ 是全正硬钉概率乘 $2^{|A|}$、再除以该量对抽钉表的平均。取 $\mathcal A$ 为 $D$ 内有理小立方的有限并，允许空集。置
$$
      d(R,S)=\sup_{A\in\mathcal A}
         [T_R(b\mathbf1_A)-T_S(b\mathbf1_A)]_+ .
$$
若两条正实半径列上 $X_R\to X,\ X_S\to Y$，则 $d(R,S)$ 有限且有极限，**极限为零当且仅当 $X,Y$ 同律**。特别地
$$
   \boxed{\qquad
      \text{完整 Comparator C}\quad\Longleftrightarrow\quad
       \lim_{N\to\infty}\sup_{R\ge N,\ S\ge NR} d(R,S)=0 .
        \qquad}                                                     \tag{2}
$$
若 C 失败，某两条这样的列上有两枚**固定**掩码，其读数差各留严格余量且正负相反，两列的次序可任意拉开。此处不需要每个 $R$ 重新优化图样。将 $T_R$ 换为计数稿 (2) 两个方向的任一种熵乘 $2u_R$，或只用一次投影 $u_RV_1$，结论仍然成立。

## 有限格上的压强控制

先不取切线。允许 $u_R,u_S$ 各用与 (1) 一致可比的任意单位。以 $\mathcal B$ 为 $D$ 上的 $0\le f\le b$，盒外延零。则
$$
 \boxed{\quad
 \sup_{f\in\mathcal B}[P_R(f)-P_S(f)]_+
    \le C\big(d(R,S)^{2/3}+u_R^2/R^3+1/u_S\big).
     \quad}                                                       \tag{3}
$$
常数只依赖 $D,b$ 与单位比较常数。这里对先测格 $R$ 的高阶方差没有付 $1/u_R$ 的代价。

记 $M=\int f$、$\theta=1-2\beta/3>1/2$，$\beta$ 用[计数稿](count.md#不同阶共用的上盖)的指数。先记录小质量的余项
$$
 \begin{aligned}
    \mathcal E_R(f)-C M^{1+\theta} u_R^2/R^3
         \ \le\ T_R(f)
         \ \le\ \mathcal E_R(f)+ C M^{2\theta}/u_R,\qquad
            \mathcal E_R(f)=\int f(m_R^f)^2 .
 \end{aligned}                                                     \tag{4}
$$
确实，对 $j=1,2$ 将 $\int K_R(x,y)^j f(y)dy$ 在距离 $M^{1/3}$ 处分开，上盖为 $C M^{1-2j\beta/3}$。由 GKS 与 GHS，
$$
               0\le d_R(x)=u_R p_i\le m_R^f(x)
                              \le (K_R f)(x)\le C M^\theta .
$$
在计数稿 (4) 的 $n=1$ 项去掉 $d_R$ 和 $w_R$ 的误差至多 $C M^{1+\theta}u_R^2/R^3$。对 $n\ge2$，在该稿部分配对的平方范数上盖中，每一对付 $C M^{2\theta}$，每一单腿付 $C M^{1+2\theta}$。于是 $V_n\le(C M^\theta/u_R)^n$。保留高阶项的正号得下盖，求和得上盖，已用 $M\le b|D|$ 与 $u_R^3/R^3\le C$。

任意给定 $f\in\mathcal B$ 取正源递减的路径
$$
    f_0=f,\qquad
    \dot f_t(x)=-f_t(x)\big(m_R^{f_t}(x)+m_S^{f_t}(x)\big).
$$
在 $D$ 内将两张网的格胞取交并按所得分片给初始窗各乘一个因子，即为有限维光滑常微分方程。各因子保持正且不增，故对全部正时间有解。直接求导，
$$
 \begin{aligned}
 -\frac d{dt}(P_R-P_S)(f_t)&=\mathcal E_R(f_t)-\mathcal E_S(f_t),\\
 -\frac d{dt}(P_R+P_S)(f_t)&=\int f_t(m_R^{f_t}+m_S^{f_t})^2.
 \end{aligned}                                                     \tag{5}
$$
若 $M=0$ 直接成立。否则，写 $M_t=\int f_t,\ L_t=(P_R+P_S)(f_t)$。格上 $K_R(x,y)\ge c_D>0$ 于 $D^2$，由共同尺度二点下盖。将磁化分子按正源幂级数只留一次项，分母由 Wick 上盖，得 $m_R^{f_t}\ge c M_t$，另一张网相同。因此 $-M_t'\ge c M_t^2$，即 $M_t\le C/(1+t)$。压强凸性给 $L_t\le\int f_t(m_R^{f_t}+m_S^{f_t})$，故 $-L_t'\ge L_t^2/M_t$，从而 $L_t\le C/(1+t)^2$。

$T_R,T_S$ 在固定两张网上只读有限多个格胞积分，对 $f$ 弱星连续。用有理小立方的占比逼近，$b\mathbf1_A$ 在 $\mathcal B$ 内弱星稠密。故 $d(R,S)$ 也控制每个 $f_t$ 上的同向差。在 (5) 第一式代入 (4) 并积分到 $T$，得
$$
  (P_R-P_S)(f)\le
     T d(R,S)+C/(1+T)^2+C\big(u_R^2/R^3+1/u_S\big).
$$
余项积分用 $2\theta>1$。取 $T=d^{-1/3}$ 即 (3)，$d=0$ 时送 $T$ 到无穷。

## 单向比较的严格性

取两格都趋零的收敛列。由[计数稿 (5)](count.md#传到切线)、$\mathcal B$ 的弱星序列紧性和上述稠密性，
$$
  d(R,S)\longrightarrow
     \max_{f\in\mathcal B}[\mathcal E_X(f)-\mathcal E_Y(f)]_+,
      \qquad \mathcal E_X(f)=\int f(m_X^f)^2 .                      \tag{6}
$$
内侧连续性按同一 Wick 展开。若右侧为零，由 (3) 得 $P_X(f)\le P_Y(f)$ 于 $\mathcal B$。取小正倍数处的二阶导数，得 $K_X[g,g]\le K_Y[g,g]$ 对一切有界非负 $g$ 支在 $D$ 内成立。定标 (1) 使其中两枚方差和压强分别取等。对方差在 $\rho$ 和 $\rho+v$ 上各加减任一紧支 $D$ 内实光滑窗的小倍数，得
$$
                 (K_Y-K_X)*v=0\quad\text{于 }D .
$$
两核均平移不变且在离开原点时实解析，故左侧在中心闭半盒之外实解析。因该外域连通且与 $D$ 有开交，左侧在全空间为零。以温和分布作 Fourier 变换，用 $\widehat v$ 在每个紧集无零点得到 $K_Y=K_X$。最后 $P_X(\rho)=P_Y(\rho)$，且 $\rho$ 在 $D$ 内的每个紧集都可向任意实光滑方向作充分小的正负扰动，仍留在 $\mathcal B$。这正是[同二点的局部压强极值 (1)](../../20261211-tangent-uniqueness/rigidity/order.md#结论)排除的情形，除非两律相同。应用该稿时可以再用共同的高斯方差改同一单位。反向由 (6) 直接成立。

若 $X,Y$ 不同，两个方向各用一次 (6)，再取固定掩码的充分好逼近，即得两份严格反向见证。用[全实格距传递](../shear/complete.md#回到所有正实格距)（`3bd4cb14e051`）的紧性及矩上盖，任两条实际切线的实现列可交错取得 $S/R\to\infty$。故 (2) 右侧给单点切线集，按 $z(a)=u_{1/a}$ 在题面原格和上取得非零全弱极限与同一律的全部混合矩收敛，格胞与格站差由 [mesh](../../20261211-tangent-uniqueness/transport/mesh.md) 消去。若另一个确定正单位沿某列有非零弱极限，则单位之比不能有趋零或趋无穷的子列，前者给零律，后者由固定窗方差一致正与 Wick 四阶上盖破坏紧性。取比值的任一收敛子列即可给正常数倍。反向 C 使 (1) 单位下全部非零弱切线相同，从而 (6) 的值恒为零。没有使用纯幂定标或消漂链。尚未获得 (2) 右侧的上盖。
