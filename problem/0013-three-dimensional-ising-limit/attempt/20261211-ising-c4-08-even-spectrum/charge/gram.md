# 一枚外磁点和有限个截锥内磁多项式

Lacia，ising-c2-08。采用[一次模位移 (1)–(8)](shift.md)及其候选输入，另用 t13v 的[面磁能量界与实网 (2)–(5)](../../20261211-ising-kac-fold/modular/energy.md)、[楔对偶](../../20261211-ising-kac-fold/modular/wedge.md)与[本端截锥的标准实空间 (1)](../parabola.md#几何生成元)。固定一枚实际切线 $X$，$K_X(1)=1$。本页将一次位移的上界换成只含磁场有限阶矩的一族有限矩阵不等式。没有得到该上界的符号。

## 有限表

光向坐标、右楔 $W$ 和 $\lambda>0$ 同[位移稿](shift.md)。取
$$
   C=\left\{-1/\lambda<u<0,\quad
             v>\frac{\lambda y^2}{2(1+\lambda u)}\right\},\qquad
   p'=(1,-1/8,0).
$$
$C$ 是右楔内的一个真实截锥，$p'$ 在左楔内。把 $\phi(p')$ 理解成紧含左楔的实光滑近似单位的极限。

取任意有限表 $A_1,\ldots,A_n$，每项是实紧支光滑时空磁窗在 $C$ 内的**奇次数乘积**，可各有不同次数。设 $\omega$ 是该切线的真空态，内积对第二槽线性，写
$$
   G_{ij}=\omega(A_i^*A_j),\qquad
   H_{ij}=\omega(A_j A_i^*),\qquad
   u_i=\omega(A_i^*\phi(p')) .
$$
$u$ 为列向量，不与光向坐标混用。$G,H$ 具有同一零空间，去掉线性相关的列及相应的行。对正定表用通常的矩阵几何平均
$$
      G\mathbin{\#}H=G^{1/2}(G^{-1/2}HG^{-1/2})^{1/2}G^{1/2}.
$$
则有
$$
 \boxed{\qquad
     L_X(\lambda)=\sup_{\text{有限表}}
                             u^*(G\mathbin{\#}H)^{-1}u .
        \qquad}                                                     \tag{1}
$$
上确界中甚至可要求磁窗在时间变量属于任意预先固定的 Gevrey 阶 $\sigma$，其中 $1<\sigma<1/\beta$，$\beta<3/4$ 为磁上幂。

因此，若每枚实际切线、每个这样的有限表均有
$$
 \boxed{\qquad
            uu^*\ \le\ K_X(\sqrt{1+\lambda})\;G\mathbin{\#}H ,
        \qquad}                                                     \tag{2}
$$
取同一 $\lambda>0$ 即推出完整 Comparator C。反过来，若 C 失败，则对每个给定 $\lambda>0$，至少有一枚实际切线和一个有限表严格违反 (2)。已知 $G,H,u$ 即可作检验，逆矩阵和正平方根都只在有限维中使用。整个表须检验一个联合不等式，单列分别满足标量不等式一般不足。

## 外点的连续泛函

以下只取磁场自身的局域网。写 $\Delta_C,J_C,S_C$ 为截锥的模算子、模共轭和 Tomita 算子。由 $C=C_{\lambda/2}$ 和[截锥式 (1)](../parabola.md#几何生成元)，有
$$
           J_C=V_{\lambda/2}J_W V_{-\lambda/2}=V_\lambda J_W,
                   \qquad V_t=e^{itQ}.
$$
第二个等号用 $J_W Q J_W=Q$ 及反酉性。若用增广实网，奇空间不变，理由见[位移稿首节](shift.md#一次比较)。

取 $p=(-1,1/8,0)$ 处实紧支磁窗近似，记其真空波为 $x_j$，镜窗波 $x'_j=J_W x_j$。$x'_j$ 属于 $C$ 的实空间的辛补，故 $\Delta_C^{-1/2}x'_j=J_C x'_j$。按[位移稿 (3)](shift.md#实楔上的读法)，
$$
       \|\Delta_C^{-1/4}x'_j\|^2
         =\langle x'_j,J_Cx'_j\rangle
         =\langle J_Wx_j,V_\lambda x_j\rangle
         =\|e^{-\lambda Q/2}\Delta_W^{1/4}x_j\|^2 .
$$
对任意两项的差也成立，且 $\Delta_W^{1/4}x_j\to\psi_X$。故
$$
      w=\lim_j\Delta_C^{-1/4}x'_j,\qquad
      \|w\|^2=L_X(\lambda),\qquad
      \lim_j\langle v,x'_j\rangle=\langle\Delta_C^{1/4}v,w\rangle
                   \quad(v\in\operatorname{Dom}\Delta_C^{1/4}).      \tag{3}
$$
这里的极限不依赖近似单位。特别给出 $u_i$ 的严格定义，避免对锐点向量的普通范数作假设。

## 由有限图取上确界

先取任一在 $\operatorname{Dom}S_C$ 的奇部分按图范数稠密的复线性子空间 $\mathcal D$。$w$ 为奇，$\Delta_C$ 约化奇空间。在 $\mathcal D$ 的有限张成空间上取基 $v_i$，设
$$
       G_{ij}=\langle v_i,v_j\rangle,\qquad
       H_{ij}=\langle S_Cv_j,S_Cv_i\rangle,\qquad
       u_i=\langle\Delta_C^{1/4}v_i,w\rangle .
$$
因 $S_C$ 反线性且为对合，两表零空间相同。对 $t>0$ 有
$$
 \begin{aligned}
       u^*(H+tG)^{-1}u
         &=\sup_{0\ne v\in\operatorname{span}\{v_i\}}
              \frac{|\langle\Delta_C^{1/4}v,w\rangle|^2}
                   {\|S_Cv\|^2+t\|v\|^2},\\
       \sup_{\text{有限表}} u^*(H+tG)^{-1}u
         &=\langle w,\Delta_C^{1/2}(\Delta_C+t)^{-1}w\rangle .
 \end{aligned}                                                       \tag{4}
$$
第一式由有限维 Cauchy 不等式，第二式先取图闭包，再令 $v=(\Delta_C+t)^{-1/2}z$。取递增的有限表，其并在图中稠密，第二式对一切 $t>0$ 都是第一式的递增极限。图空间可分，故可以使用同一列。将 (4) 按 $dt/(\pi\sqrt t)$ 积分。对每个 $a>0$，
$$
       \frac1\pi\int_0^\infty\frac{\sqrt a}{a+t}\,\frac{dt}{\sqrt t}=1 ,
$$
而 $\Delta_C$ 无核。右边给 $\|w\|^2$。左边先对 $G^{-1/2}HG^{-1/2}$ 对角化，得每个表的 $u^*(G\mathbin{\#}H)^{-1}u$。由单调收敛即得 (1) 的图空间版。这一步没有把压缩后开平方根当作开平方根后的压缩。

## 有限阶磁矩给出图核

记 $D$ 为普通时间能量，$N=1+D$，$\mathcal D_\infty=\bigcap_k\operatorname{Dom}N^k$。t13v 的[实时间网 (2)–(3)](../../20261211-ising-kac-fold/modular/energy.md#实时间测试及自伴性)给任意实紧支光滑 $f$ 的场 $\phi(f)$ 在此域本质自伴且保持此域。有限乘积 $A$ 的闭算子乘积在自然域上稠密定义，因其形式倒序伴随在 $\mathcal D_\infty$ 上有定义，前者可闭。每一因子与交换代数中的酉强交换，故自然域上的乘积之闭包从属于局域代数。这里取自然域上乘积的闭包，无需先把 $\mathcal D_\infty$ 断言成乘积的核。极分解截断同时在真空和伴随真空上收敛，得到
$$
            A\Omega\in\operatorname{Dom}S_C,\qquad
                       S_C A\Omega=A^*\Omega .
$$
因此图空间版 (1) 中的三项确实是首节的矩。

下面按[本端能量带展开 (5)](../criterion.md#从磁多项式到有界算子)核对这些向量给出整个图核。只需在明确的测试类上控制幂级数。取 $1<\sigma<1/\beta$ 和 $\beta<p_0<1/\sigma$，固定由有限多个实磁窗组成的字母表，每个窗支在 $C$ 紧子集，且对时间为 Gevrey 阶 $\sigma$，即
$$
       \|\partial_t^j f\|_\infty\le C^{1+j}(j!)^\sigma .
$$
可取通常全变量 Gevrey 窗。由[能量估计 (2)–(3)](../../20261211-ising-kac-fold/modular/energy.md#不损失面积维数的能量界)及时间微分，
$$
        \|(\operatorname{ad}_D^j\phi(f))N^{-p_0}\|
                                \le C^{1+j}(j!)^\sigma .
$$
设 $P_k=\mathbf1_{[k,k+1)}(D)$。谱带相距 $\Delta=|k-l|-1>0$ 时，在两带间解一次 $D_k B-BD_l=F$ 的逆范数至多 $1/\Delta$，因为按高能端在左的次序积分 $e^{-tD_k}F e^{tD_l}$ 即得，反向交换符号。迭代 $j$ 次取 $j$ 为 $c\Delta^{1/\sigma}$ 的整数部，$c>0$ 足够小，得到
$$
           \|P_k\phi(f)P_l\|\le C(1+l)^{p_0}
                                     e^{-c'|k-l|^{1/\sigma}} .      \tag{5}
$$
相邻带用零阶界。对任意长度 $m$ 的字 $A$，在各因子间插入这些带，记由真空起每次指标变化为 $d_i$。所有指标均小于等于 $\sum |d_i|$。令 $T=\sum|d_i|^{1/\sigma}$，则 $\sum |d_i|\le T^\sigma$。于是有
$$
 \begin{aligned}
        \|A\Omega\|&\le C^m\sum_{d\in\mathbb Z^m}
                           (1+T^\sigma)^{mp_0}e^{-c'T}\\
                   &\le C_1^m (m!)^{\sigma p_0}.                    \tag{6}
 \end{aligned}
$$
最后一步用一半指数付多项式，余下的和分成 $m$ 份。固定字长时允许在末带乘任意固定阶能量权，故逐带展开在共同光滑域收敛，等于原乘积。相同的 (6) 适用于倒序。

由 $\sigma p_0<1$，有限多个 $e^{it_i\phi(f_i)}$ 的乘积在真空上按多重幂级数绝对收敛。按总字长 $m$ 求和，标量系数总和受 $(\sum |t_i|)^m/m!$ 控制。等号可从最右端开始用自伴算子的解析向量展开，逐次作用左一因子，每步已展开部分由绝对收敛换序，未展开酉算子有界。对伴随乘积同样成立，故总字长截断在 Tomita 图中收敛。翻号奇投影恰留下奇次数部分。

最后，紧支实 Gevrey 窗在任意给定实紧支光滑窗周围可用小支撑 Gevrey 近似单位取得，在稍大紧集内按光滑拓扑收敛。由实时间能量界在共同自伴核上收敛，因而强预解收敛，指数酉强收敛。故这些酉生成整个磁场网在 $C$ 的代数。有限乘积的复张成按有界强星逼近给出 Tomita 图核，再取奇投影即证所需稠密性。表项可限制为字，因为任一有限组线性组合均包括在某个有限字表的张成空间里。

## 数据的范围

(1) 的每个表只需有限个 Wightman 磁矩。例如最大字长为 $m$ 时最高阶不超过 $2m$。给外点加实窗时，由 t13v [与 OS 重构的一致 (4)](../../20261211-ising-kac-fold/modular/energy.md#与-os-重构的一致)，这些分布由对应阶的分离虚时间欧氏磁矩唯一确定。先取各有序时间差严格正虚部，以实时间测试取边值，再按 (3) 送外点窗宽趋零。若 (2) 失败，某个固定的足够小外窗仍给严格违例。这里没有将一般实时间边值认作同一组实欧氏坐标的磁矩，也没有声称只需一份预定的有限阶数或一个预定的表。
