# 真实均匀升温的相关长度与热臂标度

令 $q_s=G_{\beta_c}(0,\lfloor s\rfloor e_1)$，$\mathcal T_s=s^3p_s$，$p_s=P(1,s)$。[输入 (1)–(3)](input.md)与原格全正臂上盖之外，本证明另依赖[单外键热差 (1)](cell.md)，见 t16w 的候选原稿。**未假设任何场律收敛、临界指数存在或尺度协变。**

**条件候选。** 固定 $0<t_-<t_+<\infty$。对充分大的 $R$ 与 $t_-\le t\le t_+$，取最近邻齐次模型的
$$
                \beta=\beta_c-\frac{t}{\mathcal T_R}.
$$
则存在只随该区间与输入常数改变的 $0<c<C<\infty$，使
$$
 \boxed{\quad
 \begin{aligned}
      c q_{1\vee |z|_\infty}\le G_\beta(0,z)
          &\le C q_{1\vee |z|_\infty} && (|z|_\infty\le R),\\
      c q_R e^{-C |z|_\infty/R}\le G_\beta(0,z)
          &\le C q_R e^{-c |z|_\infty/R} && (|z|_\infty\ge R).
 \end{aligned}
 \quad}
 \tag{1}
$$
特别是轴向指数相关长度 $\xi(\beta)\asymp R$，全磁化率 $\chi(\beta)\asymp R^3 q_R$，二阶矩相关长度也可比于 $R$。这将[温度窗口](../20261211-tangent-uniqueness/scale/thermal-window.md)的块响应量级变为长距指数衰减的实际长度。在 $t=\beta_c-\beta\downarrow0$ 的另一种记法下，
$$
              t\,\xi(\beta)^3 p_{\xi(\beta)}\asymp1.
 \tag{2}
$$
因相邻二幂的 $\mathcal T$ 可比、$\mathcal T_R\to\infty$，只需取首个 $\mathcal T_R\ge1/t$ 的二幂再用 (1)。式 (2) 不是振幅极限。

## 先取小的固定强度

以下先令 $R$ 为大二幂，$0<\tau\le\tau_0$ 固定小，齐次比较图的逆温 $\beta_*=\beta_c-\tau/\mathcal T_R$，写 $a(n)=G_{\beta_*}(0,ne_1)$。有
$$
                          a(R)\ge c q_R .
 \tag{3}
$$
为证，取两枚固定非负非零连续磁窗，支撑相距至少两个物理单位，处于同一有界盒，取 $u_R=g_R^{-1}$。临界混合二阶矩有固定正下界，由[反射比较 (2)](surface.md)和磁幂得出。先只在 $KR$ 盒内升温。相对于全空间升温的误差可按[截断代价 (3)](hot.md)及 GKS 统一高阶矩任取小，先固定充分大的 $K$。再选 $\tau_0$ 小，按[配对估计 (2)](pair.md)的零点附近解析界，截断模型的混合二阶矩仍有正下界。上盖由[面分隔稿 (2)](surface.md)的坐标反射给 $C a(R)/q_R$。这不使用任何极限律。

## 周期排列的临界内盒

保留粗格 $R\mathbb Z^3$ 的全部立方对称。在每个粗胞的中心 $o=R(k+\tfrac12(1,1,1))$，$k\in\mathbb Z^3$，只对半径 $R/20$ 盒内的键减去 $\theta/\mathcal T_R$，$0\le\theta\le\tau$。其它键仍取临界值。记其自由态为 $G_\theta^{\rm per}$，写
$$
      h_\theta(n)=q_R^{-1}G_\theta^{\rm per}(0,nRe_1).
$$
按 GKS 和临界磁幂，
$$
          \frac{a(nR)}{q_R}\le h_\theta(n)
              \le\frac{q_{nR}}{q_R}\le C n^{-2\alpha}
                    \quad(n\ge1).
 \tag{4}
$$
该图对[反射比较](surface.md#反射比较)中的全部粗格镜面不变，故其中的轴向夹逼也在粗格上适用。对任一中心只恢复本中心至临界，$Q_{\lfloor0.9R\rfloor}(o)$ 内即无改动。于是[单胞比较 (2)](cell.md)可以对这个中心的偏导逐个调用。选 $\tau_0$ 同时不超过该稿的 $\theta_0$。

## 在许多平行线上求和

取二幂 $n\ge32$，$x=0$，$y=nRe_1$。令
$$
 \mathcal A_n=\{\theta\in[0,\tau]:
                   h_\theta(n/4)\ge \rho\, h_\theta(n/2)\},
                    \qquad 1<\rho<2^{1/2}.
$$
有
$$
 \boxed{\quad
     \log\frac{h_0(n)}{h_\tau(n)}
           \ \ge\ c_\rho n^2 \int_{\mathcal A_n} h_\theta(n)\,d\theta .
       \quad}
 \tag{5}
$$
具体地，取 $w=(w_2,w_3)$ 为整数、$|w|_\infty\le n/32$。在粗格线 $z_j=R(j,w_2,w_3)$ 上，$n/8\le j\le7n/8$，记
$$
   U_j=G_\theta^{\rm per}(x,z_j)/q_R,\qquad
   V_j=G_\theta^{\rm per}(y,z_j)/q_R .
$$
$V_j\ge h_\theta(n)$，因为所有点距 $y$ 的粗格一范数不超过 $n$。在 $\mathcal A_n$ 上，起点 $U/V\ge\rho$，末点 $U/V\le1/\rho$。这是因为靠近的端点一范数至多 $n/4$，较远的端点最大范数至少 $n/2$。故
$$
   \sum_j |U_jV_{j+1}-U_{j+1}V_j|
       \ge h_\theta(n)^2\,(\rho-\rho^{-1}).
 \tag{6}
$$
每条粗边选以 $z_j$ 为最小角点的粗胞，恰好不重。所有所用胞的 $0.9R$ 外盒均避开 $x,y$。每条粗边在 $-\partial_\theta G_\theta^{\rm per}(x,y)$ 的对应中心偏导下界贡献 $c q_R$ 乘 (6) 左端的该项。横向线数至少 $c n^2$。

为避免对无穷和求导，先在有限自由图上对 $-\log G_\theta(x,y)$ 积分。其它胞偏导非负，只保留这批有限粗边，应用[单胞比较](cell.md)。自由耗尽后由 Fatou，右侧至少为相应无穷图行列式绝对值除以 $h_\theta(n)$ 的积分乘常数。只在此后用无限周期图的镜像序和 (6)，得 (5)。全部 $\theta$ 的参数函数可测，因为是有限体积函数的逐点极限。

## 排除每一层都不收缩

反设[面分隔条件 (5)](surface.md)对 $s=R,2R,\ldots,2^J R$ 全未出现。令 $N=2^J$。由[面分隔 (6)](surface.md)、(3) 和 (4)，所有二幂 $1\le n\le N$ 上
$$
             c n^{-2+\delta}\le h_\theta(n)\le C n^{-2\alpha}
                         \quad(0\le\theta\le\tau).
 \tag{7}
$$
取 $j_0=\lfloor J/8\rfloor$。对每个 $\theta$，从 $j_0$ 到 $J$ 的二幂中至少有一个 $n$ 使 $\theta\in\mathcal A_n$。否则逐层相乘，
$$
       \frac{h_\theta(2^{j_0-2})}{h_\theta(2^{J-1})}
           <\rho^{J-j_0+1},
$$
而 (7) 给左侧至少 $c\,2^{(2\alpha-(2-\delta)/8)J}$，指数大于 $3/4$，对大 $J$ 矛盾。

所以存在 $n\ge2^{j_0}$，使 $|\mathcal A_n|\ge\tau/(J+1)$。用 (5)、(7)，
$$
       C(1+J)\ge\log(h_0(n)/h_\tau(n))
          \ge c_\rho \frac{\tau}{J+1}\,2^{\delta j_0}.
$$
固定 $\tau>0$ 后，大 $J$ 不可能。因而对某一 $s\in[R,C_\tau R]$ 确有 $s^2 a(s)<\epsilon H(s)$。据[面分隔 (1)](surface.md)，每步 $s$ 至少减半。迭代至距离落在 $[R,R+s]$，再用 $a(R)\le q_R$，得到 (1) 的远距上界。若 $\tau$ 在小区间中远离零，常数可统一。

## 其余方向与任意固定强度

(3) 对小强度在任意大二幂 $l\le R$ 同样适用，只要进一步缩小 $\tau_0$，因为 $\mathcal T_l/\mathcal T_R\le C(l/R)^{3-d}$。有界格距可直接用单路径和 $\beta_*\ge\beta_c/2$。轴向相关对距离的对数凸性来自穿站镜面的反射正性，特别有
$$
          a(jR)\ge a(R)\left(\frac{a(R)}{a(R/2)}\right)^{2(j-1)}
                  \quad(j\ge1).
$$
确切地，在 $R/2$ 的整倍数序列上，相邻两点绕中点反射可用 Cauchy，因 $R$ 可取四的倍数。镜面上给定自旋后两侧条件独立即证反射正性。这里使用的较弱幂式已足够。由 (3) 和 $a(R/2)\le q_{R/2}\le C q_R$ 得远距下界。非轴点用[面分隔稿 (2)](surface.md)的反射夹逼，近端二幂间用单调性及临界固定倍径比较。

对任意 $t\in[t_-,t_+]$ 和实 $R$，选二幂 $r\asymp\lambda R$，$\lambda$ 为固定充分小的正数。由[滑动幂](input.md)，$\tau=t\mathcal T_r/\mathcal T_R$ 一致离开零且落在上述小强度区间。应用尺度 $r$ 的结论，再用 $r\asymp R$，得 (1)。轴向指数率存在可用 GKS 超乘性。磁化率与二阶矩结论是对 (1) 分壳，内侧 $\sum_{|z|\le R} q_{1\vee|z|}\lesssim R^3 q_R$，外侧指数可和，下界仅用一个固定比例壳。
