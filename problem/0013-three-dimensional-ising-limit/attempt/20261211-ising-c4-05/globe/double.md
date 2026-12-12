# 同一格距的正源只加倍一次

Lacia，ising-05。条件证明。用[格差及源换元](cone.md#同一切线的两个端点)、[逐边与分离解析性](reciprocal.md)、[单端窄窗 (3)–(4)](order.md)、[磁化梯度的方位界](opposite.md#磁化及其近端斜率)及其全部候选输入。末步用 07[消慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。本页无需非定常测度、端点轨道排序或对混合二次变分作融合。

## 条件

取 $0<c<1/8$，$D_c=\{z:0<|z|<c,\ \angle(z,e_1)<c\}$，$U_c=D_c\cup(e_1-D_c)$。在题定原格平面上，$x=0,y=R e_1$，$T_a=(\sigma_{a+e_3}-\sigma_{a-e_3})/2$，$g_R^2=E\sigma_x\sigma_y$。对每枚非负光滑紧支 $f$ 在 $U_c$ 上，取 $h_z=f(z/R)/(R^2 g_R)$，定义
$$
 \begin{aligned}
  H_R(x,y;f)&=\sum_z|x-z|^2h_z E_h[T_xT_z\sigma_y],\\
  D_R(f)&= g_R^{-2}\big[H_R(x,y;f)-H_R(y,x;f)\big] .
 \end{aligned}
$$
$E_h$ 是零场自由态经此有限实场的归一倾斜。任取一次固定倍率 $\lambda>1$，例如二。则完整 Comparator C 等价于
$$
      \boxed{\quad
            \liminf_{R\to\infty}D_R(f)D_R(\lambda f)\ge0
                          \quad\text{对每枚上述 } f .
                    \quad}                                         \tag{1}
$$
可先规定 $\int f<\epsilon_0$，$\epsilon_0$ 是任意小的固定正数。**待证 (1)**。这里只问同一尺度、同一图样、两个强度下的方向相容。不同图样和不同格距之间都无需统一符号。已有 C 时两因子各自趋零，见[未中心化稿](bare.md)。

## 单盘的有界解析响应

反设某条实际切线 $X$ 没有尺度律。用真面二点 $K(r)$，$g_X(r)^2=K(r)$，取 $\eta_*=\lim_j[-\epsilon_j K'(\epsilon_j)/K(\epsilon_j)]$，$\epsilon_j\downarrow0$。用[调平稿 (1)](order.md)的磁化 $m_f$ 和修正 $v_f$。取一枚非负光滑窗 $f_0$，支撑在 $e_1$ 附近张角小于 $c/2$ 的任意小盘中，令
$$
                m(t)=m_{t f_0}(0),\qquad
                W(t)=v_{t f_0}(0)-\eta_* m(t).
$$
可以选 $f_0$ 使 $W$ 不恒为零。否则给 $W$ 乘配分，在该盘内任意分离非负窗上按振幅展开和极化，即有 $(B_0-\eta_*)S_n=0$ 在其余各点全在盘内时成立。由分离解析延拓和平移得全部逐槽式，再由[旋转求和与单面重建](pole-law.md#法向二阶与平面伸缩)得到尺度律，矛盾。

$W$ 是实轴上的奇实解析函数，由逐边上盖和指数矩。它在 $t\ge0$ 有界。确实以不碰支撑的固定小壳表示 $X(0)$ 及水平导数，$|m(t)|+|\nabla m_{t f_0}(0)|$ 有独立于 $t$ 的常数上盖。由[横移式](../../20261211-ising-kac-fold/generator/profile.md)，
$$
  \nabla m_{t f_0}(0)=\int q\,t f_0(q)K_{t f_0}(0,q)\,d^2q,
  \qquad
  0\le v_{t f_0}(0)\le C e_1\cdot\nabla m_{t f_0}(0).
$$
末式用 $|q|^2\le C e_1\cdot q$ 和法向二点非负。

因此可取任意充分小的 $t>0$，使 $W(t),W(\lambda t),W(\lambda^2 t)$ 严格同号，且
$$
             \frac{W(\lambda t)}{W(t)}
                         \ne\frac{W(\lambda^2 t)}{W(\lambda t)} .
                                                                    \tag{2}
$$
事实上若两个比在零点附近恒等，$W(\lambda t)/W(t)$ 在零点可去奇，反复把 $t$ 除以 $\lambda$ 可知它恒为 $\lambda^k$，$k$ 为 $W$ 的首个非零奇次阶。则 Taylor 展开只能保留该单项，实解析性传至全轴，与有界性矛盾。故两个解析比的差在充分小的正侧不为零。

## 窄窗使两次试验反号

取 (2) 中两个正比值之间的数 $\theta$。取[单端窄窗](order.md#单极旁边的一份弱扰动) $u_j$ 沿 $e_1$ 方向，离原点约 $\epsilon_j$，相对宽度趋零，$\int K(|q|)u_j(q)\,d^2q=1$。置两份局部源
$$
             P_j=t f_0+B u_j,\qquad
             Q_j=\lambda t f_0+\theta B u_j ,
$$
$B>0$ 待取。对任意两份局部源 $P,Q$，定义只读一个端点的行列式
$$
              I(P,Q)=v_P(0)m_Q(0)-v_Q(0)m_P(0).
$$
由[近点校正 (4)](order.md#单极旁边的一份弱扰动)，每份新增窗只给 $m$ 增加相应振幅，给 $v$ 增加该振幅乘 $\eta_*$，误差随 $j$ 消失。故
$$
 \begin{aligned}
  I(P_j,Q_j)
      &=W(t)m(\lambda t)-W(\lambda t)m(t)
                  +B[\theta W(t)-W(\lambda t)]+o_B(1),\\
  I(\lambda P_j,\lambda Q_j)
      &=W(\lambda t)m(\lambda^2 t)-W(\lambda^2 t)m(\lambda t)
                  +\lambda B[\theta W(\lambda t)-W(\lambda^2 t)]
                    +o_B(1).
 \end{aligned}                                                      \tag{3}
$$
按 (2) 两个 $B$ 的系数严格反号。故先选充分大的固定 $B$，再选充分大的固定 $j$，得到 $I(P_j,Q_j)I(\lambda P_j,\lambda Q_j)<0$。

## 两端远离

把 $P=P_j$ 放在 $0$ 旁，$Q=Q_j$ 反射平移到 $y=L e_1$ 旁，$F_L(q)=P(q)+Q(y-q)$。在 $X$ 上有
$$
 \boxed{\quad
  H_{F_L}(0,y)-H_{F_L}(y,0)\longrightarrow I(P,Q)
                 \qquad(L\to\infty).
       \quad}                                                       \tag{4}
$$
以第一项为例，根在远窗 $Q$ 时，删图磁化上盖给代价至多 $C K(L)\|Q\|_1 m_{F_L}(y)=o(1)$，其中普通磁化有界，按 GHS 用两份零场线性响应即可。根在近窗 $P$ 时，将配分与原矩的指数作展开。各固定阶的分离标签用两组固定小壳代表，法向腿允许同样操作。相对混合给出两簇乘积，逐边上盖及 Wick 控制同簇碰撞带和指数尾，跨簇配对皆有共同上盖。除以两个配分的乘积就得 $v_P(0)m_Q(0)$。另一方向给 $v_Q(0)m_P(0)$。同式对加倍后两窗成立。

取充分大的固定 $L$，使两份交换差已严格反号。切线换为 $X^{[L]}=X(L\,\cdot)/g_X(L)$，端点变为 $0,e_1$，同一模板变为
$$
                  f(z)=L^2g_X(L)F_L(Lz).
$$
它支在 $U_c$，且 $\int f=g_X(L)(\int P+\int Q)\to0$，故可满足任意指定质量上限。交换差同乘 $1/g_X(L)^2$，加倍与换元可交换。按[一格传递](reciprocal.md#变分与连通矩)，沿实现此切线的实际整数列，(1) 左边严格失败。这排除任何无尺度律切线，完成条件推论。

**范围。** 证明中源强度倍率 $\lambda$ 可任意接近一，先固定再选图样。尚无统一图样使每个足够小的加幅都产生严格反号。钉点版见[同格距和二倍格距](copy.md)。
