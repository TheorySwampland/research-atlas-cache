# 三次接触中向外移动一枚标记

ising-max-09，Lacia。候选。模型为三维最近邻单位耦合 Ising 在精确临界、零场、无限体积自由态下的实际磁切线。下文只对同一场的固定倍率比较。**结论**是排除同窗三次近取等轮廓中一类薄的放大极限，包括任意有一处非零直线密度的轮廓。既不假定混合三次序，也不要求轮廓在邻域内有有限三点能量。尚未得到任意形状同窗三次一致严格差。

## 口径和版本

* 场对取 01 [形状稿 (1)、(9)][shape]（8c96905c）。宏观 $Y=bX(\ell\,\cdot)$，$b>0$，$\ell>0$ 且 $\ell\ne1$，在全排名最优比 $m(X,Y)=1<m(Y,X)$ 的单位下取任一共同短距极限对 $(U,V)$，$K_U(1)=1$，$V=bU(\ell\,\cdot)$。同一长度任意伸缩后同除以第一场轴距一二点根，所得对仍在共同紧族 $\mathcal K$ 中。记 $K_Z(r)=E Z(0)Z(r e_1)$，$g_Z=\sqrt{K_Z}$。滑动幂 $1/2<\alpha\le\beta<3/4$，在 $s\ge r>0$ 有 $c(r/s)^{2\beta}\le K_Z(s)/K_Z(r)\le C(r/s)^{2\alpha}$。只用固定窗首根严格差给出的
  $$
       b^{2j}K_U(\ell^j)\ \ge\ c q^{-2j},
             \qquad j\ge0,\quad 0<q<1 .                         \tag{1}
  $$
  取任意伸缩后也有同一常数。此处没有用纯幂。
* $p_Z$ 是虚磁荷 $[t^3]J_Z(tf)$ 的三次核，$P_Z$ 是相应三次型。用 01 [三次核 (3)][cubic]（1c0d5cd5）、[热核 (1)–(5)、(8)][thermal]（4bd22e4e）。核在正直径处连续，允许两点重合，$p_Z(x,y,z)\asymp K_Z(\operatorname{diam}(x,y,z))$，$p_V(x,y,z)=b^2p_U(\ell x,\ell y,\ell z)$。每条边都伸长或保持时 $p_Z$ 不增，见本端[三边伸长 (3) 下文][edge]（5c3f0bba，$\rho_Z=6p_Z$），采用 t13t [共面连接矩 (2)][plane]（e0a8b8ce）。只用非严格单调。各项的原格及极限输入均保留候选状态。
* 写 $\Gamma=p_V-p_U$，$\Delta=P_V-P_U$。同窗序 $\Delta(f)\ge0$ 由 01 [相位传递 (4)][transfer]（514f31c5）给出。用 01 [极值轮廓 (2)、(3)、(10)–(12)][profile]、[截断势 (3)][force]（均为 4bd22e4e）。对轮廓 $\nu$，远距可能有一枚与观察点无关的常数，记实际的一阶势为 $\mathcal V\ge0$，$D(a)\ge0$ 为该稿 (10) 的极限。另一种可用的 $\nu$ 是任意有限质量、有限三点能量且 $\Delta(\nu)=0$ 的正测度，此时 $\mathcal V(x)=\iint\Gamma(x,y,z)d\nu(y)d\nu(z)$，$D(a)=\Delta(a\nu)$。

## 结论

对上述 $\nu$，取中心 $x_n$、尺度 $r_n>0$ 和质量单位 $m_n>0$，也可逐项取正交矩阵 $O_n$。令
$$
    \nu_n(E)=\nu(x_n+r_n O_n E)/m_n,\qquad
    \nu_n\longrightarrow\mu\quad\text{局部弱收敛},\qquad
    \nu_n(B_R(0))\le C R^d\quad(R\ge1).                           \tag{2}
$$
$d\ge0$，不要求 $r_n\to0$。也允许每项取不同的上述场对和相应轮廓。假设 $\mu$ 非零且非单点，存在 $s\ge0$、正交矩阵 $O$ 使
$$
                 Sx=\ell O x,\qquad \mu(SE)=\ell^s\mu(E)
                          \quad\text{对全部 Borel 集 }E.          \tag{3}
$$
以下三种情形任一均不可能。

* $d<\alpha+1/2$，$\mu$ 的支撑落在某个闭半空间。
* $d<\alpha+1/2$，$s<\alpha$，支撑任意。
* $d<\min(\alpha+1,2\alpha+\gamma)$，$\mu$ 的支撑落在某张平面。$\gamma>0$ 取[热核 (1)–(2)][thermal]的共同小幂。

只在极限 $\mu$ 要求 (3)。不用 $\nu_n$ 比例自相似，不要求 $\mu$ 有密度、无原子或局部能量有限。后文还有一版用同一场对下的分布不变性代替 (3)。

## 抵消碰撞后再取极限

给定 $a\in C_c^\infty(\mathbb R^3)$，$a\ge0$，以及随 $x$ 连续变化的一族非负光滑概率密度 $\rho_x(w)$。在 $x\in\operatorname{supp}a$ 时有共同紧支撑与统一上界，且 $\rho_x$ 随 $x$ 在一致范数下连续。写 $a_x=a(x)$，
$$
 \begin{aligned}
   J_a(x,y,z)&=(a_x^3+a_y^3+a_z^3)/3-a_xa_ya_z,\\
   p_Z(\rho_x,y,z)&=\int p_Z(w,y,z)\rho_x(w)\,dw,\\
   L_Z(\sigma;a,\rho)
      &=\int\left[J_a(x,y,z)p_Z(x,y,z)
          -\tfrac13\sum_{\rm cyc}a_x^3 p_Z(\rho_x,y,z)\right]
                                       d\sigma(x)d\sigma(y)d\sigma(z).
 \end{aligned}                                                     \tag{4}
$$
在全对角令 $J_a p_Z=0$。只对方括号一起积分。以上头两种增长范围称一阶版，第三种称二阶版，暂不限制支撑形状。二阶版还要求 $\int w\rho_x(w)\,dw=x$ 于 $\operatorname{supp}a$。

在 (2) 中以相同空间变换及共同场单位 $g_U(r_n)$ 取出的极限对记作 $(A,B)\in\mathcal K$，逐项原场可变。则
$$
                    \boxed{\quad L_B(\mu;a,\rho)
                           \le L_A(\mu;a,\rho).\quad}             \tag{5}
$$

先说明差式的来历。只看原坐标，将 $\rho_x$ 当作另测一枚标记。对原轮廓有
$$
   L_V(\nu;a,\rho)-L_U(\nu;a,\rho)
      = -D(a)-\int a_x^3\left(\int\mathcal V(w)\rho_x(w)\,dw\right)d\nu(x)
      \le0 .                                                       \tag{6}
$$
对于 (2) 的每一项，原坐标的远段可用其相应的增长上盖，常数可随项变化。核差的具体可积性见下节。有限三点能量真取等时，$\mathcal V=0$ 于 $\nu$ 几乎处处，由一阶变分得到 (6)。一般轮廓按[轮廓稿 (10)][profile]在有界区先将 $a_x^3$ 对称化，再保留远端的常数扣除。具体地，令 $\bar\Gamma(y,z)$ 和 $c$ 为该稿 (3) 的参考项，则
$$
    -D(a)=\int\left[J_a\Gamma
        -\tfrac13\sum_{\rm cyc}a_x^3\bar\Gamma(y,z)\right]d\nu^{\otimes3}
              +c\int a^3\,d\nu .
$$
该式也可把[截断势 (3)][force]外段的误差改写回其定义中的精确差得到。减去 (6) 右侧所用的势积分，$c$ 和全部 $\bar\Gamma$ 项逐项相消。这样保留了可能无穷的局部能量的作用，不将两份对角积分拆开。原坐标测试随上述相似变换推前，$\rho_x$ 当概率推前。换到 (2) 的单位，(6) 左侧除以 $m_n^3 K_U(r_n)$，符号不变。

## 单场极限的远尾

在有界区，$0\le J_a\le C_a\min(1,D^2)$，$D=\operatorname{diam}(x,y,z)$，故 $J_a p_Z$ 在全对角连续趋零，因为 $2\beta<2$。$p_Z(\rho_x,y,z)$ 局部连续且有界，先用 $K_Z(|w-y|)$ 的可积上盖去掉任意小邻域即可。两项关于场的收敛对各紧集一致。这里采用[三次核联合连续性][joint]（be4ad611），也可用本端[集中稿中的连续模][continuity]（f2007ec2）。

在紧区外，只需考虑 $x$ 在 $\operatorname{supp}a$，$T=\max(|y|,|z|)$ 充分大，$R=1\vee\min(|y|,|z|)$。因至少有一个 $a$ 因子为零，需控制的项为 $a_x^3[p_Z(x,y,z)-p_Z(\rho_x,y,z)]$ 及其轮换。令 $k=1$ 或 $2$ 标记两版。则
$$
   |p_Z(x,y,z)-p_Z(\rho_x,y,z)|
     \le C_{a,\rho}K_Z(T)
                 \left[T^{-k}+R^{-k}(R/T)^\gamma\right].           \tag{7}
$$
确实，若 $R\asymp T$，观察点只动外腿，对另外两点很近时用[热核 (5)][thermal]及显式二点腿，否则用 (8)。取到二阶时扣除一次 Taylor 项。若 $R\ll T$ 且 $R$ 大于测试范围的固定大倍数，移动观察点至 $w$，与较近点相距始终可比于 $R$。由[热核 (1)–(4)][thermal]，两点显式项付 $K_Z(T)T^{-k}$，近对热项与余项的 $k$ 阶导数付 $C R^{-k}A_Z(R)B_Z(T)\lesssim R^{-k}(R/T)^\gamma K_Z(T)$，其中 $A_Z,B_Z$ 是热近端与远端因子。若 $R$ 有界，热项直接用零阶上盖 $O(T^{-\gamma} K_Z(T))$，观察点与较近点重合也允许。显式项仍可扣一次项，故有 (7)。

按二幂层积分并略去固定测试的常数，远尾由以下级数尾控制，
$$
   \sum_T\left[
       T^{2d-2\alpha-k}
          +T^{d-2\alpha-\gamma}
                     \sum_{1\le R\lesssim T}R^{d+\gamma-k}\right].
                                                                    \tag{8}
$$
两重和都按二幂取值。恰在 $d<\min(\alpha+k/2,2\alpha+\gamma)$ 时有这里所需的可和性，一阶版中 $\alpha>1/2$ 使第二个限制自动满足。于是 (4) 对归一场族和 (2) 的整列，包括极限，在远端一致可截断。对原轮廓与原测试单独使用 (7) 时，[轮廓稿 (2)][profile]也足够，因为其增长可取 $d=\beta+\epsilon<\alpha+1/2$。据此传递 (6) 得 (5)。

## 从外侧取严格正费用

在结论的每一情形均可选固定 $a,\rho$，使
$$
           \inf_{Z} L_Z(\mu;a,\rho)>0,                             \tag{9}
$$
其中 $Z$ 遍取共同紧族第一分量。先取 $a$ 在一枚正质量小球上为一，在另一枚与它有正距的正质量小球上为零。$J_a$ 在含这两种点的三元组上为正。取一枚固定大球包含上述两球及 $\operatorname{supp}a$，$J_a p_Z$ 在该大球三次积上的积分有共同正下界。

第一种情形，取单位 $e$ 使 $\operatorname{supp}\mu\subseteq\{x:x\cdot e\le c_0\}$，先用点标 $w=x+t e$。当 $x\in\operatorname{supp}a\cap\operatorname{supp}\mu$ 且 $t$ 足够大时，$|w-y|\ge |x-y|$ 对全部支撑点 $y$ 成立，因平方差为 $t^2+2t(x-y)\cdot e$。于是对大球三次积之外的全部三元组，[三边序][edge]给出 (4) 方括号非负。大球内扣去的项一致为 $O(K_Z(t))$ 乘固定质量立方，取 $t$ 足够大即够。给定这个 $t$ 后，把点标以径向概率密度在半径 $\epsilon$ 内磨光。点标距整个支撑有正距，故固定紧集上一致收敛；在无穷远用 (7)–(8)，上盖只需一次矩、二次矩与共同支撑半径，不需磨光密度的一致上界。故可取固定充分小的 $\epsilon$ 使 (9) 成立。

第三种情形，以平面单位法向 $e$ 取等重的 $w=x\pm t e$。两种移动都增加两条边，且平均位移为零。用同一份径向磨光，整个证明可用二阶版 (7)。

第二种情形，由 (3) 在 $R\ge1$ 有 $\mu(B_R)\lesssim R^s$。因 $s<\alpha$，$J_a p_Z$ 本身在远端可积。改用一份固定光滑概率密度的 $t$ 倍概率伸缩作 $\rho_x$，支在 $B_t$，与 $x$ 无关。对 $|y|,|z|\le2t$，用 $K_Z(|w-y|)$ 先积 $w$，得 $O(K_Z(t))$，因 $2\beta<3$。外段按最大半径分层，直接用直径上盖。因此 (4) 扣除项之和至多 $C t^{2s-2\alpha}$，趋于零。这就证明 (9)。

## 只有比较倍率需要同步

对每个整数 $j\ge0$，令 $a_j(x)=a(S^{-j}x)$，$\rho_{j,x}$ 为 $\rho_{S^{-j}x}$ 经 $S^j$ 的推前。每次都是 (5) 允许的测试，二阶版的重心条件保持。由 (3)、旋转不变性和 $B=bA(\ell\,\cdot)$，
$$
    L_A(\mu;a_j,\rho_j)
       \ \ge\ L_B(\mu;a_j,\rho_j)
       = b^2\ell^{-3s} L_A(\mu;a_{j+1},\rho_{j+1}).
$$
迭代后在最后一项换元，得
$$
    L_A(\mu;a,\rho)
       \ \ge\ b^{2j} K_A(\ell^j)
             L_{A(\ell^j\cdot)/g_A(\ell^j)}(\mu;a,\rho).
$$
右侧按 (1)、(9) 趋于正无穷，左侧有限，矛盾。这里先对每个固定测试传递 (5)，再在同一对极限场上迭代。没有让 $j$ 随 (2) 的收敛列增大。

## 同一场对上的多种形状

实际上只要对每个 $j\ge0$，$\mu_j=(x\mapsto\ell^j x)_*\mu$ 都在**同一**对 $(A,B)$ 上满足 (5)。允许取得 $\mu_j$ 的列彼此不同，可各自平移、转动并调整正质量单位。这些操作只需改变 (5) 的测试或将两边乘同一正数。在第一、三种情形可完全去掉 (3)，第二种只保留 $\mu(B_R)\lesssim R^s$ 于 $R\ge1$。

确实对 $\mu_j$ 用 $a_j(x)=a(\ell^{-j}x)$ 和相应推前的 $\rho_j$。换元得到
$$
      b^{2j} L_{A(\ell^j\cdot)}(\mu;a,\rho)
         \ge b^{2j+2} L_{A(\ell^{j+1}\cdot)}(\mu;a,\rho).
                                                                    \tag{10}
$$
由 (1)、(9) 右侧趋于正无穷，矛盾。特别是若有一份测度形状的概率律，在 $\ell$ 倍推前并按任意可测方式调质量、平移和转动后不变，该概率律几乎处处都能在同一 $(A,B)$ 上实现 (5)，则上述三种几何条件发生的概率都为零。只用对所有非负整数步的满测度集合取交。若场对本身也随形状一起移动，单纯联合分布不变不保证同一形状的各倍率推前在同一场对上可用。

## 直线密度

若在某点 $x_0$ 有一列 $r_n\downarrow0$ 满足
$$
       r_n^{-1}\nu(x_0+r_n\,\cdot)\longrightarrow
                    c\,\mathcal H^1|_{\mathbb R e},\qquad c>0,
       \qquad \nu(B_r(x_0))\le C r \quad(0<r<1),
$$
则 (2) 可取 $d=1$。大球增长沿用轮廓稿 (2) 或有限总质量。极限满足 (3)，$s=1$，故不可能。这个结论只需一枚这样的点，允许别处有局部能量无穷的部分。特别地，任意有一段局部弧长密度的曲线测度，只要在该段某个 $C^1$ 正则内点有非零有限的连续密度，且其余测度在该点是 $o(r)$，即已排除。事实上局部用弧长参数换元，弧长参数与点距之比趋一，给出上述增长与放大。任何固定有限非零三点能量正测度若满足此项假设，其同窗三次比对该场对严格小于一。对整个场族的统一性另需控制能量尾。

## 统一性与范围

对单枚固定 $\nu$，若 $\int (1+D^{-2\beta})\,d\nu^{\otimes3}<\infty$，则上一节的比值在 $\mathcal K$ 上连续，故上确界严格小于一。对随窗变化的族，若质量与支撑有共同上盖，$P_V$ 有共同正下盖，三点小直径能量尾对全部窗及全部场一致趋零，且每一弱极限都有上述直线密度或满足 (2)–(3) 排除条件，结论仍成立。只需先传固定直径截断，再去截断。这里不将一条曲线存在一段正密度直接当成跨场一致能量尾。

对一般近取等列，01 [极值轮廓][profile]保证一份满足 (6) 的非零轮廓，未保证 (2)–(3)。特别是非齐次、无近似直线的临界分枝支撑，还要处理磁单位与测度形状可能随尺度同步改变的问题。未由此证明完整 C，亦未对任意弱子列或固定归一化场作新收敛断言。

[shape]: ../../20261211-c4-01-dilation-order/covariance/shape.md
[cubic]: ../../20261211-c4-01-dilation-order/rank/cubic.md
[transfer]: ../../20261211-c4-01-dilation-order/rank/transfer.md
[thermal]: ../../20261211-c4-01-dilation-order/polar/thermal.md
[profile]: ../../20261211-c4-01-dilation-order/polar/profile.md
[force]: ../../20261211-c4-01-dilation-order/polar/force.md
[joint]: ../../20261211-c4-01-dilation-order/audit/cubic.md
[edge]: ../cosine/stretch.md#切线上的三边序
[plane]: ../../20261211-conformal-locality/choice/magnetic/planar.md
[continuity]: ../projection/concentration.md
