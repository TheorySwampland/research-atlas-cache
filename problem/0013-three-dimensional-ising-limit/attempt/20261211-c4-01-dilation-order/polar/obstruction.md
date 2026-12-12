# 热插入的谱端障碍核验

本端 ising-01，Lacia。核验主端转述的 t16y 有理函数障碍，记号取该端[热磁商 (1)、(7)–(8)](../../20261211-scale-rigidity/quotient/pick.md)。$J=H/M$ 为虚磁荷商，$U=-E_2/H$ 为负热插入除以磁插入，$T=-E_2/M=JU$。为避免留数符号混淆，首根 $R$ 处的正系数指 $(1-t/R)$ 乘所读函数的极限。这里只核对单变量或多变量 Pick 性、标量低阶约束和端点的逻辑关系。以下不是实际磁切线。

## 有理函数

取 $A,B>0$ 固定，$\epsilon>0$，$s=1-t^2$。令
$$
       J=t(A+\epsilon/s),\qquad
       U=t B/(s+\epsilon/A),\qquad
       T=J U=AB t^2/s .
$$
$J,U$ 均为上半平面自映射，因为 $t/(a^2-t^2)$ 对 $a>0$ 有此性质。首根一处 $J$ 的正系数为 $\epsilon/2$，而 $T$ 的为 $AB/2$。$U/t$ 的谱质量 $B/(1+\epsilon/A)$ 位于 $(1+\epsilon/A)^{-1}$，随 $\epsilon\downarrow0$ 向端点移动。对应极点正是 $J$ 的首枚严格正零点。

这个模型的 $J$ 有线性部分，$U$ 只有一对极点，均与实际固定窗的实轴饱和及热磁商稿的谱表有区别。另有 $[t^3]J/[t]J\to0$，而在固定支撑和场单位下，若窗质量有正下界，则真实[三次核](../rank/cubic.md)已排除这种极限。下段检查去掉这些标量差异后是否足够。

## 同一障碍在连通两站上的核验

参照本端[独立双站的谱例](../audit/pole.md#单方向比较的限制)，用零场两站铁磁图，记相关 $g=\epsilon\in(0,1)$，即键强 $\operatorname{arctanh}g$。磁插入读 $A\sigma_1+\epsilon\sigma_2$，热插入读 $AB(\sigma_1\sigma_2-g)$。角表为 $x,y$，令 $a=\tan x,\ b=\tan y,\ C=\cos x\cos y$。直接求和有
$$
 \begin{aligned}
   M&=C(1-gab),\\
   H&=C[(A+\epsilon g)a+(\epsilon+Ag)b],\\
   E_2&=-AB(1-g^2)Cab .
 \end{aligned}                                                      \tag{1}
$$
各式按整函数延拓。对 $\Im x,\Im y>0$，$a,b$ 的虚部均为正，故
$$
 \begin{aligned}
   J&=A\frac{a+gb}{1-gab}+\epsilon\frac{b+ga}{1-gab},\\
   U&=\frac{AB(1-g^2)}
                 {(A+\epsilon g)/b+(\epsilon+Ag)/a}
 \end{aligned}
$$
均在上半平面。第一行第一项去掉 $A$ 后，虚部乘 $|1-gab|^2$ 等于 $(1+g^2|b|^2)\Im a+g(1+|a|^2)\Im b$。第二行分母在下半平面。两变量的实偏移不影响此论证。

取 $x=ct,y=dt$，$0<c<d=\pi/2$，可取 $c/d$ 无理。两份奇商在正实场换元 $t\mapsto it$ 后各除以 $i$，均有正的有限饱和值，故没有谱表示中的线性余项。沿实角射线 $M$ 的正根简单且无穷多。确实 $H$ 不可能在 $M=0$ 时也为零。具体在 $C\ne0$ 时 $ab=1/g>0$，两项同号，在 $C=0$ 时按正弦余弦式直接核对。$M$ 在实轴的辐角表示来自 $\cos x+i g\sin x$ 的连续辐角加 $y$，该总角严格递增至无穷，取余弦乘 $|\cos x+i g\sin x|$ 即得 $M$。$J$ 的正极点之间恰有一枚简单零点，因为沿实轴上两分式的虚部公式给严格正的导数，亦可用 Pick 表示。$H,E_2$ 在正实轴无共同零点，因 $c/d$ 无理。故热磁商也有无穷多枚极点。

首根 $R_\epsilon$ 在 $(0,1)$，$R_\epsilon\to1$。在根处 $\cos(dR_\epsilon)=g\tan(cR_\epsilon)\sin(dR_\epsilon)$，故 $H(R_\epsilon)=O(\epsilon)$，而 $E_2(R_\epsilon)\to-AB\sin c$，$M'(R_\epsilon)\to-d\cos c$。所以把参数代为 $R_\epsilon t$ 后，
$$
  \lim_{\epsilon\downarrow0}\lim_{t\uparrow1}(1-t)J(R_\epsilon t)=0,
  \qquad
  \lim_{\epsilon\downarrow0}\lim_{t\uparrow1}(1-t)T(R_\epsilon t)
                                  =AB\tan(c)/d>0 .                 \tag{2}
$$
按先取 $\epsilon\downarrow0$ 的上极限、再缩小端点邻域的次序，磁荷谱质量趋零。事实上存在固定的 $(1,1+\delta)$ 不含重标后的其它配分根，由 $M$ 的局部一致收敛及极限在一的单根得到。磁谱总质量有正上下界，而首根的质量按 (2) 消失。

再看三次项，近零处 $J(R_\epsilon t)\to A\tan(ct)$、$U(R_\epsilon t)\to B\tan(dt)$，后者用 (1) 在零点先除掉公因子 $t$。故
$$
       \frac{[t^3]J(R_\epsilon t)}{[t]J(R_\epsilon t)}
                   \longrightarrow c^2/3>0,\qquad
       \frac{[t^3]U(R_\epsilon t)}{[t]U(R_\epsilon t)}
                   \longrightarrow \pi^2/12<1 .                   \tag{3}
$$
所以即使热磁商的三次比与一有固定距离，仍可有 (2)。本例随 $\epsilon$ 改变图和插入，不能当作同一实际切线上的远端磁标和远端热标。例如若以两站各自的磁荷一次项作为其质量，则混合热二次读数与这两份质量之积的比为 $AB(1-g^2)/[(A+\epsilon g)(\epsilon+Ag)]$，趋于无穷。固定支撑及固定热单位下，真实的[热近对系数 (5)](../../20261211-tangent-uniqueness/thermal/charge.md)给的是有界核。

## 使用范围

在实际窗已调成首根一时，若磁插入首枚严格正零点 $b_1$ 一致离开一，且 $[t]U$ 有共同上盖，则[热磁商 (7)–(8)](../../20261211-scale-rigidity/quotient/pick.md)给 $U(t)\le t[t]U/(1-t^2/b_1^2)$ 于 $0<t\le1$。此条件下可用磁荷端消失传递给热插入。这里只核对该充分条件及不能仅用低阶标量信息替代它，没有证明真实近极值窗已具有该间隙。
