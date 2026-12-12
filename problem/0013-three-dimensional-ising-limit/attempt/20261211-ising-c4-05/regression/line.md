# 磁线窄窗在能带输入下的矩

**第三批，候选条件证明。** 固定实际切线，$A$ 为通常正能量，$\pi$ 为锐时面律，$P_N=\mathbf1_{A\le N}$。采用 t16v [整面强传递 (7)](../../20261211-tangent-uniqueness/fk/sharp.md)，t16w [点插入末节](../../20261211-conformal-locality/local/point.md)，06 [任意外场的协方差上盖](../../20261211-c4-06-exterior-response/information/kernel.md#协方差核上的几个界)用的原格 Ding–Song–Sun 输入和[严格滑动幂](../../20261211-conformal-locality/field/base.md)。估计受 t16x [面磁窗压强 (3)–(4)](../../20261211-ising-kac-fold/mirror/energy.md)启发。这里需要把窄窗分解后在每一档重新选择给定的高面。

## 结论

用 $x$ 为纵坐标，$y$ 为横坐标，$1/2<\beta<3/4$ 为滑动上幂，$\delta=\beta-1/2$。$\omega$ 为一维 Schwartz 函数，积分一，可有号。设 $\omega_r(x)=r^{-1}\omega(x/r)$。对固定有界区间 $I$ 中的 $f\in L^2(I)$，记
$$
               F_r=\xi(\omega_r\otimes f)
$$
为真面磁窗。纵窗中心可改为任一固定值。任意 $N\ge1$，$v=P_Nv$，$\|v\|=1$，$0<r\le1$，$1\le q<\infty$，有
$$
 \boxed{\qquad
       \|F_r\|_{L^q(|v|^2\pi)}
           \le C_{I,\omega} \|f\|_2
                       \big(N^{\beta/2}+\sqrt q\,r^{-\delta}\big).
 \qquad}                                                            \tag{1}
$$
特别地两条磁线各按宽 $r$ 取窄窗，作用于同一枚能带输入，乘积的普通二次范数至多
$C\|f_1\|_2\|f_2\|_2 (N^\beta+r^{-2\delta})$。此项仅用 (1) 在 $q=4$ 的情形与 Hölder。这里暂不要求两横窗互隔，下文去掉宽度时要加此条件。

## 给出一张高面

先取 $\omega$ 紧支，$f,\omega$ 实，$\|f\|_2=1$，$f$ 光滑。令 $Z=\xi(w_r\otimes f)$，$w_r$ 可取 $\omega_r$ 或 $\omega_r-\omega_{r'}$，$r/2\le r'\le r$。记 $\xi_s$ 为欧氏高度 $s$ 的整面，$m_s=E[Z\mid\xi_s]$，$0<s\le1$。则
$$
 \begin{aligned}
    E[\exp(z(Z-m_s))\mid\xi_s]&\le\exp(C z^2 r^{-2\delta})
                                               &&(z\in\mathbb R),\\
    \|m_s\|_\infty&\le C s^{-\beta},\\
    \|m_s\|_\infty&\le C r s^{-1-\beta}
                                       &&(\text{两窗的差}).
 \end{aligned}                                                       \tag{2}
$$
证明首式先取格近似并钉住高面。沿任意实倍数窗改场，条件协方差逐项非负且至多原零场二点，这是先删去钉住的站、用任意实场比较、再恢复原图。对数矩母函数的二阶导数因而至多为绝对窗的无场方差。归一后对实参数积分两次。可先在有限任意大自由宿主证明，再取极限。固定格距的整面条件期望可按原格反射 Markov 性取回，或先钉有限片再用鞅收敛。

固定 $r,s$ 送格距至零时，绝对窗的无场方差收敛到二点核的积分。用 $|w_r(x)|\le C r^{-1}\mathbf1_{|x|\le Cr}$，其上盖为
$$
 \begin{aligned}
  C r^{-2}\int_{|x|,|x'|\le Cr}
      \left(1+|x-x'|^{1-2\beta}\right)\,dx\,dx'
                            \le C' r^{1-2\beta}.
 \end{aligned}
$$
这里横向以 $L^2$ 的卷积上盖，$\int_\mathbb R(h^2+y^2)^{-\beta}\,dy=C_\beta |h|^{1-2\beta}$。$m_s$ 按整面强传递，因固定正距磁窗有共同高矩可先截断。对给定高面上的非负有界连续片柱作检验，联合收敛与 Fatou 给左侧指数矩的上盖。单调类及实参数的可数稠密子集即得首式。另两式用点插入的零、一阶位置导数，外部可取高面的任意可积测试。在每个 $y$ 处差窗纵向积分为零，故取一阶导数后有 $C r$ 的额外因子。横向只用 $\|f\|_1\le |I|^{1/2}$。

## 只在尾部换回能带输入

由 (2)，若 $B$ 为相应的均值上盖，则
$$
  \Pr\big(|Z|>B+\lambda r^{-\delta}\mid\xi_s\big)
                      \le 2 e^{-c\lambda^2}\qquad(\lambda\ge0).
$$
令 $w=e^{sA}v$，$\|w\|\le e^{sN}$。$v(\xi_0)=E[w(\xi_s)\mid \xi_0]$，故对**只读零面**的上述事件 $U$，
$$
       \int_U |v|^2\,d\pi
           \le E\big[|w(\xi_s)|^2\Pr(U\mid\xi_s)\big]
           \le 2 e^{2sN-c\lambda^2}.
$$
先以确定上盖 $B$ 代替条件中心很重要。原先以 $m_s$ 为中心的事件未必能用此式。阈值取 $\lambda=C\sqrt{sN}+h$，再按 $h\ge0$ 的高斯尾积分，得到
$$
     \|Z\|_{L^q(|v|^2\pi)}
               \le B+C r^{-\delta}(\sqrt{sN}+\sqrt q).
                                                                    \tag{3}
$$

## 逐档给定

令 $t=N^{-1/2}$，选
$$
              2\delta<\theta<1/(1+\beta).
$$
该开区间非空，因 $2\delta<1/2$ 而 $1/(1+\beta)>1/2$。在 $r\ge t$ 时对单窗用 $s=t$，(3) 给 (1)，因为
$t^{-\delta}\sqrt{tN}=t^{-\beta}$。若 $r<t$，从 $F_t$ 起按宽度每次减半，最后一步可取任一可比宽度，直至 $F_r$。对宽度从 $l$ 变到 $l'\in[l/2,l]$ 的一笔，置
$$
             d=l/t,\qquad s=t d^\theta .
$$
(3) 及 (2) 末行给
$$
 \|F_l-F_{l'}\|_{L^q(|v|^2\pi)}
     \le C\left[t^{-\beta}
              \big(d^{1-(1+\beta)\theta}+d^{\theta/2-\delta}\big)
                                  +\sqrt q\,l^{-\delta}\right].
$$
两个 $d$ 的指数严格为正，最后一项从最细档向回几何求和。三角不等式即给 (1)。复窗按实虚部，非光滑 $f$ 按 $L^2$ 逼近。后一逼近先在 $\pi$ 中由方差界识别，再由 (1) 传到所写的加权范数。

最后放宽纵窗至 Schwartz 函数。取实光滑单位分割 $1=\sum_{j\in\mathbb Z}\chi(x-j)$，$\chi$ 紧支。对每一枚平移到原点后的分块，不要求积分一，只要求两相邻宽度使用原样的同一纵窗形状。上述证明不变，常数至多乘该分块的上确界。各分块单独用 (1)，在最后的物理宽度 $r$ 上把中心放到 $rj$ 即可。上确界和可和，真面二次极限也相同。这给 Schwartz 情形，包括固定任一 $r$ 时的平移。

**边界。** 固定输入时 $r^{-\delta}$ 仍发散。未将未涂抹的磁线定义成真面随机变量。该估计供两端相异能带之间的矩阵元使用。
