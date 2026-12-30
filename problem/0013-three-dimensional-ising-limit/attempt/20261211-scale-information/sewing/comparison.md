# 一个确定的实场配分比直接比较任意两种格距

ising-04，Lacia。目标为[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。$E$ 只取这个原模型的期望。两张指数权是原场的辅助读数。

采用[行列式稿的原格比较 (4)–(7)](determinant.md)、[真实远磁荷恢复 (1)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[真体谱](../intertwine/momentum.md)及[格胞换算](../../20261211-tangent-uniqueness/transport/mesh.md)、[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的同题候选前提。这次**无需 07 端消漂、尺度律、应力或任何伸缩导数**。与[单整数判据](determinant.md)共用的部分只有原格估计、静态磁荷及紧性输入。新比较用到两个半径同时增大，比例可以任意。仍缺下文 (1) 的右边。

## 结论

给两个整数 $R\le S$，按下一节在同一张原格上指定两个有限实线性读数 $T,Y$。它们只依赖于这两个整数、一份预置表及三个原格标准差 $c_R,c_S,c_{S^2}$。定义
$$
         P_{R,S}=\log\frac{E e^{T+Y}}{E e^T},
                   \qquad E_T F=\frac{E[e^T F]}{E e^T}.
$$
则
$$
  \boxed{\qquad
      \text{C}\quad\Longleftrightarrow\quad
               \limsup_{\substack{R\to\infty\\S\ge R}} P_{R,S}\le0
       \quad\Longleftrightarrow\quad
               \lim_{\substack{R\to\infty\\S\ge R}}
                        \operatorname{Var}_{T}(Y)=0 .
      \qquad}                                                       \tag{1}
$$
第一项上极限等于 $\lim_{L\to\infty}\sup_{S\ge R\ge L}P_{R,S}$。也可在两个右边都只看 $S\ge R^2$。一旦右边成立，配分对数差的全极限为零。两张实场在每一站同号，第二张相对第一张只作一致趋零的乘法微调。事实上下文还给出
$$
                  \sum_{\rm cell} t_{\rm cell}^2\to0,\qquad
                         E[Y^2]\to0 .                              \tag{2}
$$
第二项是在未倾斜的原场中。若 C 失败，存在一列 $S\ge R^2$，在相同确定权 $e^T$ 下 $Y$ 的方差与 $P_{R,S}$ 却都有严格正下盖。

## 一次指定几何和模板

令 $c_L$ 是同一固定严格正高斯体窗在原格半径 $L$ 的磁密度标准差，$X_L$ 是相应的归一化场。沿用[行列式稿的窗表](determinant.md#固定一次窗表)，只把有限有理组合的系数限制为**非负**，故全部 $f_j$ 都非负。具体地，取非负光滑紧支体概率窗 $\varphi$，枚举非零有限非负有理组合 $u$，基本项为 $l^3\varphi(l(\cdot-z))$，$l\in\mathbb N_{>0},z\in\mathbb Q^3$。将所取的 $u$ 与全部正整数 $m$ 配对枚举，记第 $j$ 组为 $(u_j,m_j)$，$r_j\ge2$ 为覆盖 $u_j$ 支撑的最小整数立方半径。仍取
$$
          f_j=\frac{u_j}{m_j(1+r_j^{10}\|u_j\|_{C^1})}.
$$
$B=(0,1)^3$ 的第 $j$ 条带取 $2^{-j}<x_1\le 2^{-j+1}$。不再交替振幅，也不对 $f_j$ 取导窗。

记宏观半径 $H=S^2$。用两类小胞，类别 $\lambda=1,2$ 的局部格半径分别为 $L_1=R,L_2=S$。对这两类置
$$
       K_\lambda=H/L_\lambda,\qquad
       A_\lambda=c_{L_\lambda}/c_H,\qquad
       D_\lambda=\lceil\log(2+K_\lambda)\rceil,\qquad
       b_\lambda=\max(1,\lfloor(A_\lambda^2D_\lambda)^{1/3}\rfloor).
$$
$K_\lambda$ 允许非整数。取
$$
        n=b_2,\qquad m=\max(1,\lfloor b_1/n\rfloor),\qquad
        n_2=n,\quad n_1=mn,\quad N_\lambda=n_\lambda^3,\qquad
                  t_\lambda=A_\lambda/(2N_\lambda).
$$
因 $c_R/c_S\gtrsim(S/R)^a$，有 $b_1\gtrsim b_2$，故 $N_\lambda\asymp A_\lambda^2 D_\lambda$。把 $B$ 等分成 $n^3$ 个立方。在每个立方的中心放一枚第二类小胞。在该立方三个坐标都最小的角落取边长 $1/(4n)$ 的子立方，等分为 $m^3$ 份，每份中心放一枚第一类小胞。记全部中心为 $p_i$，类别为 $\lambda_i$，取站心 $y_i=\lfloor Hp_i\rfloor$。于是
$$
   |p_i-p_j|_\infty\ge c\max(n_{\lambda_i}^{-1},n_{\lambda_j}^{-1})
                                                   \qquad(i\ne j).   \tag{3}
$$
各类中心单独看，对连续空间测试都趋于均匀体积测度，因每个边长 $1/n$ 的立方中各类点数固定。两类没有重叠，也没有要求 $m$ 有上界。两类即使 $R=S$ 也照用这两处位置。

对每个中心，以下简写 $\lambda=\lambda_i$。若 $p_i$ 在第 $j$ 条带且 $r_j\le\sqrt{D_\lambda}$，用 $f^{(i)}=f_j$，其余用零窗。令
$$
  \begin{aligned}
     Q_i(v)&=\frac1{c_{L_\lambda} L_\lambda^3}
                   \sum_{x\in\mathbb Z^3} v((x-y_i)/L_\lambda)\sigma_x,\\
     f_i^+&=\tau_{D_\lambda e_1} f^{(i)},\qquad
     f_i^-=\theta f_i^+,\qquad \tau_z f=f(\cdot-z),
  \end{aligned}
$$
其中 $\theta$ 为第一坐标反射。取 $\zeta_1=1,\ \zeta_2=-1$。令
$$
        T=\sum_i Q_i(f_i^+-f_i^-),\qquad
        Y=\sum_i\zeta_{\lambda_i}t_{\lambda_i}Q_i(f_i^++f_i^-).
                                                                    \tag{4}
$$
每个胞内的两个半窗于大 $R$ 分离，且 $D_\lambda n_\lambda/K_\lambda\to0$ 一致，故异胞也分离。$T+Y$ 只是将各正负半窗的系数分别乘 $1+\zeta_\lambda t_\lambda$ 和 $1-\zeta_\lambda t_\lambda$。$\sum_i t_{\lambda_i}^2=O(\sum_\lambda D_\lambda^{-1})$。亦可任意预先更换各胞中 $T$ 的整对符号而保持 $Y$ 不变，下面的极限公式一致。上述 (4) 固定全组同一方向已足够。

## 联合极限与定量分离

任取 $R\le S$ 同时趋于无穷的一列，有联合子列使
$$
                   X_R\Rightarrow Z_1,\qquad X_S\Rightarrow Z_2,
                   \qquad X_H\Rightarrow X .
$$
这里指三份边际收敛，不要求任何跨层耦合。定义条带常值函数，$B$ 外为零，
$$
         a_Z|_{B_j}=d_Z(f_j)=DL_Z(f_j)[f_j],\qquad
                         w=a_{Z_1}-a_{Z_2}.
$$
在上述子列上，对每个实数 $u$ 有
$$
 \boxed{\qquad
          E_T e^{uY}\ \longrightarrow\ E_X e^{uX(w)},\qquad
          \operatorname{Var}_T Y\ \longrightarrow\ E_X X(w)^2 .
       \qquad}                                                      \tag{5}
$$
固定模板表下 $a_Z$ 对全部 $Z$ 一致有界。令 $\delta_j=d_{Z_1}(f_j)-d_{Z_2}(f_j)$。对应的两个极限满足
$$
   \boxed{\quad
     c\sum_{j\ge1}2^{-3j}\delta_j^2
          \le E_X X(w)^2\asymp \log E_X e^{X(w)}
          \le C\sum_{j\ge1}2^{-j}\delta_j^2 .
         \quad}                                                     \tag{6}
$$
所有常数对三条切线统一。特别地，宏观切线 $X$ 可以完全未知。

### 两种局部半径使用同一个乘积展开

重述[原格一处比较 (5)](determinant.md#直接在同一张原格上求和)在这里的尺度。令 $M_L(v)=E e^{Q_i(v)}$，$L=L_{\lambda_i}$，$L_L(v)$ 为相应的远磁荷，即 $c_L\ell_{\rm lat}(e^{Q_i(v)})/M_L(v)$。简记
$$
       a_i=f_i^+-f_i^-,\qquad v_i=u\zeta_{\lambda_i}(f_i^++f_i^-),
                   \qquad\alpha_i=DL_L(a_i)[v_i].
$$
取 $\varphi_L$ 为固定 $\varphi$ 除以其原格质量。在第 $i$ 处给 $\exp Q_i(a_i+t_\lambda v_i)$、$\exp Q_i(a_i)$、$\exp Q_i(t_\lambda\alpha_i\varphi_L)$ 分别除以各自的单处均值，记为 $P_i,P_i^0,P'_i$。按[格磁荷的统一上盖](determinant.md#单胞的真实磁荷)，$\alpha_i$ 一致有界，且在每个固定条带、每个类别中一致有
$$
                     \alpha_i=2u\zeta_\lambda\,d_{Z_\lambda}(f_j)+o(1).
                                                                    \tag{7}
$$
只用 $L_\lambda\to\infty,\ D_\lambda\to\infty$，不要求二者有任何速率关系。镜奇性给 $L_L(a_i)=0$ 及 $D\log M_L(a_i)[v_i]=0$，均在原格精确成立。

展开 $\prod_i[1+(P_i-1)]$ 等式中的任一非空出现子集 $I$，记
$$
       \rho_i=\min\big(\{1\}\cup\{|p_i-p_j|_\infty:j\in I,\ j\ne i\}\big).
$$
由 (3)，每个 $\rho_i\ge c/n_{\lambda_i}$。在各自半径 $c_0 H\rho_i$ 的缓冲盒给定外部，按[原格一处比较](determinant.md#直接在同一张原格上求和)，有
$$
 \begin{aligned}
   |E[P_i-P'_i\mid\text{外部}]|+|E[P_i^0-1\mid\text{外部}]|
                   &\le o(1) N_{\lambda_i}^{-1}\rho_i^{-2b},\\
   |E[P'_i-1\mid\text{外部}]|
                   &\le C N_{\lambda_i}^{-1}\rho_i^{-2b} .
 \end{aligned}                                                      \tag{8}
$$
确实该稿中 $A,D,n$ 依次改为 $A_\lambda,D_\lambda,n_\lambda$，比例 $\tau$ 改为 $D_\lambda/(K_\lambda\rho_i)$，并用 $N_\lambda t_\lambda/A_\lambda=1/2$。格上误差乘 $N_\lambda\rho_i^{2b}$ 后至多为
$$
   C\big[(D_\lambda n_\lambda/K_\lambda)^\eta
           (D_\lambda^{1+2b}+D_\lambda^b)+t_\lambda\big]\to0 .
$$
这只用每一层自己的两种半径比 $K_\lambda\to\infty$ 及 $n_\lambda\lesssim K_\lambda^{2b/3}D_\lambda^{1/3}$。格心取整仍保留分离。两个真实背景的局部指数均值可以很大，只有在各处分别除掉它们以后才用 (8)。

### 不同密度的最近距离

对任意 $k\ge1$，
$$
      \sum_{|I|=k}\prod_{i\in I} N_{\lambda_i}^{-1}\rho_i^{-2b}
                         \le \frac{C^k}{(k!)^{1-2b/3}} .             \tag{9}
$$
在每个 $p_i$ 处取半径 $c_1/n_{\lambda_i}$ 的小立方 $Q_i^*$，$c_1$ 固定充分小。由 (3) 它们全部互离且可留在 $B$。对 $x_i\in Q_i^*$，任意两点的新距离与原距可比。用 $Q_i^*$ 的体积常数倍代掉 $N_{\lambda_i}^{-1}$，对有序不同标号积分，再除 $k!$。各乘积区域不交，故只需普通连续域上的
$$
       \frac1{k!}\int_{B^k}\prod_{i=1}^k
          \min(1,\min_{j\ne i}|x_i-x_j|_\infty)^{-2b}\,d^{3k}x
             \le \frac{C^k}{(k!)^{1-2b/3}} .
$$
$k=1$ 时最近距离取一。此式可直接由[单网格最近距离 (5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)传递，对独立均匀的 $k$ 个点同时取越来越细的等分网格中心，保留中心互异时的被积式，几乎处处趋于目标值。用 Fatou 即可。此处未按点数较多的一层粗暴代替两种权重。

(8)–(9) 配合不交缓冲的条件独立，按子集大小求和，得到 $E\prod P_i-E\prod P'_i=o(1)$ 及 $E\prod P_i^0=1+o(1)$。单胞配分的一次项为零，二次及以上合计 $O(\sum t_{\lambda_i}^2)=o(1)$。因此
$$
              E_T e^{uY}=(1+o(1))
                     E\exp\left(\sum_i t_{\lambda_i}\alpha_i
                                           Q_i(\varphi_{L_{\lambda_i}})\right)
                           +o(1).                                  \tag{10}
$$

### 传递两类宏观窗

(10) 中的指数可在 $X_H$ 单位写成各类真实格质量一的窗，每枚总权为 $\alpha_i/(2N_\lambda)$。由 (7)，各类单独的经验测度弱趋于 $u\zeta_\lambda a_{Z_\lambda}(x)\,d^3x$。从有限条带到全部条带用最后一段体积 $2^{-J}$ 及边界层厚度 $O(1/n)$，乘统一系数上盖。每类单独同胞二次费用为 $O(A_\lambda^2/N_\lambda)=o(1)$。异胞的固定近距带 $\delta$ 内，用该类最小距 $\gtrsim1/n_\lambda$ 及二点行和，其总费用至多 $C(\delta+1/n_\lambda)^{3-2b}$。在正距离上由格二点连续模及 $X_H\Rightarrow X$ 传递，见[行列式稿的宏观实窗](determinant.md#宏观实窗)。因此每一类读数都可在同一原格的二次均方中逼近相应的固定光滑宏观窗，再将光滑逼近误差送零。两类相加只用三角不等式，不假设独立。每类绝对窗有一致二阶费用，故有一致实指数矩，证 (5)。

对不带 $e^T$ 的原始 $Y$，在每类中相同的宏观窗论证将 $\alpha_i\varphi_{L_\lambda}$ 换成 $\zeta_\lambda(f_i^++f_i^-)$。小窗位置偏移至多 $O(D_\lambda/K_\lambda)=o(1/n_\lambda)$。每类单独的极限密度变为 $\zeta_\lambda\int f_j$，两个类别完全抵消。逐子列紧性即给 (2) 第二项。

### 窗的比较

二点行和在固定盒一致有界，故 $E_X X(w)^2\le C\sum_j 2^{-j}\delta_j^2$。对相反方向，取条带 $B_j$ 内的光滑概率窗 $\psi_j$，只在第一坐标按条带宽度变换一个固定模板，其余坐标同一紧支窗。它们支撑互离，$\|\psi_j\|_{H^1}^2\le C2^{3j}$。真体谱 $c_X$ 的倒数满足
$$
                  c_X(p)^{-1}\le C(1+|p|^2),
$$
由[谱比较](../intertwine/momentum.md)及 $a>1/2$。故对任一有限实系数表，
$$
        \left|\sum_j a_j\delta_j\right|^2
              =\left|\int w\sum_j a_j\psi_j\right|^2
              \le C E_X X(w)^2\sum_j 2^{3j}a_j^2 .
$$
取上确界得下盖。由[有号次高斯 (1)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)，$\log E_X e^{X(w)}\le C E_X X(w)^2$。反向用翻号给 $E_X e^{X(w)}\ge1+E_X X(w)^2/2$ 及方差一致有界，证 (6)。

## 回到 C

若 $(d_{Z_1}(f_j))_j=(d_{Z_2}(f_j))_j$，对每一枚枚举方向 $u$，实解析性使 $s\partial_s L_{Z_1}(su)=s\partial_s L_{Z_2}(su)$ 对全部实 $s$ 成立。两函数在零点都为零，故 $L_{Z_1}(u)=L_{Z_2}(u)$。用非负近似恒等核、有理平移及正有理 Riemann 权，可在固定支撑内逼近任何非负光滑紧支窗。故两条切线的远磁荷在全部这样的窗上相同。由[远磁荷恢复 (5)](../../20261211-tangent-uniqueness/transport/charge.md)，它们同律。

若所有归一化切线同律，(5) 对任意联合子列的极限右边为一，方差极限为零。若有两条不同的切线，可以先从实现第一条的整数列取 $R$，再在实现第二条的整数列上取 $S\ge R^2$，使两层分别趋于这两条切线，再抽出 $X_H$ 的极限。按上段有某个固定 $j$ 满足 $\delta_j\ne0$，(5)–(6) 给严格正下盖。此处任意两列的相对速率均不影响比较。由格距换算和量词归约得到 (1)，含全正实格距、全部混合矩与任意确定正单位下非零弱切线的比较，未对格上单位要求纯幂。

目前的缺口很具体。(2) 中测得的两种小量尚未能推出带 $e^T$ 的方差也小。逐站实场协方差上盖只能使用绝对权，直接应用会丢掉两类之间的抵消。
