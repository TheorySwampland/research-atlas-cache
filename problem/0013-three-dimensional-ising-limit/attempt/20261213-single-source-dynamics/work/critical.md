# 真实升温不可能回到临界字母集，及临界集的一阶几何

用[自治稿](flow.md)、[热方向稿](thermal.md)、[热锥稿](thermalcone.md)的候选条件。写 $\mathcal K=q(K)\subset\mathcal B^+$，$\ell_Q(v_*)=1$，采用翻号偶的单胞条件对数比空间及其范数。这里的 $\mathcal K$ 对应**全部实际临界场**，不只是不动点。另采用 t1 [质量极限 (1)](../../20261212-ising-cft-independent/limit.md) 及其中关于移动实参数的候选结论，只用升温侧。以下证明两件事。

* 即使最终的字母可以是原格自旋极复杂的局部函数，只要每胞固定距离内取样且用独立私有随机数，具有正有限缩放质量的升温原格也不可能给出 $\mathcal K$ 中任何一个条件比。
* 存在 $C,\nu>0$，在整个 $\mathcal K$ 上
$$
 \boxed{\quad
   \|\ell_Q-\ell_{Q'}\|_{(\mathcal B^+)^*}\le C\|Q'-Q\|^\nu,\qquad
   |\ell_Q(Q'-Q)|\le C\|Q'-Q\|^{1+\nu}.
       \quad}                                                       \tag{1}
$$
这是 Whitney 一阶相容条件，适用于不同轨道之间的割线。只把伸缩方向投影到热核上，不能得到第二式。这里没有用无限维空间的延拓定理。

## 1. 一切有限块的谱底

在升温齐次自由原格，设 $m>0$ 是轴向自旋二点的逆指数相关长度，$F,H$ 是有限支撑的任意有界读数。若 $F$ 只依赖 $x_1\le0$，$H$ 只依赖 $x_1\ge n$，则
$$
    |\operatorname{Cov}(F,H)|
             \le e^{-mn}\sqrt{\operatorname{Var} F\operatorname{Var} H}.       \tag{2}
$$
尤其上界不付支撑点数。证明分两步，不能把次序倒置。

令 $F$ 居中，$\vartheta$ 为站镜反射，$a_j=E[F\,\tau_{j e_1}\vartheta F]$。站镜与键镜反射正性给 $a_j\ge0$ 及 $a_j^2\le a_{j-1}a_{j+1}$。确实 $a_{i+j}$ 与 $a_{i+j+1}$ 分别是同侧平移表在站镜和键镜下的 Gram 矩阵。另一方面，固定图参数及固定有限支撑时，
$$
                    a_j\le C_F \max_{x,y}
                             G(x,j e_1+\vartheta y),
$$
$x,y$ 在原支撑。取 $P=\sum_x c_x\sigma_x$，$2c_x$ 上盖 $F$ 单站改变的振幅，则 $P\pm F$ 都递增。对两侧这样的和差用 FKG，相同号和相反号分别相加即给上式。右边由坐标反射比较或固定横移后 GKS 乘回有限段控制，指数率至少是 $m$。此处 $C_F$ 可以依赖整个微观盒。对数凸性给 $a_n\le a_0 e^{-mn}$，零项由相邻 Cauchy 或直接取远端插值得到。再在中间站镜或键镜对 $F,H$ 的居中版本用反射 Cauchy，两份自身镜像间距均为 $n$，并用 $a_0\le E F^2$，即得 (2)。两组独立私有随机数先各自积分，不增加方差。

取最终胞宽 $R\to\infty$，逆温满足
$$
                 0<c\le (\beta_c-\beta_R) R^3 p_R\le C<\infty .
$$
抽取原临界磁切线，t1 的热单位 $\lambda_R\asymp 1/p_R$，再抽 $3R^3(\beta_c-\beta_R)/\lambda_R$ 的正极限。质量结论给 $\liminf R m_R>0$。故任一平移相容的局部字母极限，对任意相隔 $j$ 胞的固定两小块，沿轴协方差有 $C e^{-c'j}$ 上界。只需支撑在各自块的固定倍邻域中。

假如这些字母的条件比趋于 $Q\in\mathcal K$，紧性先给字母律聚点，单站条件概率一致收敛使它满足 $Q$ 的规格。由[有限维稿 (3)](dimension.md)及其证明，临界 $Q$ 的外表比较给该律唯一。该临界字母律中的固定有限读数 $V_*$ 却满足
$$
  \operatorname{Cov}_Q(V_*,\tau_{je_1}V_*)\ge c j^{-2(2-\eta)}
                            \quad(j\text{ 充分大}).
$$
这是[热方向稿 (3)、(7)、(11)](thermal.md)证明中分母的下界，先固定 $j$ 传极限。矛盾。这一步无须在升温模型上重建归一化磁场，也无须证明升温后的字母本身有统一概率下界。

## 2. 由过热排斥得到平坦性

[热锥稿](thermalcone.md)说明，若存在趋零的非零临界割线 $\Delta=Q'-Q$ 使 $|\ell_Q\Delta|\ge c\|\Delta\|$，则有上节排除的升温实现。特别在 $\mathcal K$ 中有
$$
              |\ell_Q\Delta|=o(\|\Delta\|)\qquad\text{一致}.          \tag{3}
$$
下面把这个余项升级成幂次，并控制热协向量的模。取一个充分大的固定迭代 $F=\mathcal R^m$，$C_Q=c^{(m)}(Q)$，$D_Q=DF(Q)$。由热方向稿 (1)、(12)、(13)，$\min C_Q\ge 4$，$\|D_Q\|\le C_0 C_Q$，且
$$
               \|D_Q|_{\ker\ell_Q}\|\le \epsilon C_Q ,
$$
$\epsilon$ 可预先取任意小，$C_0$ 与 $m$ 无关。紧集邻域上固定 $F$ 及其一、二阶微分有界。由 $\Delta=(\ell_Q\Delta)v_*+(\Delta-(\ell_Q\Delta)v_*)$、(3) 和 Taylor 余项，取 $\epsilon$ 充分小后有固定 $r_0>0$ 使
$$
            \|F(Q')-F(Q)\|\le\tfrac12 C_Q\|\Delta\|,
                       \qquad \|\Delta\|<r_0 .                       \tag{4}
$$
常数 $1/2$ 可由任何预置正数替代，再选 $m,r_0$。该系数后面仍乘生长的 $C_Q$。

取 $L\ge2$ 为 $F$ 在 $\mathcal K$ 上的 Lipschitz 上盖。令 $d=\|\Delta\|$ 很小，$n=\lfloor\log(1/d)/(2\log L)\rfloor$。在前 $n$ 步两轨距离 $d_j\le L^j d\le\sqrt d$，由 (4) 还有
$$
           d_j\le 2^{-j}P_j d,\qquad P_j=\prod_{i<j}C_{F^i Q}.
$$
利用 $\ell_{FQ}D_Q=C_Q\ell_Q$ 展开热分量，得到
$$
 |\ell_Q\Delta|\le C\left(d_n/P_n+\sum_{j<n}d_j^2/P_{j+1}\right)
                \le C d\,(2^{-n}+\sqrt d).
$$
即 (1) 第二式。

第一式可独立于割线估计 得到。把 $\ell_Q$ 写成 $D_Q^*\ell_{FQ}$ 对 $v_*$ 的值归一化的结果。对于 $Q'$ 附近的两个输出泛函 $\ell_{FQ},\ell_{FQ'}$，均以 $D_Q^*$ 拉回再归一。两结果在 $v_*$ 上相同。在 $\ker\ell_Q$ 上，第一份为零，第二份由 $\epsilon C_Q\|\ell_{FQ}-\ell_{FQ'}\|$ 除以至少 $C_Q/2$ 控制，后者由连续性与 $\|D_Q\|\le C_0 C_Q$。投影至该核的范数一致有界。再把 $D_Q^*$ 换成 $D_{Q'}^*$，至多付 $C_m d$。故可令
$$
  \|\ell_Q-\ell_{Q'}\|\le \tfrac12\|\ell_{FQ}-\ell_{FQ'}\|+C_m d.
$$
迭代同样的 $n$ 步给 $C(2^{-n}+\sqrt d)$，得证。

## 3. 临界图与未决量

固定 $Q_0$，令 $\Pi_0=1-v_*\ell_{Q_0}$。在足够小的邻域中，(1) 给 $|\ell_{Q_0}(Q'-Q)|\le o(1)\|Q'-Q\|$，故 $\Pi_0$ 限于 $\mathcal K$ 局部双 Lipschitz。将 $\mathcal K$ 写成
$$
             Q=Q_0+z+f(z)v_*,\qquad z=\Pi_0(Q-Q_0).
$$
在这个闭子集上 $f$ 的一阶数据可取 $-\ell_Q|_{\ker\ell_{Q_0}}$，其 Hölder 界和 Taylor 余项恰由 (1) 给出。临界轨道彼此接近时，都须共用这样的一张图。另由 (4)，可用多步统一估计严格压低临界割线的**相对**增长。两处都只用了升温一侧，因为交换两端可翻转非平坦热分量。

若某个固定步数已有 $\sup_Q\|D_Q|_{\ker\ell_Q}\|<1$，则 (3) 使临界近割线严格一致收缩。紧性给有限个小球覆盖，对覆盖反复用 $F$ 并利用 $F\mathcal K=\mathcal K$，得任意精度都只需同样多的球，故 $\mathcal K$ 有限。连续伸缩只能使 $q$ 沿每轨恒定，由[读回 (10)](flow.md) 往过去任意多步可知每条磁轨道固定，于是 07 消漂给 C。一般情形下 $C_Q$ 至少指数增长，(4) 没有给绝对收缩。可见把温度误当成可能造成临界回归的中性自由度会高估障碍，剩余的非热偶方向才需要新的严格估计。

## 4. 在整个条件比空间真正构造一个热坐标

(1) 还可以在这个特定闭集上作延拓。结论是对每个 $0<\zeta<\min(1,\nu)$，有实 $C^{1,\zeta}$ 函数 $\tau$ 定义在整个 $\mathcal B^+$ 上，满足
$$
        \tau(Q)=0,\quad D\tau(Q)=\ell_Q,\quad
        D(\tau\circ\mathcal R)(Q)=c(Q)D\tau(Q)
                                  \qquad(Q\in\mathcal K).            \tag{5}
$$
因而在临界字母集的开邻域内，$\{\tau=0\}$ 是一张真正的余维一 $C^{1,\zeta}$ 子流形，沿 $v_*$ 严格横截。这里只声称包含 $\mathcal K$，没有证明整张面在分块下不变，也没有将其余点都解释成物理临界模型。构造不要求 $\mathcal B^+$ 有光滑的等价范数。

$\mathcal K$ 具有有限上盒维数。事实上 $\mathcal R\mathcal K=\mathcal K$，它在邻域内映到紧嵌入的强空间且有局部一致导数界，由[有限维稿](dimension.md)第一节的覆盖迭代即得。令 $r_n=2^{-n}$，取 $\mathcal K$ 的内部 $r_n$ 网 $E_n$，$\#E_n\le C2^{Dn}$，此处 $D$ 可为任意足够大的常数。

给每一层配有限组范数至多一的线性测试 $\mathcal T_n$。对 $x,y$ 来自 $E_{n-1}\cup E_n\cup E_{n+1}$ 的每一对，加入一个在 $x-y$ 取到其范数的泛函，另在 $\ell_x\ne\ell_y$ 时加入
$(\ell_x-\ell_y)/\|\ell_x-\ell_y\|$。包含相反数和零。于是 $\log\#\mathcal T_n=O(n+1)$。置
$$
 d_n(z)=\lambda_n^{-1}\log\sum_{a\in\mathcal T_n}
                    \exp(\lambda_n a(z)),\qquad
 \lambda_n=C_1(n+1)/r_n .
$$
取 $C_1$ 充分大，则 $d_n$ 位于测试最大值与该值加 $r_n/10$ 之间，一阶导数至多一，二阶导数至多 $\lambda_n$，由加权方差公式。

为避免重叠数进入导数，取 $C^\infty$ 函数 $u:[0,\infty)\to[0,1]$，在 $[0,1.2]$ 等于一，在 $[3,\infty)$ 等于零，且在正集上
$$
 |u'|+|u''|\le C u(1+|\log u|)^4 .
$$
例如在右端用 $\exp(-1/(3-t))$，在内部光滑拼接。在点 $z$ 取 $a_i=u(d_n(z-x_i)/r_n)$，$x_i\in E_n$，$S=\sum a_i$。令
$$
 w_{n,i}=a_i \omega(S)
$$
其中 $\omega$ 在 $S\ge 3/4$ 为 $1/S$，在零附近为一，正且光滑。则每一层权在 $\mathcal K$ 的一个开邻域内和为一，全空间上
$$
    \sum_i\|D^j w_{n,i}\|\le C(n+1)^C r_n^{-j},\qquad j=0,1,2 ,
$$
且 $j=0$ 时右端可取常数。为证，可将 $a_i<(\#E_n+2)^{-2}$ 的项按 $a_i(1+|\log a_i|)^4\le C\sqrt{a_i}$ 计，其余项按 $C(n+1)^4a_i$ 计。于是各阶未归一导数之和至多相应幂乘 $1+S$，再用 $|\omega^{(k)}(S)|\le C_k(1+S)^{-1-k}$。

写 $L_x(z)=\ell_x(z-x)$。在相邻两层的两权或它们导数支撑相交处，测试的选择给
$$
 \|x-y\|\le 6r_n,\qquad
 |(\ell_x-\ell_y)(z-x)|\le 3r_n\|\ell_x-\ell_y\| .
$$
因此由 (1)，$|L_x(z)-L_y(z)|\le C r_n^{1+\nu}$，一阶差至多 $C r_n^\nu$。即使 $z$ 在范数下距所有网点很远，这两项仍然成立。首层另把归一化的 $\ell_x$ 本身加入测试，使 $L_x$ 在相应支撑上有界。定义
$$
 \tau(z)=\sum_{x\in E_1} w_{1,x}(z)L_x(z)+
 \sum_{n\ge1}\sum_{x\in E_n,\ y\in E_{n+1}}
       w_{n,x}(z) w_{n+1,y}(z)(L_y(z)-L_x(z)).
$$
此处 $w_{n,x}$ 是按中心重记下标。第 $n$ 个增量的 $j=0,1,2$ 阶一致范数至多 $C(n+1)^C r_n^{1+\nu-j}$。一、二阶插值给一阶导数的 $\zeta$ 阶 Hölder 半范数可和。故级数在全空间给所需正则性。对 $Q\in\mathcal K$，每一有限部分和在该点附近望远镜为最后一层的仿射平均。参与的中心距 $Q$ 不超过 $5r_n$，因为可取同层网点逼近 $Q$ 再用点对测试。此时 $L_x(Q)=O(r_n^{1+\nu})$，$\ell_x=\ell_Q+O(r_n^\nu)$，结合权导数界得 (5) 的前两式。末式由热协向量的精确传递即得，局部图由 $D\tau(Q)v_*=1$ 给出。

在热锥稿的同一原格实现中，也可不从割线出发，任取实际过去和充分小的负幅 $a$。由该稿 (7)–(9) 与渐近热幅的唯一性，得到一条实际升温字母条件比 $Q(a)$，且 $\ell_{Q(0)}(Q(a)-Q(0))=a+O(a^2)$，$\|Q(a)-Q(0)\|\le C|a|$。故 $\tau(Q(a))=a+O(|a|^{1+\zeta})$。这个横截读数经物理升温定向，扩充到临界集之外时有任意性。
