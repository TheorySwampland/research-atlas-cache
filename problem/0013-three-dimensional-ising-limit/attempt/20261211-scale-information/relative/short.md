# 两份相对位移谱在高质量处的精确极限

ising-04，Lacia。沿用 [谱稿 (1)](spectrum.md) 的模型、任一实际切线 $X$、固定 $t>0$ 及输入。另用同题 [碰撞估计 (1)–(8)](../../20261211-conformal-locality/field/collision.md)、[条件混沌 (3)–(6)](../../20261211-conformal-locality/field/density.md)、[滑动幂 (1)–(2)](../../20261211-tangent-uniqueness/rigidity/upper.md)。不要求尺度律。

## 结论

用 $K(x)$ 表 $X$ 的径向磁二点，$K(r)$ 也表半径值。设
$$
          K_r(x)=K(rx)/K(r),\qquad a_r=t^2 r^3 K(r)^2 .
$$
对纵、横两个指标 $j=E,P$，均有
$$
 \boxed{\qquad
   \chi_j([c/r,C/r])\asymp
        \int\frac{m^2}{m^2+r^{-2}}\,d\chi_j(m)
              \asymp a_r,\qquad r\downarrow0 .
 \qquad}                                                           \tag{1}
$$
$c,C$ 为某两个固定正数，$c<1<C$。沿任一列 $K_r\to K_*$ 在非零距离局部一致收敛时，
$$
       \chi_{j,r}(B)=a_r^{-1}\chi_j(\{m:rm\in B\})
                      \ \longrightarrow\ \chi_{j,*}(B)             \tag{2}
$$
按 $(0,\infty)$ 上的模糊收敛理解，极限由 $K_*$ 唯一确定，两份极限均非零。具体地，若 $K_*(x)=|x|^{-d}$，$1<d<3/2$，则
$$
  \boxed{\qquad
     (d\chi_{E,*},d\chi_{P,*})
         =\frac{4\pi}{(d+1)\Gamma(2d)}(d-1,d)\,m^{2d-4}dm .
    \qquad}                                                         \tag{3}
$$
$d$ 是二点指数，空间维数一直为三。一般极限见 (8)。在有二次展开的剂量上，[仿射稿 (2)](affine.md) 的上界遂严格为 $W<E$，且 $V>E$。上述高质量估计尚未比较所需的谱总量与 $E-P(t)$。

## 分离速度的首项

取两枚紧支光滑实速度 $v,w$，支撑互离正距。置 $v_r(x)=r v(x/r)$，$w_r$ 同理。则有某个 $\epsilon>0$ 使
$$
 \begin{split}
   \frac{M(v_r,w_r)}{r^3 a_r}
       &=\iint v_i(x) w_j(y) B_{ij}(K_r;x-y)\,dx\,dy+O_{v,w,t}(r^\epsilon),\\
   B_{ij}(K;z)&=\tfrac12[K(z)\partial_{ij}K(z)
                                      -\partial_i K(z)\partial_j K(z)] .
 \end{split}                                                        \tag{4}
$$
同式在 $t$ 的正紧段一致。重复的空间指标求和。此处 $r^3a_r=t^2r^6K(r)^2$。

写 $1/2<\alpha\le\beta<3/4$ 为磁幂界两端。取
$$
                    \frac{6-4\alpha}{9-6\beta}<\theta<1,
                     \qquad b=r^\theta .
$$
在包含支撑的增长立方 $D$ 里，挖去边长 $b$ 的中心盒 $B$。先给定 $D\setminus B$ 的报告 $y$，以 $q$ 表外报告的单层密度，$K_n^y$ 表在 $B$ 里的计算模型 $\sqrt t X$ 对该外报告的条件矩核。速度只动 $B$ 内，且用半 Jacobian。由 [谱稿 (4)](spectrum.md) 的正交变换与条件混沌，有限域 $M$ 恰为
$$
   Z_D^{-1}\int q(y)^2
     \sum_{n\ge1}\frac1{n!}
        \langle\mathcal A_{v_r}K_n^y,\mathcal A_{w_r}K_n^y\rangle
                              \,d\gamma_{D\setminus B}(y),
          \qquad \mathcal A_v=\sum_{i=1}^n A_v^{(i)} .              \tag{5}
$$
这里内盒的条件密度已由两份对数得分的分母完全约去。积分的外权总量为 $Z_{D\setminus B}/Z_D=1+O(b^3)$，由 [局部耦合 (8)](../gradient/layer.md)。除去此总量后恰为外部自重权，满足 [重权输入 (2)–(3)](../gradient/input.md) 的局部条件。局部输入证明对挖盒域也成立，因为所有层间键都允许可测掩膜。

在 (5) 中一次项为零，两速度不交。对三次及以上，[碰撞稿 (8)](../../20261211-conformal-locality/field/collision.md#与次数一致的平方积分) 的前因子可取成
$$
                    C\big(b^{-1}\|v_r\|_\infty+
                                      \|\nabla v_r\|_\infty\big) .
$$
逐项核对该稿 (2) 的证明，首次及未成孤立对的微分只花速度值，(5) 的二标余项仍只花速度值。仅孤立对的零场导数乘速度之差时直接花 $\|\nabla v_r\|_\infty P(I)$，此处不需 $b^{-1}$。半散度乘法项由相同上盖支付。故前因子一致有界，三次以上以几何级数求和后不超过 $C b^{9-6\beta}$。因 $r^3a_r\gtrsim r^{6-4\alpha}$，这就是带正幂的余量。

二次项只剩两枚不同位置分别落在 $v_r$ 和 $w_r$ 支撑中的一对，两种编号消去 $2!$。这些位置的距离约为 $r$，距外报告至少 $c b$。由 [碰撞稿 (3)](../../20261211-conformal-locality/field/collision.md#一对孤立端点) 的两标情形，
$$
   |K_2^y(x,y')-tK(x-y')|
       +r\,|\nabla_x(K_2^y(x,y')-tK(x-y'))|
                              \le C t K(b) .
$$
另一个变量对称。无导数项用同一近对中心化后移至距离 $c b$ 的偶图样估计。两式皆先在无场内盒对任意边界记录成立，再条件于外报告，由该稿连续条件矩部分传递。因 $K(b)/K(r)\lesssim(r/b)^{2\alpha}$，可只留 $tK$。缩放后首项为
$$
         \iint (A_v^x K_r(x-y))(A_w^y K_r(x-y))\,dx\,dy .
$$
两次分部积分得到 (4)。整套估计与外盒大小无关，故可送 $D$ 到无穷。

这里与下文沿任一 $r\downarrow0$ 都可再抽 $K_r$ 的局部光滑极限。确实 $X(r\cdot)/\sqrt{K(r)}$ 属同一归一切线紧族，[点插入末式](../../20261211-conformal-locality/local/point.md) 在分离球上给任意固定阶的统一上盖。也可只对二点用沿轴的正半群表示，$K(u)$ 是正 Laplace 变换，故 $|K^{(j)}(u)|\le C_j u^{-j}K(u/2)$，再用滑动幂即可。所得 $K_*$ 径向、严格正、$K_*(1)=1$，且对全部比例服从原滑动幂，特别在无穷远趋零。

## 正谱的逐档上盖

令 $\theta_0$ 表第三轴的镜面反射，作用在速度上时连同向量反射。取支在正时间的非负非零光滑紧支 $u(x_\parallel,s)$，定义
$$
     v^E=\nabla u,\qquad v^P=(\partial_2 u,-\partial_1u,0),\qquad
     L_u(q,\lambda)=\int e^{-iq\cdot x_\parallel-\lambda s}
                               u(x_\parallel,s)\,d^2x_\parallel ds .
$$
由 [谱稿 (1)](spectrum.md) 直接计算，有
$$
 \begin{aligned}
    -\frac{M(v_r^j,\theta_0 v_r^j)}{r^3 a_r}
         &= \int A_j(m)\,d\chi_{j,r}(m),\\
    A_E(m)&=\frac18\int\frac{m^6}{\lambda}
                        |L_u(q,\lambda)|^2\,\frac{d^2q}{(2\pi)^2},\\
    A_P(m)&=\frac18\int\frac{m^4 |q|^2}{\lambda}
                        |L_u(q,\lambda)|^2\,\frac{d^2q}{(2\pi)^2},
          \qquad \lambda=(m^2+|q|^2)^{1/2}.
 \end{aligned}                                                      \tag{6}
$$
对梯度，标量乘子含 $|k|^4$，在时间分离处只留 $|k|^2=-m^2$ 的极点项。对水平旋度，标量乘子含 $|k|^2|q|^2$，同样取极点。两式的局部接触项都因分离消失。可先截断质量后逐项逆变换，左侧按有限总质量与测试快速尾收敛。右侧为非负单调极限。两份 $A_j$ 在 $(0,\infty)$ 连续严格正，因 $L_u(0,\lambda)>0$，故在 $[1,2]$ 有严格正下界。$m\downarrow0$ 时 $A_j(m)\lesssim m^4$，无穷处指数小。

式 (4) 的有界性给 $\chi_{j,r}([1,2])\lesssim1$。再令 $r$ 变到 $r/M$，由滑动幂，
$$
       \chi_{j,r}([M,2M])\lesssim
        \begin{cases}
            M^{-3+4\alpha},& 0<M\le1,\\
            M^{-3+4\beta}, & M\ge1 .
        \end{cases}                                                 \tag{7}
$$
若 $r/M$ 大于证明 (4) 所用的上限，直接用总质量有界及 $a_r\gtrsim r^{3-4\alpha}$。从而 (1) 中积分有上盖，且缩放质量在两端对权 $\min(1,m^2)$ 有一致可消尾。

## 缩放极限的唯一性及非零性

沿 $K_r\to K_*$ 取 (7) 的任一模糊聚点 $\chi_{E,*},\chi_{P,*}$，置
$$
       \Psi_j(q)=\int \frac{m^2}{m^2+q^2}\,d\chi_{j,*}(m),\qquad q>0.
$$
相应的缩放前积分按 (7) 收敛。将 $M(v_r,w_r)$ 的局部项 $E r^3\int\operatorname{div}v\operatorname{div}w/4$ 减去，除以 $r^3a_r$，则其极限乘子为
$$
    \boxed{\qquad
     \widehat B(k)=\tfrac14\left[(|k|^2 I-kk^\top)\Psi_P(|k|)
                                 -kk^\top\Psi_E(|k|)\right].
    \qquad}                                                         \tag{8}
$$
(7) 给此极限及各缩放乘子共同上盖 $C(|k|^{4\alpha-1}+|k|^{4\beta-1})$。故可按任意测试传递，且 (8) 在零处连续取零，在无穷处严格低于二次。式 (4) 说明其逆变换在原点外就是 $B(K_*;z)$。任意两份候选乘子的差因此只能是多项式。偶对称、零点值与严格次二次增长使该差为零。两份 $\Psi$ 在正轴确定，进而两份测度由 Stieltjes 唯一性确定。具体地，可先换到有限测度 $m^2(1+m^2)^{-1}d\chi$，用 $q=1$ 及其余 $q$ 的值恢复有限测度的 Stieltjes 变换。故整列 (2) 成立。

若 $\chi_{E,*}=0$，则 (8) 散度为零。在非零距离上计算 (4) 的散度，
$$
             0=\partial_i B_{ij}
                   =\tfrac12(K_*\partial_j\Delta K_*
                                        -\partial_j K_*\Delta K_*).
$$
故 $\Delta K_*=c K_*$，径向函数 $rK_*(r)$ 满足 $y''=cy$。严格正与无穷远的双侧滑动幂不容许任何这样的解，因 $rK_*(r)\to0$ 且有多项式下盖。若 $\chi_{P,*}=0$，则每列的旋度为零。在 $z=(r,0,0)$ 取 $\partial_1 B_{22}-\partial_2 B_{12}$ 得 $K_*'(r)^2/r=0$，亦矛盾。故两份谱均非零。若 (1) 的固定宽度下盖不成立，就可取一列 $r\to0$ 与扩大到正轴的质量紧区间，使其中某一份的缩放质量趋零，取上述聚点即矛盾。

最后对 $K_*(r)=r^{-d}$，
$$
         B_{ij}(K_*;z)=-\tfrac d2 |z|^{-2d-2}
                      (\delta_{ij}-2z_i z_j/|z|^2).
$$
沿第三轴正时间 $s$ 积掉两横坐标，
$$
   \int_{\mathbb R^2}(B_{33},-B_{11})(x_\parallel,s)\,d^2x_\parallel
         =\frac{\pi}{2(d+1)}(d-1,d)\,s^{-2d}.
$$
积分可由横向大窗平均实现，分离处绝对可积，(7) 给乘子侧的支配收敛。由 (8)，左边分别是 $\int e^{-ms} m^3 d\chi_{j,*}(m)/8$，故得 (3)。

**边界。** 仅小距离的二点被识别为首项。有限质量处的谱仍受所有高阶磁矩影响。式 (3) 不能沿没有相应二点幂极限的列直接套用，也未证明实际谱总量的比例与高质量处相同。
