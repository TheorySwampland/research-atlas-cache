# 正反二次相位对角联络的指数约束

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用[相位伴随 (2)](chirp.md)、[局部向量 (1)](../interior.md)及各自候选前提。只取 $B>0$ 的二原子分支，并假设两相位 $H_i$ 有局部普通代表。由[预解式 (2)](resolvent.md)，若任一离零有号带有有限能量下极限，普通代表即存在。无需假设[标记稿 (1)](mark.md)的加权可积性。

## 结论

记 $T=iC$，$c$ 为使 $Z=c/\lambda$ 的角向量，$t_0=Tc$ 为局部普通代表，$R_\theta=r_\theta/\lambda^2$，$R_\lambda=r_\lambda/\lambda$。对任一实 $\eta\in C_c^\infty(0,\pi)$，$\|\eta c\|=1$，令
$$
        t=\|T(\eta c)\|,\qquad b=\|\eta r_\theta\|.
$$
存在绝对常数 $c_*>0$，使
$$
       \boxed{\qquad
                  t\log(2+b)\ge c_* .
            \qquad}                                                 \tag{1}
$$
特别当 $t$ 很小时，$b$ 必须按 $1/t$ 的指数增长。单用预解式稿 (1) 中的互项常数只给 $tb\ge1/2$。在 $t\to0$ 的任一列上还有
$$
            \liminf t\log(2+b)\ \ge\ \pi/4 .                        \tag{1a}
$$

令 $d\omega$ 为 $c$ 的角平方测度，$\tau=d\nu_{t_0}/d\omega$。如[标记稿的局部绝对连续性](mark.md#小权重端的角积分)，该密度局部存在，只需局部普通代表。则对某个绝对 $c_1>0$，
$$
 \boxed{\begin{aligned}
     \int_K \exp(c_1/\sqrt\tau)\,d\omega&<\infty
                                  &&(K\Subset(0,\pi)),\\
     \int_{\{\tau\le1/4\}}\exp(c_1/\sqrt\tau)\,
                         \frac{d\omega}{\sin\theta}&<\infty
                                  &&\text{若另有标记稿 (1)} .
 \end{aligned}}                                                      \tag{2}
$$
该结论未排除 $\tau$ 在两端接近 $1/2$。

## 自旋的反向读数

令 $R\ge2$，记
$$
      U_R^\pm=e^{\mp i\pi/4} e^{\pm iR H}
                            \mathcal U_{2R} e^{\pm iR\kappa},
                     \qquad H=M^2 .
$$
正号即相位伴随稿的 $T_R^*$。取实 $\xi(\lambda)=C_0\lambda^2e^{-\lambda^2}$，$C_0>0$ 使其在 $d\lambda$ 的二次范数为一，写
$$
         u_n=\xi(\lambda)e^{in\theta}\eta(\theta)c,\qquad
                              n=1,2,\ldots .
$$
两种符号均有
$$
        J U_R^\pm u_n
           = U_R^\pm\!\left(\pm\Lambda B_\theta u_n+
                                           \frac{1}{2R}J u_n\right).
                                                                    \tag{3}
$$
用相位伴随稿 (4) 将 $R$ 换成 $\pm R$ 后再作同一个正伸缩即可。对径向 Gaussian 使用局部公式时先乘正长度紧窗。短端 $\xi=O(\lambda^2)$ 及其长度 Euler 导数同阶。质量平方的径向截断误差是 $O(1)$ 乘固定局部角向量，$J$ 的误差至多同阶，均限于趋零的过渡环。长端迅降。按闭图可去两端截断，乘过固定参数的二次相位后同样成立。

具体有
$$
 \begin{aligned}
      B_\theta u_n
           &=e^{in\theta}\big(-n\xi\eta c+
                          i\xi(\eta' c+\eta r_\lambda)\big),\\
      J u_n&=e^{in\theta}\big(Ju_0+
                      in(\xi'\eta c+\xi\eta r_\theta/\lambda)\big).
 \end{aligned}
$$
$u_0=\xi\eta c$。先固定 $R,\eta$ 令 $n\to\infty$，由 (3) 得
$$
     \limsup_{n\to\infty}
       \| n^{-1}J U_R^\pm u_n\ \pm U_R^\pm\Lambda u_n\|
                                               \le C(1+b)/R .
$$
令 $m_1=\int\lambda|\xi|^2 d\lambda>0,\ m_2=\|\lambda\xi\|_2$。在
$\langle J U_R^+u_n,U_R^-u_n\rangle=\langle U_R^+u_n,J U_R^-u_n\rangle$
中除 $n$ 取上述近似。两主项移动到同一侧后是
$\langle U_R^+\Lambda u_n,U_R^-u_n\rangle$ 及
$\langle U_R^+u_n,U_R^-\Lambda u_n\rangle$。
各自与 $m_1$ 相差至多 $m_2\|(U_R^+-U_R^-)u_n\|$。因此
$$
      m_1\le C(1+b)/R+
                      m_2\liminf_n\|(U_R^+-U_R^-)u_n\| .            \tag{4}
$$
所有常数只依赖已固定的 $\xi$。尤其没有角窗导数的费用留在 (4)。

## 径向演化

另一方面，
$$
      (U_R^+)^*U_R^-=i e^{-iR\kappa}e^{-iH/(2R)}e^{-iR\kappa}.
$$
沿 $0\le s\le 1/(2R)$，设
$$
     A=1+iR,\qquad d(s)=1+4iAs,\qquad
     v_s(\lambda)=C_0 d(s)^{-5/2}\lambda^2
                                   \exp\big(-A\lambda^2/d(s)\big).
$$
复幂从 $d(0)=1$ 连续选支。直接微分给
$$
 i\partial_s v_s=(-\partial_\lambda^2+2/\lambda^2)v_s,\qquad
       v_0=e^{-iR\lambda^2}\xi,\qquad \Re(A/d)=|d|^{-2}.
$$
置 $\eta_n=e^{in\theta}\eta$。由开坐标的质量公式，
$$
       H(v_s\eta_n c)
           =i(\partial_s v_s)\eta_n c-
                       \frac2\lambda(v_s'+v_s/\lambda)\eta_n t_0 ,
$$
撇号为长度微分。各项为普通向量，对固定 $R$ 沿紧 $s$ 段连续，去长度截断的理由同 (3)。故由变参数公式，
$$
 \left\| e^{-iH/(2R)}e^{-iR\kappa}u_n-
                                  v_{1/(2R)}\eta_n c\right\|
    \le 2t\int_0^{1/(2R)}
             \left\|\frac{v_s'+v_s/\lambda}{\lambda}\right\|_2 ds
                  \le C t(1+\log R) .                               \tag{5}
$$
确实长度范数至多 $C(|d|^{-2}+|A|/|d|)$，用 $\lambda/|d|$ 换元即可。在 $q=4Rs\in[0,2]$ 上，$|d|\gtrsim |1-q|+1/R$，积分给 (5)。

末端 $d(1/(2R))=-1+2i/R$，从上半平面到达。故
$$
      i e^{-iR\lambda^2}v_{1/(2R)}
         =C_0(1-2i/R)^{-5/2}\lambda^2
                       \exp(-\lambda^2/(1-2i/R)) .
$$
在长度普通范数中它与 $\xi$ 相差 $O(1/R)$。合 (5) 得
$$
           \|(U_R^+-U_R^-)u_n\|
                       \le C/R+C t(1+\log R)
                              \qquad\text{对每个 }n .
$$
与 (4) 合用，取 $R$ 为 $1+b$ 的充分大固定倍数即得 (1)。

## 小联络的系数

对 (4) 另作一次径向积分。用 $\xi_q=e^{-q\lambda}\xi$ 替代 $\xi$，$q\ge0$，记相应输入为 $u_{n,q}$，并置
$$
           z_n(q)=\langle U_R^+u_{n,q},U_R^-u_{n,q}\rangle .
$$
于是 $-z_n'(q)$ 正是 (4) 证明中两枚主项之和。保留未取极限的余项，用 (3) 中的显式微分式得
$$
  |z_n'(q)|\le
    \frac{\|\xi_q\|_2}R\big(\|\xi_q'\|_2+b\|\xi_q/\lambda\|_2\big)
    +\frac{C_\eta}n\|\xi_q\|_2
           \big(\|\lambda\xi_q\|_2+\|\xi_q'\|_2+\|\xi_q/\lambda\|_2\big).
$$
首项从 $J u_n$ 的 $in$ 系数得到，余项含固定角导数与其余局部普通代表。括号中的三个长度范数在 $q\ge1$ 时分别为 $O(q^{-7/2}), O(q^{-3/2}),O(q^{-3/2})$，且 $\|\xi_q\|_2=O(q^{-5/2})$。因 $z_n(\infty)=0$，积分给
$$
            \limsup_n|z_n(0)|\le C(1+b)/R .
$$

再看 (5) 对应的单位球面路径
$e^{isH}v_s\eta_n c$，它连接 $e^{-iR\kappa}u_n$ 与 $e^{iH/(2R)}v_{1/(2R)}\eta_n c$。在实 Hilbert 球面上两端夹角至多路径长度，可对路径与起点的实内积取反余弦后用 Cauchy 验证。该长度至多
$$
  2t\int_0^{1/(2R)}
       \left(3\|\xi/\lambda^2\|_2 |d|^{-2}
                               +2|A|/|d|\right)ds
                       \le 2t\log R+C t .
$$
首项用 $v_s/\lambda^2$ 的精确伸缩范数，次项用 $\|v_s\|_2=1$。为核算对数系数，$|d|^2=(1-q)^2+q^2/R^2$，故
$\int_0^2 |d|^{-1}dq=2\log R+O(1)$，由配方直接积分。再用末端 Gaussian 的 $O(1/R)$ 误差，得到
$$
             \arccos\big(\Re z_n(0)\big)
                           \le 2t\log R+C t+C/R .
$$
确实将末端替换成 $-i e^{iH/(2R)} e^{iR\kappa}u_n$ 后，实内积正为 $\Re z_n(0)$。取 $R=(2+b)/t$ 并先令 $n\to\infty$。当 $t\to0$ 时左端的下极限至少为 $\pi/2$，而 $t\log(1/t)\to0$，即得 (1a)。

## 从角窗到角密度

将 (1) 齐次化，在任一内紧段对 $\omega,\nu_{t_0},\nu_{r_\theta}$ 的和作光滑逼近，可将角窗换成小区间指标。由测度微分，对 $\omega$ 几乎处处
$$
          \sqrt{\tau}\,\log(2+\sqrt q)\ge c_*,
                  \qquad q=d(\nu_{r_\theta})_{\rm ac}/d\omega .
$$
此处只读 $\nu_{r_\theta}$ 关于 $\omega$ 的绝对连续部分，奇异部分不贡献其几乎处处导数。故 $\exp(2c_*/\sqrt\tau)\le C(1+q)$。这给 (2) 首行。若有标记稿 (1)，则
$$
     \int\frac{(\tau-1/2)^2}{\tau}\,\frac{d\omega}{\sin\theta}
             +\int\frac{d\nu_{r_\theta-t_0}}{\sin\theta}<\infty .
$$
在 $\tau\le1/4$ 上首项控制 $d\omega/\sin\theta$ 和 $d\nu_{t_0}/\sin\theta$。合第二项即可控制 $q\,d\omega/\sin\theta$，证 (2) 末行。

由 (1a)，(2) 中可取任意 $0<c_1<\pi/2$。具体先对归一化角窗，在 $t$ 充分小时有 $t\log(2+b)\ge c_1/2$，否则指数有统一上盖。再按同一测度微分取极限即可。

**界限。** (1) 限制在普通角向量上的补偿速度。尚未从实际角谱得到与 (1) 不相容的上盖。
