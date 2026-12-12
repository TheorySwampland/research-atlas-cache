# 一枚外域与一种附加图样

使用[径向激活](activation.md)的候选输入，另用[立方的容斥](geometry.md#小立方的容斥)、[短对识别](geometry.md#比例的消去)。不需实解析延拓。主结论是一个单切线判据，最后接[首次退出](exit.md)取得 C 的全部量词。所列定号尚未在真实切线上证明。

只取一种基准激活 $E_1$，强度 $dr$。最近激活半径 $R$ 是参数一的指数变量，其余基准点对原点磁化没有影响。另一种图样 $D$ 可以是
$$
                E_C,\qquad E_C\cup A,
 \tag{1}
$$
其中 $C>0$ 有理，$A$ 为离原点有正距、互相分离、等大的有限枚有理闭坐标立方之并。记
$$
 \begin{aligned}
    M_X(R)&=m_X(E_R),\qquad B_X=\int_0^\infty e^{-R}M_X(R)\,dR,\\
    I_X^D(R)&=\int_0^\infty
                [m_X(E_R\cup rD)-M_X(R)]\,dr,\\
    U_X(D)&=\frac1{B_X}\int_0^\infty e^{-R} I_X^D(R)\,dR,\qquad
    V_X(D)=\frac1{B_X}\int_0^\infty (R-1)e^{-R} I_X^D(R)\,dR .
 \end{aligned}
$$
$m_X$ 是固定根的正磁化，单位为方差一。$U_X(D)$ 就是向基准 Poisson 过程另加一组强度 $\theta\,dr$ 的 $D$ 时，在 $\theta=0$ 的对数响应右导数。给定 $R$ 后只看 $r<R/d$ 的附加点即可，其中 $D\cap Q_d=\varnothing$。按新增点数展开，再由次模性以上述单点积分支配增量除以 $\theta$，即得这一解释。

$I_X^D$ 非负、连续、非减。非减性来自 GHS，因为随着 $R$ 增大，基准正钉只在移除，增加同一组钉的收益只能上升。又有
$$
             I_X^D(R)\lesssim_D R^{1-b}+R^{1-a},
$$
因为被积式由 $m_X(rD)\lesssim_D r^{-b}+r^{-a}$ 上盖。故
$$
             B_X V_X(D)=\int_0^\infty R e^{-R}\,d I_X^D(R)\ge0 .
$$
对每份图样，$U,V$ 在切线紧集上连续。这些结论也允许 $C$ 连续变化，先取 $C$ 在固定紧区间，再用同一上盖。

## 两项非负量之差

记 $\lambda_X$ 为基准激活的[单删斜率](activation.md#沿对数尺度的导数)。有
$$
 \begin{aligned}
   \lambda_X
       &=1-\frac1{B_X}\int_0^\infty R e^{-R}M_X(R)\,dR
         = U_X(E_1),\\
   U_X(E_C)&=\lambda_X/C,\\
   \left.\frac d{dt}\right|_{0} U_{T_t X}(D)
       &= V_X(D)-(1-\lambda_X)U_X(D).
 \end{aligned}
 \tag{2}
$$
确实换元 $s=e^{-t}$ 得
$$
 \begin{aligned}
     A_X(e^t)B_{T_t X}
            &=s\int_0^\infty e^{-sR}M_X(R)\,dR ,\\
     U_{T_t X}(D)
            &=\frac{s^2\int_0^\infty e^{-sR} I_X^D(R)\,dR}
                    {s\int_0^\infty e^{-sR}M_X(R)\,dR}.
 \end{aligned}
 \tag{3}
$$
首式求对数导数给 $\lambda$。$I_X^{E_C}(R)=C^{-1}\int_0^R [M_X(u)-M_X(R)]du$，积分得 (2) 前两行。再对 (3) 第二式求导即得最后一行。因 $U>0$，待定号的差也可除以它，化成一枚半径在两种权下的均值比较，
$$
    \frac{\int R e^{-R} I_X^D(R)\,dR}{\int e^{-R} I_X^D(R)\,dR}
       -\frac{\int R e^{-R}M_X(R)\,dR}{\int e^{-R}M_X(R)\,dR}
       -1.
 \tag{4}
$$
所有单重积分均在正半轴。两种权分别由加入一组正钉的增量和基准正钉的磁化给出。

## 沿一条轨道恢复场律

**命题。** 若某一条实际切线 $X$ 对每份 (1) 都有 $U_{T_tX}(D)$ 不随 $t\in\mathbb R$ 改变，则 $X$ 对全部方差一伸缩不变。

取 $D=E_1$。由 (2)，$\lambda$ 在轨道上恒为某个 $0<\Delta<1$。于是 (3) 首式等于 $s^\Delta B_X$。用正半轴 Laplace 变换的唯一性和连续性，得
$$
                M_X(R)=\frac{B_X}{\Gamma(1-\Delta)} R^{-\Delta}.
$$
再由 (3) 第二式及假设，
$$
                I_X^D(R)=
             \frac{B_X U_X(D)}{\Gamma(2-\Delta)}R^{1-\Delta}.
 \tag{5}
$$
这里所有被变换函数乘 $e^{-R}$ 后均可积。唯一性也可只在正整数 $s$ 取值，用 $e^{-R}$ 变元下的多项式稠密性。对 $C$ 的连续性使 (5) 对一切实 $C>0$ 成立。

固定一组 $A$，记
$$
          \phi(r,v)=m_X(E_v\cup r A)-M_X(v)\qquad (r,v>0).
$$
它对 $v$ 连续非减，$v$ 充分小时为零，$v\to\infty$ 时趋于 $m_X(rA)$。末项由 GHS 和远尾。引入正测度
$$
                    \eta(dr,dv)=dr\,d_v\phi(r,v).
$$
对每个 $C,R>0$ 有
$$
 \begin{aligned}
    \eta\{v\le R,\ v/r\le C\}
       &=\int_0^\infty\phi(r,\min(R,Cr))\,dr\\
       &= I_X^{E_C\cup A}(R)-I_X^{E_C}(R).
 \end{aligned}
 \tag{6}
$$
这是保留另一个外域截止 $C$ 的用处。右端按 (5) 为 $R^{1-\Delta}$ 乘只依赖 $C,A,X$ 的系数。在 $(v,v/r)$ 坐标中，(6) 的有限质量矩形确定整个测度，故对每个 Borel 集 $L$ 有
$$
                   \eta(hL)=h^{1-\Delta}\eta(L),
                              \qquad h>0 .
$$
投影到 $r$ 轴，边际正是 $m_X(rA)\,dr$。由连续性，
$$
                     m_X(h A)=h^{-\Delta}m_X(A).
 \tag{7}
$$
上述论证无须对 $m_X$ 的硬钉边界作形状微分。

另一方面 $m_X(h A)=A_X(h)m_{D_hX}(A)$。所以对任意 $h$，$D_hX$ 与 $X$ 的所有有限图样响应成同一正比例。在任意分离非零点组应用[小立方容斥](geometry.md#小立方的容斥)的一次、三次和所有高次，按[比例消去](geometry.md#比例的消去)得 $D_hX=X$。这里各点从一开始就可在全空间取有理位置，故不需要解析延拓。这证明命题，且 $A_X(h)=h^{-\Delta}$。

## 定号判据

在[首次退出](exit.md)的输入下，
$$
 \boxed{\quad
  \text{C}\quad\Longleftrightarrow\quad
     \forall D\text{ 如 (1)},\ \exists\epsilon_D\in\{-1,1\},\
     \forall X\in\mathcal K,\quad
      \epsilon_D\,[V_X(D)-(1-\lambda_X)U_X(D)]\ge0 .
      \quad}
 \tag{8}
$$
方向可逐图样选择。若每份图样成立，$t\mapsto\epsilon_D U_{T_tX}(D)$ 均为有界非减函数。在同一轨道的任一端点集上，各读数都恒定，因端点集伸缩不变，命题给每个端点都有尺度律。若 $X$ 非固定，至少一份图样的读数非常数，故其两个端值严格有别。取图样的可数枚举 $D_j$，置
$$
              d_0(X)=\sum_{j\ge1}2^{-j}\epsilon_{D_j}
                         \frac{U_X(D_j)}{1+\max_Z U_Z(D_j)} .
$$
这是连续量，且负端的值严格小于正端的值，满足[退出稿 (1)](exit.md)。由此得 C。反向由全律唯一得所有切线固定，(2) 第三行恒为零，即两侧方向均可。

目前仅有 GHS 给 $V\ge0$，以及 $0<\lambda<1$ 和 $U>0$。它们不能确定 (2) 最后一行的符号。特别地，(8) 还没有在给定原格上得到证明。
