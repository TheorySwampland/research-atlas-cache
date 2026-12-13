# 三动量扣除的一枚复参数

Lacia。固定题定临界自由态的实际切线 $X$。采用[双字符图 (1)](transfer.md)、[复频率 (5)](sector.md)，02 [尺度导数 (1)][derivative]、[逐条实轴扣除 (1)][real]、08 [三槽置换 (1)][permutation]和 03 [全比值包络 (1)–(5)][profile]，均保留候选输入。$P=P(X)$ 表指数包络，取[双字符图](transfer.md)的足够小指数。可再减小它。$a_0=a(1)/2$ 是 03 的单位剪切量，$\mathfrak f=\mathfrak F_X(1,1,1)$ 是该稿同号常数。

## 结果

设 $x=\sigma\alpha,\ z=\tau\gamma$，$\sigma,\tau\in\{-1,1\}$，$\Re\alpha,\Re\gamma>0$，中槽 $y\ne0$ 实，$\beta=|y|$，$S=\alpha+\beta+\gamma$。取
$$
 \begin{aligned}
   Q_X(x,y,z)&=\langle Z_{\bar x},\nu(y) Z_{-z}\rangle ,\\
   Q_*(x,y,z)&=
      \frac{4a_0\mathbf1_{\sigma\tau<0}\alpha\gamma\, y^2}
                                     {(\alpha+\gamma)S^2}
       +\mathbf1_{\sigma=\tau=\operatorname{sgn}y}
                 \frac{729\mathfrak f\,\alpha\beta\gamma\, y^2
                                 (x+z-y)^2}{S^6}.
 \end{aligned}
$$
对 $\alpha,\gamma$ 在开右半面任意紧集内，$0<\beta<\infty$，任意 $0<\rho<1$，有
$$
        \boxed{\quad |Q_X-Q_*|\le C_\rho
                     \max(\beta,\beta^{-1})^{N_\rho} P^\rho .\quad} \tag{1}
$$
关键是只让**一份外槽**承担全部虚部，再把尺度导数与两种固定和导数联立。中槽的乘子始终只在实轴取值。

## 图中的复参数余波

写 $B_\sigma=-a(1)\zeta+\sigma W$。则
$$
    Z_{\sigma p}=Z+p e^{-p\Lambda} B_\sigma+D_{\sigma,p},
         \qquad \|D_{\sigma,p}\|_{\mathcal V}\le C P
                   \quad(p\in K\Subset\{\Re p>0\}).                \tag{2}
$$
因为 $Z_{\sigma p}=Z-p C_p+J_\ell h_p/2+\sigma p W_p$，其中 $h_p=p^2/(M^2+p^2)$。按双字符图 (1) 与迹预解的质量带上盖即可。$D_{\sigma,p}$ 的任意固定复导数也有同界。$Z$ 的每长度环 $l$ 只付 $Cl^{-1/2}\langle l\rangle_\delta P$，$\|L_l B_\sigma\|\le C\sqrt l$。

下面给出换轴波的一阶图。只在实 $p>0$ 才把 $Y_{\sigma,p}$ 理解为 $\mathscr R(\sigma p)N_{\sigma p}$，全纯延拓使用
$$
 \begin{split}
     2Y_{\sigma,p}
       &=2Z+p^3(\Lambda^2-\partial_p^2)(Z_{\sigma p}/p)\\
       &=p^2\Lambda^2(Z_{\sigma p}-p e^{-p\Lambda}B_\sigma)
                     -p^3\partial_p^2(D_{\sigma,p}/p),\\
        \|Y_{\sigma,p}\|_{\mathcal V}&\le C_{\rho,K} P^\rho .
 \end{split}                                                        \tag{3}
$$
首行由 02 [固定切线右逆 (3)][ordinary]前的有理微分。在第二行除消去 $Z/p$ 的二阶导数外，还消去了整个指数波。下面核验它在全长轴上的意义。

取光滑长度分割 $\chi_l$ 支在 $[l/2,2l]$，$l$ 为二幂，导数按相应长度估。正长度上的 $Z_p$ 满足 $(H+p^2)Z_p=0$，这里 $H=M^2$。由[正长度截断][harmonic]的紧余弦平台证明，对任一紧含于正半轴的实窗 $f$，
$$
          \|M f Z_{\sigma p}\|^2
           =\|f' Z_{\sigma p}\|^2-\Re(p^2)\|f Z_{\sigma p}\|^2 .
$$
对复参数同样成立，因截后 $H+p^2$ 给与实轴同支撑的两枚微分源，质量有理部分普通收敛，窗内图对截断差用同式。$p=0$ 的 $Z$ 也用这一步。故 $\Lambda^2\chi_l Z$ 在一阶图的上盖为
$C(l^2+l) l^{-1/2}\langle l\rangle_\delta P$。$\Lambda^2\chi_l D_{\sigma,p}$ 用 (2) 和双字符图 (4) 至多付 $C(l^2+l)P$。两式控制 (3) 第一项的分环费用，短端可和。长端同一项还有 $C_K e^{-c_K l}$ 界。对 $Z_{\sigma p}$ 用刚才的局部能量等式及复频率 (5)，对 $B_\sigma$ 的局部图用 $\zeta,W$ 两份零能调和波的等式 $\|M f v\|=\|f'v\|$，再乘指数窗。对 $W$ 可先用 $W_a$、$a>0$ 作同样的局部能量等式，再送 $a\downarrow0$。所以长端对两种上盖取几何平均后有 $C_{\rho,K}P^\rho$，给出 (3) 末行与图值全纯性。若保留长度零点，取双字符图所列无原子输入即可删去。

## 两种方向的微分

由换单位，$\dot Q_X=(1-\mathcal E)Q_X$，$\mathcal E=\alpha\partial_\alpha+\beta\partial_\beta+\gamma\partial_\gamma$，符号固定。02 尺度导数 (1) 给
$$
    |(1-\mathcal E)Q_X|\le C P^\rho .                               \tag{4}
$$
这里先令三参数的绝对值及倒数有界，复参数在正实部内紧。具体地，右侧的两枚换轴波用 (3)，两枚 $\nu(y)Z_{\pm p}$ 的图界直接用 (2) 中的三项。$\nu(y)Z$ 用 02 [能量 (1)][energy]，$\nu(y)$ 在 $\mathcal V$ 上由有界剖面及其导数控制。对 $e^{-p\Lambda}W$ 先在正长度带上作光滑分割，短端需用额外的 $\nu(y)$。一种直接作法是对整个 $\nu(y)Z_{\pm p}$ 用 02 调和截断。对 $\Re\nu,\Im\nu$ 逐一取型的实部，和刚才的长度窗一样加上 $-\Re(p^2)$ 乘普通范数平方，导数项以 $C |y|^4\|\Lambda Z_{\pm p}\|^2$ 控制。截断时两乘子在源带合付 $O_y(l^4)$。这给共同图上盖，普通全纯与局部有界给图值全纯。$\beta$ 的一次导数由位置一阶矩及指数长度尾控制，故 02 的实等式可在两端全纯延拓。价只含三参数绝对值、倒数和扇区内缩量倒数的固定幂。这里及下文允许 $\alpha,\beta,\gamma$ 的模和倒数变化时付这些幂。理由是 (2)–(3) 均可先换单位将单参数归到模一，$P$ 只增加固定幂，$a$ 的改换由实导数界支付。

另一个微分是
$$
  \left|(\partial_\alpha-\partial_\gamma)
                \frac{Q_X(x,y,z)}{\alpha\gamma}\right|
                          \le C P .                                \tag{5}
$$
用 (2) 展开，两个指数项的乘积除以 $\alpha\gamma$ 后只依赖 $\alpha+\gamma$。其余每项都含一份 $D$ 或 $Z$。两个 $D$ 用普通范数，一个 $Z$ 配普通波时把 $\nu(y)$ 给 $Z$，两份 $Z$ 时分半给每侧。$|y|$ 的费用至多多项式，导数用 Cauchy 小圆。该证明还给同一绝对值和下两种分配的有限差上盖，限两外槽均在右半面内紧或允许上述多项式费用。$Q_*$ 按定义满足 (4)、(5) 左边严格零。
## 只保留一枚复杂外槽

在这一节取 $\gamma$ 实正。置 $\upsilon=\operatorname{sgn}y$，
$$
 \begin{aligned}
    d_X&=\int G_M(x,-z,y)
               \left(d\rho_{2,X}(M)-\frac{4a_0}{\pi}\,dM\right),\\
    T_1&=x+z-y,\qquad T_2=x+y-z,\\
    R&=\frac{Q_X-Q_*-d_X}{\alpha\beta\gamma\, y^2 T_1^2} .
 \end{aligned}
$$
$G_M$ 用 08 置换 (1)。其三正分母为 $M^2+\alpha^2,M^2+\beta^2,M^2+\gamma^2$。由 (1) 的[质量图上盖](transfer.md)，$d_X$ 与其一次导数均为 $O(P)$，容许前述多项式费用。为看清复侧，把分子中的质量幂用各分母约去，在 $M^2$ 作部分分式。所需单分母的谱差就是 $(a(s)-a(1))/s$。相近极点的差商沿小圆估计，分离者直接除。具体将三个平方参数依距离小于其最小模的充分小固定倍（再乘扇区内缩量）的连通分量分组。每组取包围它而距所有点至少同阶小量的圆弧并，在避开负实轴的平方平面用留数读差商。可取相近点圆盘并的外边界。故只付固定幂，重合时也成立。02 实轴扣除 (1) 用的是同一份有理差。

在 $T_1 T_2\ne0$ 处，$R$ 对交换 $y,z$ 不变。实参数时由 08 的置换和 02 [三动量扣除 (2)][triple]，因为分子除以 $y^2 T_1^2$ 正是完全对称的扣除余项。固定 $y,z$ 后等式可全纯延拓到 $\Re\alpha>0$，可先乘回分母。以下用 $O_\rho$ 表示 $C_\rho P^\rho$ 乘前述多项式，另可付 $|T_i|^{-1}$ 的固定幂。由 (4)、(5) 及其换序式，
$$
 \begin{aligned}
    (\mathcal E+6)R&=O_\rho,\\
    (\partial_\alpha-\partial_\gamma)R
                         &=-2(\sigma-\tau)R/T_1+O_\rho,\\
    (\partial_\alpha-\partial_\beta)R
                         &=-2(\sigma-\upsilon)R/T_2+O_\rho .
 \end{aligned}
$$
因此
$$
   S\partial_\alpha R+
       \left(6+\frac{2\gamma(\sigma-\tau)}{T_1}
                 +\frac{2\beta(\sigma-\upsilon)}{T_2}\right)R
                                     =O_\rho .                      \tag{6}
$$
第一行的六来自分母齐次七次及 $Q_X$ 的一次伸缩。第三行用的是实 $\beta$，换序后它变为普通外槽，**不必延拓一个位置乘子**。

## 积分路径

对给定 $\alpha,\gamma$ 紧集，用固定和差式 (5) 的有限差，先将 $\gamma$ 换为 $\Re(\alpha+\gamma)/3$，相应地把 $\alpha$ 换为 $\alpha+\gamma-\Re(\alpha+\gamma)/3$。目标 $\gamma$ 已为实数，$\Re\alpha=2\gamma$，两槽模及实部仍在正紧段。分三种情况。

* $\beta$ 足够小，$|T_1|,|T_2|$ 在从 $\Re\alpha$ 到 $\alpha$ 的整条竖线上有正下盖。$\beta$ 足够大时，两者及 $|S|$ 均与 $\beta$ 同阶。两种情形 (6) 除以 $S$ 后一次项系数一致有界。在竖线起点的实参数，需要 $O_\rho$ 初值。在小端可用 03 全比值包络 (3)。也可两端一并处理。在 $\alpha=2\gamma$ 实时，从上述两区各自的固定有限边界开始，02 实轴扣除 (1) 给初值。再由 (6) 及第三条微分式写出 $\partial_\beta R$，小端的一次项系数有界，大端为 $O(1/\beta)$。沿实轴积分至所需 $\beta$ 只损多项式。最后沿竖线积分 (6) 即得 (1)。
* 其余 $\beta$ 留在正紧段。若 $|\Im\alpha|$ 小于充分小的固定量，直接在 $Q_X-Q_*$ 上用实轴扣除 (1) 的 $CP$ 和两种外槽的统一复上盖。以实直径作好边的两常数估计可取任一指定的 $\rho<1$，代价是缩小该固定量。无需除 $T_i$。
* 否则取 $A>2(\beta+\gamma+1)$ 为足够大的固定实数。从 $A$ 竖直到 $A+i\Im\alpha$，再水平到 $\alpha$。两段均避开 $T_i=0$ 且有统一余量，$S$ 正实部有下盖。在 $A$ 用实轴初值后积分 (6) 即可。

这证明 (1)。用到的实轴扣除只在固定紧段，固定和替换也只在外侧两枚复参数的紧段。故 (1) 的指数 $N_\rho$ 可依赖该紧段的内缩量，不要求逼近纯虚轴时仍用同一指数。

[derivative]: ../../20261211-ising-c4-02-entropy/infinite/derivative.md
[real]: ../../20261211-ising-c4-02-entropy/infinite/real.md
[permutation]: ../../20261211-ising-c4-08-even-spectrum/permutation.md
[profile]: ../../20261211-ising-c4-03-even-channel/ray/profile.md
[ordinary]: ../../20261211-ising-c4-02-entropy/infinite/ordinary.md
[harmonic]: ../../20261211-ising-c4-02-entropy/harmonic.md
[energy]: ../../20261211-ising-c4-02-entropy/balance/energy.md
[triple]: ../../20261211-ising-c4-02-entropy/infinite/triple.md
## 中槽趋零时的二次因子

在 $0<\beta\le1$ 可把 (1) 右侧改为
$$
                        C_\rho \beta^2 P^\rho .                     \tag{7}
$$
用同样的固定和替换，始终可取 $\gamma$ 为实、$\Re\alpha=2\gamma$，因 (5) 的误差在这两外槽紧集上可多取 $\beta^2$。为看清此点，把 $\nu(y)/y^2$ 以 $\Lambda^2/2$ 上盖。两份指数波相乘仍精确消去。含 $Z$ 的项在短端直接求和，大端总有完整外波或指数波，按 (2) 有一次 $P$。含 $D_{\sigma,p}$ 的项在短端用普通范数，大端可用 $Z+D_{\sigma,p}=Z_{\sigma p}-p e^{-p\Lambda}B_\sigma$ 的指数尾与其在该处的 $O(P)$ 上盖插值。将 $Z+D$ 保持合并处理，故长度平方可任意给到有指数尾的一侧。对导数可将外槽取稍大的复紧集。

对 (4) 也可多取 $\beta^2$。确实 $\|\nu(\pm y)Z_{\sigma p}\|_{\mathcal V}\le C\beta^2$ 已由该式前的调和估计、普通范数界及指数尾给出。$Z$ 与一枚 $Z_{\sigma p}$ 的配对按环求和即可。另有
$$
       d_X/y^2=O(P),\qquad
       (\partial_\alpha,\partial_\gamma,\beta\partial_\beta)
                                  (d_X/y^2)=O(P).
$$
在有理式中先把 $M^2/(M^2+\beta^2)$ 写为 $1-\beta^2/(M^2+\beta^2)$。后项在小极点处只付 $O(\beta^{1-\delta}P)$，因为 $a(\beta)-a(1)=O(\beta^{-\delta}P)$，同理 $\beta\partial_\beta$。其它极点继续用紧段估计。换 $y,z$ 次序后，$d_X$ 本身及上述三种导数有 $O(P)$ 界，仍从分子中同一个 $M^2$ 约起。

于是取 $J=\beta R$，$\beta$ 足够小，$|T_i|$ 在所需竖线上均有正下盖。前两条微分式给
$$
 (\mathcal E+5)J=O(P^\rho),\qquad
 (\partial_\alpha-\partial_\gamma)J
                 =-2(\sigma-\tau)J/T_1+O(P^\rho).
$$
第三条取为
$$
 \beta(\partial_\alpha-\partial_\beta)J
          =-\left(1+2\beta(\sigma-\upsilon)/T_2\right)J+O(P^\rho).
$$
后一式只需对换序后的 $Q_X(x,z,y)$ 在 (5) 求导时保住 $\beta^2$ 乘该式左端（分母已换为 $\alpha\beta$）。在小外槽，(2) 的余项及其 $\beta\partial_\beta$ 导数是普通范数 $O(\beta^{1/2-\delta}P)$，由换单位及 $a(\beta)-a(1)$ 的上盖。$\beta e^{-\beta\Lambda} B_\upsilon$ 及该导数普通范数 $O(\sqrt\beta)$。两份指数相乘的贡献仍消掉，$Z$ 项由 $\nu(z)$ 给出普通配对，故所需式成立。

合并后 (6) 仍成立，只把 $R$ 换成 $J$，误差改为 $C P^\rho$。竖线起点由 03 全比值包络 (3) 直接给 $J=O(P)$，积分到所需高度即得 (7)。这里未要求三个动量同时趋零时有联合的 Taylor 展开。
