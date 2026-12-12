# 一层正磁场的整面迹响应

**候选，待复核。** 用 t16y [局部标量的紧性与非零性](../../20261211-scale-rigidity/mirror/boost.md)、本端[零水平动量空间 (2)](../energy/zero.md#平移和与正时间)与[指数权的选尺 (3)–(4)](envelope.md)，保留各自的前提。本页不用双层差场、无穷远磁荷或三点检验。

固定任一非零有限正测度 $\nu$ 在 $[1,2]$ 上，可取 $\delta_1$ 或 $dt$。固定任意 $\lambda>0$。对面窗 $f$ 和 $r>0$ 记
$$
  f_r(x)=r^{-2} f(x/r),\qquad A_f=\frac{e^{X(f)}}{M_X(f)},
                \qquad M_X(f)=E e^{X(f)}.
$$
对分离的点标量 $U$ 定义
$$
               V_X^U(f)=\int d\nu(t)\int_{\mathbb R^2}
                             E[U(z,t) A_f]\,d^2z .
$$
场律取实际归一切线。存在一枚固定光滑非负紧支面概率窗 $f_*$ 和有限集 $\mathcal R\subset 2^{\mathbb Z}$，令
$$
    D(X)=\max_{r\in\mathcal R}|V_X^\Theta(\lambda(f_*)_r)|,
                       \qquad B(X)=\sqrt{b_X(1)} .
$$
这里 $\Theta$ 是应力迹，$b_X(u)=\langle\Theta(0)\Theta(u e_3)\rangle_X$。对每个预先固定的 $0<\delta<1$，窗和有限集可选到
$$
 \boxed{\begin{aligned}
  B(X)&\le C\sup_{j\in\mathbb Z}2^{-\delta|j|}D(T_{2^j}X),\\
  D(X)&\le C\sup_{j\in\mathbb Z}2^{-\delta|j|}B(T_{2^j}X).
 \end{aligned}}                                                     \tag{1}
$$
$T_a X=X^{[a]}$ 是用长度 $a$ 重标后再以固定探针归一。本式两端只沿二幂轨道比较。取 $p>0$，任意二倍重标不变正测度 $\mu$ 满足
$$
                 \int D^p\,d\mu\asymp_p\int b_X(1)^{p/2}\,d\mu .    \tag{2}
$$
按[有限表 (2)](finite.md)所引的 07 端候选链，所有实际切线的 $D$ 恒零等价于 Comparator C。还缺实际模型上的零式。没有给有效的 $\mathcal R$，只在源的水平宽度上选有限张表，磁场总量始终为 $\lambda$。

## 任一正高度平均

取[加权标量族 (3)](envelope.md#局部标量的两种检测)的 $(X,U)$。记 $U_t^{\rm pl}$ 为点 $(0,t)$ 在真面上的预测，$U_\nu^{\rm pl}=\int U_t^{\rm pl}d\nu(t)$。在零水平动量空间 $\mathcal K_0$，
$$
 \begin{aligned}
     V_X^U(f)&=(U_\nu^{\rm pl},\ \cosh(X(f))/M_X(f)-1)_0 ,\\
   \|U_\nu^{\rm pl}\|_0^2
       &=2\pi\iint d\nu(t)d\nu(u)
            \int_{t+u}^\infty v\,\langle U(0)U(v e_3)\rangle\,dv>0 .
 \end{aligned}                                                       \tag{3}
$$
第一式用翻号偶性。第二式用真面分隔、反射及三维标量性。具体见[有限表稿的零动量检验](finite.md#每个非零局部标量都能检出)。固定小壳代表的面片逼近一致于 $t\in[1,2]$，高度变化就是正时间半群作用，所以可以在 $\mathcal K_0$ 内积分。两枚相隔 $v\ge2$ 的插入各用半径 $v/4$ 的壳，由外侧上盖及 Cauchy，二点至多 $C v^{-6+2\delta}$。对非零标量二点处处严格正。以上也适用于[保持非零的抽取](finite.md#变动场律时不丢掉插入)所得的极限，半径一代表的范数可以小于一。

若 $V_X^U(f)$ 在全部非负光滑紧支面窗的小正倍数上为零，乘回分母后在零点逐阶求导得所有偶次幂的配对为零。极化和正负窗分解给出全部偶磁多项式。每个固定紧片的配对由一次范数控制，近处用固定壳，远处用 $O(|z|^{-3+\delta})$ 的外侧上盖。故 Wick 指数矩足够传递求导。按[真迹稿 (4)](trace.md#水平零动量范数)的稠密性，(3) 右端应为零，矛盾。

从而存在有限组非负光滑紧支窗 $f_1,\ldots,f_n$，总质量小于 $\lambda$，使所有上述归一 $(X,U)$ 满足
$$
                        \max_i |V_X^U(f_i)|\ge c>0.                 \tag{4}
$$
取可数稠密的非负窗形，每种形状取趋零的正振幅列，使整张可数表的质量和小于 $\lambda$。若不存在这样的有限截取，[非零极限](finite.md#变动场律时不丢掉插入)给一枚非零标量在全表上为零。固定窗收敛只需一枚外壳的联合收敛、Wick 指数矩和可积水平尾。对每种形状用零点解析性，再对固定支撑的窗用连续性，便与上段矛盾。

## 两个极端的宽度

对每一枚固定的非负紧支光滑窗 $f$，一致地
$$
            |V_X^U(f_r)|\le C_f
               \begin{cases}
                   r^{2\alpha}, &0<r\le1,\\
                   r^{1-2\alpha}, &r\ge1 ,
               \end{cases}
                       \qquad \alpha>1/2 .                         \tag{5}
$$
$\alpha$ 为滑动下指数。对小 $r$，令 $d=1+|z|$，把 $U(z,t)$ 换成半径 $c d$ 的壳代表。$A_{f_r}$ 可取翻号偶部，非负且一次矩恰为一。由[相对混合 (3)](../../20261211-conformal-locality/field/base.md#任意局部函数)和滑动幂，配对至多 $C_f d^{-3+\delta}(r/d)^{2\alpha}$，这里用原格比例界传极限，不要求尺度律。积分即可。宽度在固定正紧区间直接用壳上盖。

对大 $r$，$X(f_r)$ 的标准差至多 $C_f r^{-\alpha}$，由二点滑动幂和面上可积性。Wick 和 $\cosh x-1\le x^2e^{|x|}$ 得
$$
    \|\cosh(X(f_r))/M_X(f_r)-1\|_2\le C_f r^{-2\alpha}.
$$
由[平移和 (2)](../energy/zero.md#平移和与正时间)，变成零动量范数至多多付 $C_f r$。代入 (3) 的 Cauchy 即证。此处要用严格的 $2\alpha>1$。

## 一枚窗的构造

两枚固定非负紧支光滑窗 $f,g$ 之间的距离趋于无穷时，
$$
    V_X^U(f+\tau_R g)-V_X^U(f)-V_X^U(g)\longrightarrow 0             \tag{6}
$$
一致于归一 $(X,U)$，$\tau_R$ 表沿第一坐标平移 $R$。确实 $E[A_f A_{\tau_Rg}]\to1$ 由相对混合。对交叉项 $E[U(z,t)(A_f-1)(A_{\tau_Rg}-1)]$，在两中心半径 $L$ 内，另一团中心化且相隔趋于无穷，故混合给积分 $o_L(1)$。两中心都远时，按到近中心的距离 $d$ 取小固定倍数的壳。乘积一次范数由 $E[(A_f+1)(A_{\tau_Rg}+1)]\le C$ 控制，故其余积分至多 $C L^{-1+\delta}$。先取 $L$ 再取 $R$ 即得 (6)。

增加一枚非负窗 $f_0$ 补足总质量 $\lambda$。取充分大的二幂 $Q$，$s_i=Q^i$，$0\le i\le n$。令
$$
                   F=\sum_{i=0}^n\tau_{R_i}(f_i)_{s_i} .
$$
逐份选取充分远的有限平移。对每个 $1\le j\le n$，先由 (5) 选择 $Q$ 使 $\sum_{i\ne j}|V_X^U((f_i)_{s_i/s_j})|\le c/4$，再用 (6) 令 $V_X^U(F_{1/s_j})$ 与全部单团和之差至多 $c/4$。只需同时满足有限个要求。于是 $f_*=F/\lambda$，$\mathcal R=\{1/s_j:1\le j\le n\}$ 有 (4) 的下盖 $c/2$。上盖用固定支撑的一次范数界，无须半径一范数的归一。按[加权选尺](envelope.md#选择尺度)及[积分后果](envelope.md#积分后果)令 $S=\{1\}$，得 (1)–(2)。

## 不写点迹的版本

取 $d\nu(t)=dt$ 于 $[1,2]$。令 $C_s$ 为本端[零水平动量环带](../energy/zero.md)的分离双法向位移，$\Lambda$ 是该空间的正时间生成元。对真正的迹，按[环带谱 (4)](../energy/band.md#二幂谱段)，
$$
   V_X^\Theta(f)
      =-\frac12\sum_{s\in2^{\mathbb Z}}
          (C_s,\ (e^{-\Lambda}-e^{-2\Lambda})
                          [\cosh(X(f))/M_X(f)-1])_0 .               \tag{7}
$$
和式按该稿的零动量范数绝对收敛。$C_s$ 只用真面联合律在互隔片的两次法向位移，见 03 端[面上密度 (1)–(2)](../../20261211-ising-c4-03-even-channel/plane/score.md)。源在零高度直接与每个非负环带配对的正性还未传到 (7)，该式需要正时间传递的差。
