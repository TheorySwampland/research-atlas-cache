# 二次位置速率下参考窗的正则性

采用[变速极限](clock.md)以及 t15g [测度梯度 (1)–(6)](../../20261211-ising-c4-03-even-channel/regular.md)，t15j [小片估计 (1)–(3)](../../20261211-ising-c4-05/evolution/cell.md)、[两点核 (1)–(4)](../../20261211-ising-c4-05/energy/kernel.md)，t13w [二次权 (2)–(3)](../../20261211-scale-rigidity/traceprobe/bracket.md)。在一条实际切线上写 $c(y)=1+|y|^2$，$B=D^*cD$ 按[谱下盖稿 (3)](gap.md)取最大加权型域，$h=u_H$ 是固定正的光滑磁窗 $H$ 的预测，$Dh=1$。记

$$
         \Gamma(v,u)=\int c(y) Dv(y) Du(y) M(dy),\qquad
                  Z=\Gamma(h,h)=\int c\,dM .
$$

本页验证

$$
 \boxed{\qquad
      h\in\operatorname{Dom}B,\quad Bh\in L^{2+\epsilon},\quad
      Z>0\ {\rm a.s.},\quad
      Z\in\operatorname{Dom}B^{1/2}\cap\bigcap_{q<\infty}L^q .
       \qquad}                                                     \tag{1}
$$

## 参考窗

正高度磁窗可以在计算其预测和更低处配对时使用分离壳有界预测。按[强二次权](../../20261211-scale-rigidity/traceprobe/bracket.md)，$L_{|y|^2}h$ 有二次代表。用光滑截断计算其与任一最大型域测试的配对，由加权能量的 Cauchy 取极限，即得 $Bh=Ah+L_{|y|^2}h$。这里 $Ah$ 有界，因平移只对固定窗作法向微分。

说明二次强极限的少量高矩余量。取半径 $R\gg1$ 的二幂环带，几何导数有界的权 $b_R$ 满足 $\|b_R\|_\infty+R\|\nabla b_R\|_\infty\le C R^2$。按该稿 (3) 的证明，在 $R$ 为单位时，把原点端投到离该环有正距的侧顶面，减底面常量后振幅至多 $C R^{-p}$，$p>1$。这在所有低于固定小高度的应力层上是同一替换。按[通量守恒分层](../../20261211-conformal-locality/choice/comparison/flux.md)及[远片标定](../../20261211-scale-rigidity/traceprobe/aperture.md)，在相对高度 $a=2^{-j}a_0$ 至 $2a$ 的一段对 $L_{b_R}h$ 的贡献有

$$
              \|\cdot\|_2\le C R^{1-p} a^\kappa,\qquad
              \|\cdot\|_\infty\le C R^{1-p} a^{-3}
$$

其中 $\kappa>0$ 可以缩小。前式是二次权稿支付守恒积分的同一逐层估计。后式直接用该段端面上的 $T_{33}$ 有界点壳，单位尺度上盖 $C a^{-3}$，只在相应环带的固定面积内积分。两式中 $R$ 是二次权乘面积再乘应力尺度给出的净因子。起始端 $a_0$ 的二次和上确界估计均至多 $C R^{1-p}$。在固定近区取 $R=1$，用 $h$ 原有读数和高度余量即可。取 $\epsilon>0$ 足够小使插值后的 $a$ 幂严格正，再对两个指标作三角不等式，得到 (1) 的 $Bh$ 断言。

## 全位置二次变差

$M(P)>0$ 由[满支撑](../../20261211-ising-c4-05/energy/rank.md)给出。记 $R_y=1+|y|$。由[全平面尾](../shell/tail.md)，位于 $R_y\asymp R$ 的单位片，在每个有限阶矩下的质量范数为 $O_q(R^{-4p})$，故 $Z$ 有各阶矩。为证其加权梯度，按测度梯度 (1)，对有界紧支 $\varphi$，

$$
                    D_z M(\varphi)=2\int\varphi(y)c_H(y,z)M(dy).
$$

证明下式中内积分在取绝对值后也有限，

$$
              E\int c(z)
                   \left(\int c(y)|c_H(y,z)| M(dy)\right)^2 M(dz)
                              <\infty .                            \tag{2}
$$

因此对截断的 $Z$ 用支配收敛及闭性即可。以下按二幂档估计各部分的范数平方，最终按范数求和。

在 $R_y\asymp R\ge S\asymp R_z$ 或相反次序时，记 $d=|y-z|$。在 $d\ge c_0 R$ 用[全平面尾 (1)](../shell/tail.md)，

$$
        E[ |c_H|^2 M(dy) M(dz)]\le C R^{-6}S^{-3}\,d^2y\,d^2z .
$$

在 $d<c_0 R$ 时 $S\asymp R$，上盖改为 $C R^{-6} d^{-3}$。两界都允许在期望内再乘一枚各固定阶矩在各档统一的随机变量，右边只损失 $C_\delta(R+1/d)^\delta$，任给 $\delta>0$。事实上在固定的一档上，$|c_H|$ 有 $C(R+1/d)^C$ 的确定上盖。用两点核稿 (4) 的两近端各自投到半宽为 $\min(c d,c)$ 的侧顶壁，三点截断上盖为两个近振幅乘常数。两份分母中除这两个近振幅外，各自至少还有从该尺度到 $C R$ 的粗多项式下盖和 $H$ 端固定尺度至 $C R$ 的粗多项式下盖，见[两段相乘](../../20261211-ising-c4-05/second.md)和[固定倍 Harnack](../../20261211-ising-c4-03-even-channel/mixing.md)。在固定档传到切线再取两内端极限即可。配合 $M(P)$ 各阶矩，整档未加权积分有多项式二次上盖。与上述一次界插值，再对附加随机变量用 Hölder，即得任意小损失。

对内积分用 Cauchy，多一份所用 $y$ 集的质量上盖。分离区按 $R_y$ 的整档付 $C R_y^{2-4p}$ 乘一枚矩统一的变量。两种次序的费用分别至多

$$
  C_\delta R^\delta R_y^4 R_z^2 R_y^{2-4p}
                            R^2 S^2 R^{-6} S^{-3}
       \ \lesssim\ C_\delta
          \begin{cases}
                R^{2-4p+\delta} S,&R_y\asymp R,\\
                R^{-2+\delta} S^{5-4p},&R_y\asymp S.
          \end{cases}
$$

近区按 $d\le|y-z|\le 2d$ 分档。$d\ge1$ 时以整份 $y$ 环带付质量，费用至多 $C_\delta R^{4-4p+\delta}d^{-1}$。$d<1$ 时用

$$
          \sup_{R_z\asymp R}M(B_{2d}(z))
                   \le C_\delta R^{-4p+\delta}d^{2p-1-\delta}
                                            Y_{R,d},
$$

$Y_{R,d}$ 有每个固定有限阶的统一矩。确实先换成各单位格的本地参考，损失 $C R^{-4p}$，再用小片稿 (1)–(3) 的 $w_d\lesssim d^p$，在 $O(R^2)$ 枚单位格中取最大值可用任意高矩支付 $R^\delta$。故这一档费用至多 $C_\delta R^{2-4p+2\delta}d^{2p-2-2\delta}$，其中面积因子为 $O(R^2 d^2)$。取 $\delta>0$ 足够小，所有档的平方根均可求和，证 (2)。
