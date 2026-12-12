# 平均方差趋于无穷的稀疏表仍能记录整段失配

沿用[格胞规范](../mesh.md)、[固定倍率分解](../tree.md)及各自的原格工作输入，另用[远端磁荷恢复](../charge.md)。在三维最近邻精确临界零场无限自由态上，写 $b_R=1/u_R\asymp g_R$。本页的 $b_R$ 取参考高斯窗的**实际**标准差。位置指标均在三维格内。本文是单向候选结论，不假设已有尺度律，也没有证明 Comparator C。

## 若固定倍率前后仍有不同聚点

设 $k\ge2$ 固定整数，在一列趋于无穷的整数 $R$ 上有
$$
        (\mu_R,\mu_{kR})\longrightarrow(X,Y),\qquad
    X\ne Y,\qquad b_{kR}/b_R\longrightarrow\lambda\in(0,\infty).
                                                                    \tag{1}
$$
此处 $X,Y$ 表两枚方差一的实际切线，亦表各自独立的样本。最后一个极限可再取子列获得。固定非负非零光滑紧支体窗 $f$，两端分别在各自场单位下作 $\pm f$ 倾斜，两层在同一端独立。$J(E)$ 是在[原格保序计划](../bridge/sparse.md)中 $i\leftrightarrow ki$、$i\in E$ 的期望同翻数的最大值。

**结论。** 存在奇数 $p\ge3$，取
$$
        \delta_j=1/\log(j+e^2)\quad\text{或}\quad
        \delta_j=\tfrac12 j^{-\gamma},\qquad 0<\gamma<1/p.
$$
能从 (1) 选任意疏的子列 $R_j$，并在 $[-C R_j,C R_j]^3$ 内取表 $E_j$，$E_0=\{0\}$，$E_j$ 为 $N_j$ 份 $E_{j-1}$ 的相离平移并，$M_j=|E_j|$。所有不同副本的间距可要求至少为 $j R_{j-1}$，或任何预给的 $K_j R_{j-1}$。有
$$
 \begin{aligned}
 T_j&=M_j b_{R_j}^2,\qquad
             \frac{T_j}{T_{j-1}}=1+\delta_j+O(2^{-j}),\\
 \operatorname{Var}\left(\frac1{M_j b_{R_j}}\sum_{i\in E_j}\sigma_i\right)
          &\asymp \delta_j^{-1},\qquad
 \operatorname{Var}\left(\frac1{M_j b_{kR_j}}\sum_{i\in E_j}\tau_{ki}\right)
                        \asymp\delta_j^{-1},\\
 \boxed{\qquad
       \frac{J(E_j)}{M_j b_{R_j}}
                   \le C\exp\!\left(-c\sum_{l=1}^j\delta_l^p\right).
       \qquad}                                                     \tag{2}
 \end{aligned}
$$
首步 $R_0$ 可取一，允许常数随 $k,f,X,Y$ 变。若两场的二点核已不同，可取 $p=3$，见下文。对数选择给上盖 $C\exp(-c j/\log^p(j+e^2))$。同时 $T_j=\exp(o(j))$。各档的平均方差都趋于无穷，故不要求有固定比例的[方差有界档](../bridge/activation.md)。表用三维稀疏复制，基数和数字间距与[临界数字表](../bridge/digit.md)不同。

证明先给一次极稀疏复制的观测极限。直接将抽样误差扔掉会损失所需的强度。本页保留该高斯项，并在投影方差的递推中消去一次项。

## 固定旧表的抽样极限

在一份固定有限旧表 $E$ 上取一个翻号奇、对两层分别递增的实函数 $V$。它只读逐站和 $\sigma_i+\tau_{ki}$。用 $\ell_X,\ell_Y$ 表先平均掉另一份原格后取这一层的[远端系数](../charge.md)，下标在本节指原格的第一、第二层。记
$$
 \alpha=\ell_X(V)>0,\qquad\beta=\ell_Y(V)>0,\qquad
 P_X V=V-E[V\mid\tau],\qquad P_Y V=V-E[V\mid\sigma].
$$
这里 $\ell(\sigma_i)=1$。用 $T_z$ 表第一层平移 $z$、第二层平移 $kz$。取固定光滑紧支概率密度 $\rho$，用独立中心 $z_i$，分布为 $\rho(x)\,dx$ 在格胞 $z/R+[0,1/R)^3$ 的质量。取有限组有界光滑实函数 $w$，包括 $1$，记
$$
             W_w=N^{-1}\sum_{i=1}^N w(z_i/R)\,T_{z_i}V .
$$
当 $N b_R^2\to A\in(0,\infty)$ 时，给定中心后，沿 (1) 有联合分布极限
$$
 \begin{aligned}
 W_w/b_R&\ \Rightarrow\
        \alpha X(\rho w)+\lambda\beta Y(\rho w)+G_{V,w},\\
 P_X W_w/b_R&\ \Rightarrow\ \alpha X(\rho w)+G_{P_X V,w},\\
 P_Y W_w/b_R&\ \Rightarrow\ \lambda\beta Y(\rho w)+G_{P_Y V,w}.
 \end{aligned}                                                     \tag{3}
$$
这里收敛关于随机中心依概率成立，包括有限阶矩及与两层任意固定有限组体窗的联合版本。所有 $G$ 为独立于 $(X,Y)$ 的中心化联合高斯，协方差为
$$
                  E G_{U,w}G_{U',w'}
                      =A^{-1} E[UU']\int\rho\, w w'.               \tag{4}
$$
$U,U'$ 为相应的中心化旧表读数，可同时取固定有限多张读数。对 $P_X V$，两种磁荷为 $(\alpha,0)$，对 $P_Y V$ 类似。旧表半径、读数的振幅及 $A$ 都可在下一轮另选，此处只作固定旧表的极限。

先在给定原格自旋时对随机位置取平均。条件均值按[相对平滑 (3)](../tree.md)在原格上应用，得 (3) 的场项，二范数误差趋零。具体用完整二点和有号首项，在每处减掉具有相应磁荷的两枚真站，余项在相距 $D$ 的平移之间有 $C_E g_D^2 D^{-2\eta}$ 协方差上盖。光滑格胞求和得所述结论。$\tau_{kz}$ 代替细胞内的平均只需固定 $k$。固定旧表读数的有界变差使任一中心化读数的全阶矩在此尺度一致有界，证明如下。将该读数加上、减去足够大常数倍的两层自旋和可使前者递增、后者递减。对平滑后的实线性和 $U$ 亦可选非负系数的线性磁窗 $L$，使 $L+U,L-U$ 都递增且中心化，$L$ 的方差一致有界。此时正关联给
$$
                 E e^{t(L+U)} E e^{t(L-U)}\le E e^{2tL}.
$$
左侧两因子各至少一，右侧由 Wick 一致有界，再用 Cauchy 得 $U$ 的指数矩。这里 $L$ 可用包含旧表所有平移站的绝对振幅权构造，系数至多 $C_E/(R^3 b_R)$。

条件于原格自旋，随机位置的残差为独立中心化三角阵，每一项有 $O_E((N b_R)^{-1})$ 上盖。条件二阶和收敛到 (4)，因为固定局部函数的空间平均按两盒相对混合在二阶收敛到本来均值，条件均值乘积的贡献为 $o(1)$。有界小项的特征函数展开给独立高斯极限，有界差分亦给残差全部固定矩的一致上界。再取两份完全独立的原格样本，共用**同一批**随机中心。上述协方差中跨样本的 $E[UU']$ 变为零，故两个极限独立。对任意有界连续测试，其给定中心后的期望因而方差趋零。截断与高阶矩给所需的二次读数等无界版本。对有限多个所需条件，可同时选定一份位置。若要求所有中心间距至少某一预定常数，失败概率至多 $C N^2/R^3=o(1)$，用严格幂界 $4b_{\rm mag}<3$。

对上述局部读数的连续有界函数，及有固定线性增长的连续读数，另可把磁荷一并传递。即按本层 $b_R\ell_X$ 或 $b_{kR}\ell_Y$ 缩放后，给出极限中 $X$ 或 $Y$ 的磁泛函，先积掉新增高斯。确实，[远端一致逼近 (2)–(3)](../charge.md)可用一枚固定的大距离体窗替代无穷远端，误差只乘本来一次范数。先取 (3) 的联合极限，再让大距离增加即可。这里只需在每一轮取有限多种误差要求，不需关于任意读数的一致收敛。

## 小频率的有限表

写 $\mathcal L_X,\mathcal L_Y$ 为切线远端泛函，$U=X(f_0),\,T=Y(f_0)$，其中 $f_0$ 为非负光滑紧支测试。取 $0\le u,v\le1$，$\max(u,v)=1$。对 $\omega$ 近零，令
$$
 \begin{aligned}
 B_X(\omega)&=\frac{\mathcal L_X(\sin(\omega u U))}{\omega u}
                                      E\cos(\omega v T),\\
 B_Y(\omega)&=\frac{\mathcal L_Y(\sin(\omega v T))}{\omega v}
                                      E\cos(\omega u U).
 \end{aligned}
$$
零分母取极限。这是实偶解析函数，常数项都为 $\int f_0$。在所有权比上能取有限张 $f_0$、正整数 $m$、常数 $c,\eta>0$，使每个 $0<t\le\eta$ 和每一对 $u,v$ 都有某张表、某个 $l\in\{1,\ldots,m\}$，满足
$$
                       |B_X(lt)-B_Y(lt)|\ge c t^{2m}.              \tag{5}
$$
且 $\rho$ 可预先选定，使各张 $f_0=\rho w$，$w\ge0$ 光滑有界。

确实，若对某对权比所有 $f_0$ 的所有 Taylor 系数均相同，除以共同的两枚余弦期望，再在零处解析延拓到实指数，给出 $Q_{uX}=Q_{vY}$。这里 $Q$ 为[远端恢复 (1)](../charge.md)的归一磁荷，零权的读数取 $\int f_0$。两权皆正则恢复到同律，由原方差规范得 $u=v$ 且 $X=Y$，矛盾。一权为零则由[三近一远 (3)](../../quadratic/overlap.md)知另一份的三次项非零。故有限覆盖后前 $m$ 个非常数偶阶系数的最大绝对值在有限表上有一致正下界。以 $l^2$ 作 Vandermonde 反演，$O(t^{2m+2})$ 余项由局部磁泛函一次范数上盖与 Wick 一致支付，即得 (5)。若 $X,Y$ 二点核不同，则两权皆正时仅同一三次磁荷已可由[短点式 (5)](../charge.md)在零源的一阶变分恢复相同二点至常数，从原方差规范即矛盾。因此这种情形可取 $m=1$。此处长远端的导数传递也可直接用[有限钉短点式 (3)](../../../20261211-ising-kac-fold/extremal/point.md)。

## 一步分解

在 (3) 的极限中设
$$
        a=\alpha,\qquad b=\lambda\beta,\qquad H=\max(a,b),
                  \qquad u=a/H,\quad v=b/H .
$$
记 $L_w=aX(\rho w)+bY(\rho w)+G_{V,w}$，$L_w^X=aX(\rho w)+G_{P_XV,w}$，另一层同理。为两层引入
$$
        D_X^2=\frac{\|P_XV\|_2^2}{A a^2},\qquad
        D_Y^2=\frac{\|P_YV\|_2^2}{A b^2}.
$$
$\delta=\delta_j$，固定大常数 $K$。本步可设
$$
                 D_X^2,D_Y^2\le\frac{K}{\delta(1+c_0\delta)},
                        \qquad c_0=1/2 .                          \tag{6}
$$
下节给出其保持。选 $t=\eta_0\sqrt\delta$，$0<\eta_0$ 固定充分小，使 $t\le\eta$，按 (5) 取 $w,\omega=lt$。定义原格上的
$$
       J_R=\frac{b_R H}{\omega}
                   \sin\left(\frac{\omega W_w}{b_R H}\right),
            \qquad V_\pm=\tfrac12 W_1\pm\epsilon J_R,\qquad
                       \epsilon=\epsilon_0\sqrt{\delta}.           \tag{7}
$$
$\epsilon_0>0$ 使每个子项对各输入 $T_{z_i}V$ 的导数在 $[1/4,3/4]/N$。每个子项递增、翻号奇，两子项之和精确为 $W_1$，无论不同节点用了哪张 $w$。其两层磁荷都在父磁荷的 $1/4$ 与 $3/4$ 间。

按 (3) 及远端传递，
$$
 \begin{aligned}
 q_X&=\lim_R\ell_X(J_R)/\alpha
           =e^{-\omega^2 E G_{V,w}^2/(2H^2)} B_X(\omega),\\
 q_Y&=\lim_R\ell_Y(J_R)/\beta
           =e^{-\omega^2 E G_{V,w}^2/(2H^2)} B_Y(\omega).
 \end{aligned}                                                     \tag{8}
$$
本页的随机位置极限均为依概率极限。因为 $\|V\|_2^2\le\|P_X V\|_2^2+\|P_Y V\|_2^2$，由 (4)、(6) 知 $\omega^2 E G_{V,w}^2/H^2\le C K$。故 (5) 使两种正支份额之差至少为 $c_K\epsilon\delta^m$，只需把有限格误差取得足够小。于是本步
$$
 \sum_{\pm}\sqrt{\ell_X(V_\pm)\ell_Y(V_\pm)}
       \le\left(1-c'_K\delta^{2m+1}\right)\sqrt{\alpha\beta}.
                                                                    \tag{9}
$$

现证足以维持 (6) 的两份方差界。只证第一层。记
$$
   S^2=E(L_1^X)^2/a^2=E X(\rho)^2+D_X^2,\qquad
   J=H\sin(\omega L_w/H)/\omega,\qquad
   C_X=E[L_1^X J]/a^2.
$$
关键是
$$
                      |C_X-q_X S^2|\le C(1+K).                    \tag{10}
$$
确实，$E[G_{P_XV,1}G_{V,w}]=a^2D_X^2\int\rho w$，因为 $P_X$ 是正交投影。高斯分部积分后
$$
 C_X=D_X^2\left(\int\rho w\right) E\cos(\omega L_w/H)
                   +a^{-1}E[X(\rho)J].
$$
后一项至多为常数的绝对值，先扣去 $J$ 中删掉 $aX(\rho w)$ 的版本，再用正弦的导数上界。由 (8) 对 $X$ 槽单独 Taylor 展开，
$$
       \left|q_X-\left(\int\rho w\right)E\cos(\omega L_w/H)\right|
                             \le C\omega^2 .
$$
高斯因子保持原样，故无需估计发散方差的四阶余项。由 (6) 即得 (10)。

由于 $P_X$ 是正交投影，交叉项 $E[(P_X W_1)(P_X J_R)]$ 传递时只须去掉第二个 $P_X$。另外，给定另一层，取本层独立副本写条件方差，Lipschitz 界给 $\|P_X J_R\|_2\le\|P_X W_w\|_2$。故
$$
 \begin{aligned}
 \limsup_R\frac{\|P_X V_\pm\|_2^2}{b_R^2\,\ell_X(V_\pm)^2}
  &\le\frac{\tfrac14 S^2\pm\epsilon C_X+
                      C\epsilon^2(1+D_X^2)}
                   {(\tfrac12\pm\epsilon q_X)^2}\\
  &\le D_X^2+C+C(1+K)\epsilon+C(1+D_X^2)\epsilon^2 .
 \end{aligned}                                                     \tag{11}
$$
依概率上极限指超过右边任意固定正余量的概率趋零。相对于 $K/\delta$，(6) 给固定倍的 $K$ 余量。先取 $K$ 充分大，再取 $\epsilon_0$ 充分小，使 (11) 的右端严格小于 $K/\delta$。第二层同样，有限格分母换成 $b_{kR}^2\ell_Y(V_\pm)^2$。这个步骤用到了 (10) 中的一次抵消，直接逐项用 Lipschitz 界会迫使 $\epsilon=O(\delta)$。

## 同一张表给所有分支

由原格 $V_0=\sigma_0+\tau_0$ 开始，两个系数都是一。每次把同一层的全部父节点放在同一张旧表上。第 $j$ 轮沿 (1) 取任意大的新 $R$，令
$$
        N=\left\lceil
                 (1+\delta_j)\,b_{R_{j-1}}^2/b_R^2
               \right\rceil ,\qquad A=(1+\delta_j)b_{R_{j-1}}^2.
$$
归纳保持全部第 $j-1$ 层读数满足
$$
 \frac{\|P_X V\|_2^2}{\alpha^2 b_{R_{j-1}}^2},
 \quad
 \frac{\|P_Y V\|_2^2}{\beta^2 b_{kR_{j-1}}^2}
                              \le K/\delta_{j-1}.
$$
因为 $\delta_j\le\delta_{j-1}$，而且可在前一步选取 $R_{j-1}$ 时先要求 $b_{kR_{j-1}}/b_{R_{j-1}}=\lambda(1+O(2^{-j}\delta_j))$，两项都给 (6)。误差常数可预取足够小。首轮由 $V_0$ 直接成立，增大 $K$ 以包住此轮。每轮有限个节点的 (8)、(9)、(11) 及规定的间距、高度、取整都可同时成立。选定这样的一份中心即可得到新的确定性表及全部子节点。故 (2) 第一式成立。

可同时要求未分解的单层平均方差有精确的单步渐近。写 $s_j$ 为 (2) 中第一层的这一方差。在 (3) 再加一枚旧表单层平均，$w=1$，选 $R$ 充分大即可同时有
$$
             s_j= E X(\rho)^2+\frac{s_{j-1}}{1+\delta_j}+O(2^{-j}).
                                                                    \tag{12}
$$
细层只须把 $\lambda$ 的误差取到足够小，或保留 $1+O(2^{-j}\delta_j)$ 的相对误差乘第二项。因 $\delta_{j-1}/\delta_j=1+o(\delta_j)$ 且 $\sum_j\delta_j=\infty$，把 (12) 乘 $\delta_j$ 可得 $\delta_j s_j\to E X(\rho)^2>0$。具体地，减去该常数后递推系数为 $1-\delta_j+o(\delta_j)$，误差为 $o(\delta_j)$，逐项夹逼即得。细层同理，得 (2) 第二式。

## 末端的同翻费用

全部叶节点的两层磁荷之和各为一。按 $\ell_X(V)\ge\ell_Y(V)$ 与否分为两类，每类各自求和成 $H_X,H_Y$。由 (9)、(11)，
$$
 \frac{\|P_Y H_X\|_2+\|P_X H_Y\|_2}{b_{R_j}}
     \le C_k \sqrt{K/\delta_j}\exp\left(-c\sum_{l\le j}\delta_l^{2m+1}\right).
$$
两输出之和恰为整表两层各自均值 $\bar\sigma+\bar\tau$。于是 $H_X-\bar\sigma=P_YH_X-E[P_XH_Y\mid\sigma]$，用到了 $E H_Y=0$，另一项同理。两层在这里仍各取零场参考。将 $H_X,H_Y$ 用于输入 $Z_i=\sigma_i-\tau_{ki}$，其零场律正是原来的和表，恢复的目标分别是 $\bar\sigma,-\bar\tau$。在任意两次输入之间，两输出改变量的绝对值之和至多为输入差绝对值的逐站平均。证明逐节点倒推，(7) 中两子项之和为父项的平均，且每个子项的各坐标导数非负，故沿线段用三角不等式即可。

回到两组倾斜端点，一致密度二范数由 Wick 给出。故任意完整保序耦合中，真实两均值正增量之和的期望至多为差表费用除以站数，再加上上式右端乘 $C_f b_{R_j}$。每枚同翻恰省四个自旋单位，取最优后得 (2) 末行，取 $p=2m+1$。因 $\log(1/\delta_j)=o(\sum_{l\le j}\delta_l^p)$，前面的 $\delta_j^{-1/2}$ 可吸收。全程不需在单位形状内形成一张完整真面，也不要求两层二点已有同一衰减指数。

## 仍需的一端

若能对每个 $k=2,3$、每张按上述规则构造的对数表给出某个 $\epsilon>0$ 使沿一条无界 $j$ 列有
$$
                      J(E_j)/(M_j b_{R_j})\ge e^{-j^{1-\epsilon}},
$$
就可排除 (1)，再用[格距选择](../mesh.md)得每枚切线各自伸缩协变。未知该下界是否可由同一原格的两份结构直接推出。即使得到固定倍率伸缩，最后从各枚切线到全律仍需额外的选择引理。

特别注意，(2) 的第一式允许归一总强度 $T_j$ 趋于无穷。把 $T_j^{-c}$ 代回下盖时指数可大于本文的 $\sum\delta_l^p$，因此不能仅靠小固定幂取得矛盾。[独立速度的障碍](../bridge/activation.md)针对另一类有固定基数和间隙的几何，不在这里假定它已推广到本文的变基数表。
