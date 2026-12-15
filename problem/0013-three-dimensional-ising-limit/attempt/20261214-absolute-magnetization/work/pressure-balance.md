# 同一物理窗上的磁压导数与单站平衡

模型和输入如[齐次单站稿](pressure-bulk.md)。取齐次正场 $h=h_R$，$m=m(h)$，$R^3hm=1$。写 $E_a$ 表在场 $a$ 下的期望，$Y_R(f)=h\sum_z f(z/R)\sigma_z$，$\mathcal D f=3f+x\cdot\nabla f$。磁化率行和与导数采用[正场谱 (3)–(5)](../../20261211-tangent-uniqueness/scale/spectrum.md)的候选输入。只在文中指定的步骤另用平方消失或三点短距融合。定义
$$
 \eta=\frac{hm'(h)}{m(h)},\qquad
 y=-\frac{d\log h_R}{d\log R}=\frac3{1+\eta},\qquad
 d=-\frac{d\log m(h_R)}{d\log R}=\frac{3\eta}{1+\eta}.              \tag{1}
$$
这些是变化的原格读数。由 GHS，$0<\eta\le1$；还由该稿的正场磁化率下盖，$\eta$ 一致离开零。以下点表示沿 $\log R$ 全微分。以 $H_z=h[1+f(z/R)]$ 记剖面正场，$\Gamma_H$ 为截断二点。

## 两份正量的单站比较

固定 $0<\epsilon<1/4$，令 $\mathcal U$ 为 $f\in C_c^\infty(\mathbb R^3)$ 且 $\|f\|_\infty+\|x\cdot\nabla f\|_\infty<\epsilon$ 的所有实窗。允许正、负扰动，所有真实总场仍为正。设 $J_R(f)=E_H\sigma_0/m$，则
$$
 \begin{aligned}
  \dot J_R(f)&=d J_R(f)-K_R(f),\\
  K_R(f)&=R^3h^2\sum_z\Gamma_H(0,z)
            [y(1+f)+x\cdot\nabla f](z/R).
 \end{aligned}                                                      \tag{2}
$$
这是微分 $\dot H_z=-h[y(1+f)+x\cdot\nabla f](z/R)$ 的直接结果。方括号有统一正下界。两项都在固定正紧区间内，上盖用 GHS 和共同底场 $h/2$ 的截断二点行和，下盖用共同上场 $2h$ 的行和及 (1) 的正场比较。$f=0$ 时两项严格相等。

此处可逐项作无穷格微分。正场在固定 $R$ 的一段紧邻域内有共同正底 $h_*>0$。先把改动截在有限盒内，磁化导数的绝对尾误差由 $C\sum_{|z|>L}\Gamma_{h_*}(0,z)$ 控制。取大盒极限时，给定端点场由正底夹逼及局部场连续性得到，或者用实场差比较把远端任意边界的影响上盖到零场单臂。对紧参数段先积分后送盒，再用共同可和上盖和局部连续性取得处处导数。下文求和的三点核用相同办法，以 (6) 的 GKS 上盖控制远端。

**一侧判据。** 再用[单站反号定理](pressure-bulk.md)的平方消失输入，则
$$
 \boxed{\quad
 \forall f\in\mathcal U,\quad
 \limsup_{R\to\infty}\left[\frac{K_R(f)}{d J_R(f)}-1\right]\le0
 \quad\Longleftrightarrow\quad
 \text{每枚零场切线各自具有全倍率尺度律}.\quad}                      \tag{3}
$$
也可同时把左侧改成下极限非负。无需在不同 $f$ 之间统一取极限，更不要求误差在对数宽度上可和。

充分性只在任意固定段上积分 (2)。若 $R_i$ 定义零场切线 $X$，$s>1$，则 $sR_i$ 由换格距公式定义其轨道上的另一枚切线。左侧给后者的单站读数对所有 $\mathcal U$ 都不小于前者。由[单站稿 (4)–(7)](pressure-bulk.md)，不同射线可用两种相反方向的平滑窗区分；证明只需把两个固定窗作有限平移并把系数取得充分小，故能同时满足此处的 $\mathcal U$ 范数要求。于是两枚切线同射线，方差定标后同律。对全部 $s$ 应用乘法性与连续性，即得尺度律。

必要性还须排除格点读数在微小时间上的快振荡。具体地，对固定 $f$ 有 $|\ddot J_R(f)|\le C_f$。在有限图中令 $H$ 为任意严格正场，$v$ 为实方向且 $|v_x|\le H_x$。由[多元 Lee–Yang 定理](https://arxiv.org/pdf/0810.1007#page=1)，
$$
              z\longmapsto E_{H+zv}\sigma_0
$$
在单位圆盘解析且取值于右半平面。确实对其他场坐标实部均正时，分解配分为 $e^{H_0}Z_++e^{-H_0}Z_-$，有 $|Z_-/Z_+|\le1$。$Z_+$ 也是给邻居另加正场的非零配分。若模比大于一，可选实部为正的第零坐标使配分消失。代入磁化分式即得结论。把磁化函数 $M(z)$ 换成 $(M(z)-M(0))/(M(z)+M(0))$ 并用 Schwarz 引理，得到
$$
               |D_v^j E_H\sigma_0|\le C_j E_H\sigma_0 .             \tag{4}
$$
混合方向由极化给出。取任意固定有限组有界相对方向，紧子圆盘上一致有界，实正场的局部耗尽极限唯一，故导数也传给无限格。特别 $h^j|m^{(j)}(h)|\le C_j m(h)$，(1) 给 $|\dot y|+|\dot d|\le C$。固定 $f$ 时，$|\dot H_z|+|\ddot H_z|\lesssim_f H_z$ 一致成立，再对 $J_R$ 用链式法则和 (4) 即得二阶导数界。链式法则可先沿截断盒的时间路径用 Taylor 余项，再由任意固定的相对方向取极限；或在各有限图上用同一 $h_R$ 得到一致二阶上界，连同 (2) 的导数传递使用。

若每枚切线固定，则任意取 $R_i\to\infty$ 可再抽使 $J_{e^t R_i}(f)$ 对每个固定 $t$ 的极限不依赖 $t$，因为[正场恢复](pressure-bulk.md)只依赖零场射线。二阶导数上界保证 $\dot J_{R_i}(f)\to0$，这给 (3) 的必要性。因而只要存在一枚非固定切线，原格上必有一枚小扰动使 $K/(dJ)$ 严格超过一并有固定余量，另有一枚使其严格小于一并有固定余量，沿各自任意晚的半径列出现。

## 同一个角分量所付的两项正费用

令 $f\in C_c^\infty$ 非负非零，亦可取正高斯。取实 $\lambda$ 满足 $1+\lambda f(x)$ 有严格正下界，写底场 $H_{s}=h(1+s\lambda f(\cdot/R))$。记
$$
 \begin{aligned}
 B_s(u,v)&=\operatorname{Cov}_{H_s}(Y_R(u),Y_R(v)),\\
 T_s&=-\kappa_{3,H_s}(Y_R(f),Y_R(f),Y_R(1)),\\
 A_R(f)&=R^{-3}\sum_z f(z/R),\\
 G_R(\lambda,f)&=\int_0^1 B_s(\mathcal D f,f)\,ds,\\
 F_R(\lambda,f)&=\log E_h e^{\lambda Y_R(f)}-\lambda A_R(f).
 \end{aligned}
$$
$Y_R(1)$ 在式中仅表示一条求和腿，不把无限格上的总磁化当作随机变量。$F_R$ 的点导数沿同一个物理窗，故底场随 $R$ 改变。精确等式为
$$
 \boxed{\quad
 \dot F_R(\lambda,f)=
   \lambda^2\!\left[-G_R(\lambda,f)
         +d\int_0^1 B_s(f,f)\,ds
         +y\int_0^1(1-s)T_s\,ds\right].\quad}                       \tag{5}
$$

证明记 $M_s=h\sum_x (E_{H_s}\sigma_x-m)$。因 $\dot A_R(f)=-A_R(\mathcal D f)$，直接微分给
$$
 \dot F_R=-\lambda(E_{H_1}Y_R(\mathcal D f)-A_R(\mathcal D f))
                 +d\lambda E_{H_1}Y_R(f)-yM_1 .
$$
再用 $M_0=0$，$M'_0=\lambda\eta A_R(f)$，$M_s''=-\lambda^2 T_s$，撇号对 $s$。积分一、二次导数，$d=y\eta$ 正好消掉线性项。对任意非负场和对应磁化 $m_i$ 有
$$
 0\le-\kappa_3(\sigma_i,\sigma_j,\sigma_k)
            \le m_i\Gamma_H(j,k)+m_j\Gamma_H(i,k) .                \tag{6}
$$
由 GHS、GKS 及 $\operatorname{Cov}_H(\sigma_i\sigma_j,\sigma_k)\ge0$。在上面各底场中，右端总和可用 $m_i\le C m$ 及正场磁化率行和控制，故 $\sup_{R,s}T_s\le C_{f,\lambda}$。同样 $M_s$ 的一次导数绝对收敛。对固定大 $R$ 经紧支截断求导再送截断即可。

**各项不退化。** 固定 $f$ 如上，$\lambda$ 在允许的任意固定紧区间内。采用[三阶稿 (2)–(3)](pressure-third.md)的额外融合输入，则对充分大 $R$，
$$
   G_R(\lambda,f)\asymp 1,\qquad
   d\int_0^1B_s(f,f)\,ds\asymp 1,\qquad
   y\int_0^1(1-s)T_s\,ds\asymp 1 .                                  \tag{7}
$$
第一项和第二项不需要三点融合。上盖由 GHS、(6) 及共同正底的磁化率行和给出。第二项下盖用 $G(i-j)-C m^2\le\Gamma_{H_s}(i,j)$，在 $f$ 为正的一小球中取点对，半径取足够小的固定物理值。第三项用 $T_s\ge-\kappa_{3,H_s}(Y_R(f),Y_R(f),Y_R(f))/\|f\|_\infty$。当 $s=0$，该右端由[严格伸缩损失 (3)](pressure-third.md)在 $1\le t\le2$ 积分及 GHS 有统一正下界；高斯窗情形先在其下取紧支小正窗。用固定窗的四阶矩一致上盖，延至一个共同的 $s$ 初段。

第一项取任意场收敛子列，记齐次场极限 $Y$。$D_t f(x)=t^{-3}f(x/t)$。由[同底场插层凸序](pressure-current.md#从凸序到两个概率)，$Y(D_t f)\le_{\rm cx}Y(f)$ 对 $t\ge1$ 成立。其二阶导数测试有严格损失
$$
    -\partial_{\log t} E Y(D_t f)^2\big|_{t=1}>0 .                   \tag{8}
$$
具体地，齐次正场的截断二点按坐标插层非增。对归一位移核 $m^{-2}\Gamma_h(0,\lfloor Ru\rfloor)$，取局部弱极限 $C(u)$，同[三阶稿的径向损失](pressure-third.md#径向损失是正测度)，$-u\cdot\nabla C$ 为非负测度。在 $|u|$ 充分小处有 $c/|u|-1\le C(u)\le C' |u|^{-p}$，分别用 GKS、GHS 和幂输入。若原点附近径向损失为零，便有局部零次齐性，将任意小距离壳放大到固定环带，与下盖矛盾。因此 (8) 由对 $f$ 的自卷积测试得到。均值不随 $t$ 改变。

对 $t>1$ 很接近一，用[平滑定标稿 (9)–(10)](noise.md#严格损失)的积分尾差办法，$E(Y(f)-u)_+-E(Y(D_t f)-u)_+$ 的总质量至少为 $c\log t$，二阶加权积分为 $O(\log t)$。后者只用四阶矩的测试窗导数，不用场对称。故每个固定实 $\lambda\ne0$，
$$
 E e^{\lambda Y(f)}- E e^{\lambda Y(D_t f)}
                       \ge c_{\lambda,f}\lambda^2\log t.
$$
除相应指数矩并求导，$-\partial_{\log t}\log E e^{\lambda Y(D_t f)}|_{t=1}$ 恰为 $\lambda^2$ 乘 $G_R$ 的极限，因为 $E Y(\mathcal D f)=0$。$\lambda=0$ 用 (8) 的一半。对正高斯尾及其测试导数可先用紧支逼近；GKS 正展开及 GHS 给 $E_h e^{sY_R(g)}\le\exp[|s|A_R(|g|)+s^2 B_0(|g|,|g|)/2]$，足以支配。任意取子列及 $\lambda$ 的收敛子列，所得结论都严格正，得到第一项下盖。

## 第一角分量的精确式

若 $f=e^{-|x|^2/2}$，则
$$
      G_R(\lambda,f)=\sum_{i=1}^3 B_1(x_i f,x_i f)+o(1).             \tag{9}
$$
在任一场切线中，由底场的平移不变性，对共同平移的基窗 $f$ 和读数窗 $x_i f$ 求导，得
$$
 E_{Y,\lambda f}Y(\partial_i(x_i f))
                  =-\lambda B_{Y,\lambda f}(x_i f,\partial_i f).
$$
求和并用 $\partial_i f=-x_i f$ 即得 (9)，在 $\lambda=0$ 由连续性取极限。导数可传递，因为测试窗及其平移导数有共同快降包络与指数矩界。对 $s$ 增加、$\lambda>0$，(9) 中把 $B_1$ 改为 $B_s$ 后，右侧的每项都非增，用[矩阵版 GHS](pressure-current.md#插层时的第三累积量)，有号窗 $x_i f$ 也允许。式 (5) 就把几何项写成第一角分量的截断二点，另两项只用球对称磁窗。

## 可检查的长期差

对任意 $S>R$，由 (2) 得
$$
 \log\frac{J_S(f)}{J_R(f)}
    =\int_R^S d(r)\left(1-\frac{K_r(f)}{d(r)J_r(f)}\right)\frac{dr}{r}.
$$
因为 $J$ 远离零且有统一上盖，所有这些积分一致有界。只要每枚小扰动的积分都在全尾 Cauchy，单站反号定理就给 C；反向 C 也给该性质。特别，若 C 失败，至少有一枚小扰动的括号在对数半径上的正部和负部都不可积。(3) 排除每枚切线内的运动，仍须处理这个更长区间上的误差。本篇没有证明 (3) 中所需的单向不等式。(7) 表明压强比较的两种效应在真实格点上各自都占有固定份额，不能用其中一项消失来完成抵消。
