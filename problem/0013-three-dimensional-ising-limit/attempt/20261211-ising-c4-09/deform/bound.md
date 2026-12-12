# 三次项、磁荷对数积分与各阶最佳比

合用本端[剂量幂次复合 (2)](cascade.md)、主端[倒根平方平移 (1)](../cascade.md)、[磁荷对数积分 (1)–(4)](../coefficient/entropy.md)及 t13w [短距回返包络 (1)–(4)](../../20261211-scale-rigidity/capacity/envelope.md)。各稿的格上输入仍按候选使用。这里的对数积分 $E_Z$ 专取磁荷对数稿的记号，与[逐层稿](kernel.md)的齐次压强差不同。

## 最佳常数

取两枚实际切线的正倍数 $X,Y$，二点核双向可比，且有 $r_j\downarrow0,c_j>0$ 使
$$
    X(r_j\,\cdot)/c_j\Longrightarrow X,\qquad
    Y(r_j\,\cdot)/c_j\Longrightarrow Y .
$$
例如一条有短距回返的轨道及其任一固定倍率的平移。全部窗取非负非零光滑紧支体窗，$m_f=\int f$。定义
$$
 \begin{aligned}
     A_Z(f)&=-[t^3]Q_Z(tf),\\
     c&=\tfrac12\log\sup_f A_Y(f)/A_X(f),\\
     d&=\sup_f [E_Y(f)-E_X(f)]/m_f,\\
     a&=\sup_D C_X(D)/C_Y(D),\\
     B_{n,r}&=\sup_f\frac{\int_0^\infty Q_X(tf)^n\,t^{-1-r}dt}
                             {\int_0^\infty Q_Y(tf)^n\,t^{-1-r}dt}
                         \qquad(n>0,\ 0<r<n).
 \end{aligned}
$$
$D$ 取分离的等大有理立方图样。各上确界允许取不同的窗。前三份实数比较和任意积分阶满足
$$
  \boxed{\qquad
        c\le d\le\frac{\log B_{n,r}}{n-r}\le\log a .
       \qquad}                                                      \tag{1}
$$
而且对任意固定 $n>0$，
$$
   \lim_{r\downarrow0}\frac{\log B_{n,r}}{n-r}=\log a,\qquad
      r\longmapsto \log B_{n,r}+r d \quad\text{非增}.              \tag{2}
$$
这里没有用取到最佳常数的窗。乘 $X$ 以 $e^b$ 时，(1) 每一项都减去 $b$，相对差保持不变。

## 由两种替换夹逼

按 t13s [容量比较 (1)](../../20261211-tangent-uniqueness/defect/order.md)，$a$ 有限且严格正。给任一固定图样 $D$，将其按 $r_j$ 缩到每个入选胞，使用[短距硬钉替换 (5)](../../20261211-scale-rigidity/capacity/product.md#硬钉比较在短距取到的常数)的相对投影论证。仅需 $c_j$ 共同且 $\asymp\sqrt{K_X(r_j)}$，无须先有几何级数。两层小块荷之比趋于 $C_X(D)/C_Y(D)$，由固定硬钉连续性。若 $r_j$ 非有理可先取相对误差趋零的有理数，归一回返不变。再令 $D$ 逼近上确界，得到
$$
                          Q_X(a f)\le a Q_Y(f).
$$
可同样由短距回返包络的复合论证得到。此式给 $\log B_{n,r}\le(n-r)\log a$ 以及 $d\le\log a$，对数积分用换单位公式。交换两层给正下盖。固定 $f$ 且 $r\downarrow0$ 时，
$$
                  r\int_0^\infty Q_Z(tf)^n t^{-1-r}dt
                        \longrightarrow Q_Z^\infty(f)^n .
$$
用在每个 $D$ 内严格正而外部为零的光滑窗，右端即硬钉荷的 $n$ 次方，故得 (2) 首项。

[幂次复合](cascade.md)的证明只用磁荷非负及两端幂上盖，对 $n>0$ 实数也直接成立。于是任意 $0<s<1$ 有
$$
                        B_{n,rs}\ge B_{1,s}^{\,r} B_{n,r}.         \tag{3}
$$
在每枚固定概率窗 $f$ 上，$s\uparrow1$ 时
$$
           \int_0^\infty Q_Z(tf)t^{-1-s}\,dt
                    =(1-s)^{-1}-E_Z(f)+o_f(1)
$$
由原点奇展开及定支撑上盖。故 $\liminf_{s\uparrow1}\log B_{1,s}/(1-s)\ge d$。这里只对每枚固定窗展开，再取上确界。给 $0<u<v<n$，取 $s=(u/v)^{1/N}$，对 (3) 迭代 $N$ 次，得到
$$
         \log B_{n,u}\ge\log B_{n,v}
                           +(v-u)\frac{\log B_{1,s}}{1-s}.
$$
送 $N\to\infty$ 即得 (2) 的单调性。由双向上盖，$\log B_{n,v}\to0$ 当 $v\uparrow n$，从而有 (1) 中间的下盖。

为证 $c\le d$，任取共同微观概率窗 $p$，记 $\alpha_Z=A_Z(p)>0$。按主端平方平移稿，给定任意宏观概率窗 $g$ 和 $L>0$，同一批保质量数组使
$$
       Q_Z(tg_j)\longrightarrow Q_Z(S_Z(t)g),\qquad
             S_Z(t)=t/\sqrt{1+2\alpha_Z L t^2}.
$$
这里若主稿小尺度单位采用 $\sqrt{K_X(r_j)}$，与 $c_j$ 之比趋于共同正常数。只须相应改动 $L$，两层的 $\alpha$ 比不变。该极限也可用于对数积分。大强度用共同支撑上界。小强度用[正谱表示](../coefficient/kernel.md)及首根倒数的一致有界性，
$$
           0\le t-Q_Z(tg_j)\le t^3 F_Z(g_j)^2.
$$
因此
$$
         d\ge\int_0^\infty
           [Q_X(S_X(t)g)-Q_Y(S_Y(t)g)]\,dt/t^2 .                   \tag{4}
$$
令 $L\to\infty$。将 $Q_Z(S_Z g)$ 换成 $S_Z$，费用至多
$C_g\int S_Z(t)^3 dt/t^2=O_{g,p}(L^{-1})$。直接对 $\log\alpha$ 求导或换元，
$$
           \int_0^\infty [S_X(t)-S_Y(t)]\,dt/t^2
                                  =\tfrac12\log(\alpha_Y/\alpha_X).
$$
取 $p$ 的上确界即证 (1)。

## 首两项取等的限制

设 $d=c$，先把 $X$ 乘以 $e^c$，仍记为 $X$。此时 $d=c=0$。对任意 $T>0$ 和非负光滑紧支窗 $g$，
$$
      \boxed{\qquad
         \int_0^T \frac{Q_X(t g)-Q_Y(t g)}
                         {t^2\sqrt{1-t^2/T^2}}\,dt\le0 .
          \qquad}                                                   \tag{5}
$$
先在 (4) 取逼近 $c$ 的一列微观概率窗，按每枚窗令 $2\alpha_Y L=T^{-2}$。于是 $\alpha_X/\alpha_Y\to1$，两份 $S$ 趋于同一个函数。可用共同的原点三次上盖和大段有界性。最后将 $t/\sqrt{1+t^2/T^2}$ 用作新变量即得 (5)，一般质量由改写 $T$ 得到。

同理若某个 $\log B_{n,r}/(n-r)=c$，则在同一单位下，对全部 $T>0$ 有
$$
       \int_0^T[Q_X(tg)^n-Q_Y(tg)^n]\,
               (1-t^2/T^2)^{r/2-1}t^{-1-r}\,dt\le0.                \tag{6}
$$
在原积分中只须 $n>r>0$，大段和小段各自可积。式 (5) 使用两项相减后才在原点可积，因此未直接用 $r=n=1$ 代入 (6)。单个 (5) 或 (6) 的方向未被反演为逐点序。
