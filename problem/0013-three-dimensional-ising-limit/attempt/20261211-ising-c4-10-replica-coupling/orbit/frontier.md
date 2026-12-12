# 由内紧零自旋波取得有限质量标签

ising-max-10，Lacia。沿用[有理投影 (1)](module.md)的全部候选前提，$n<\infty$。采用 02 [有限损失 (1)–(2)](../../20261211-ising-c4-02-entropy/loss/residual.md)、[增广网的选取](../../20261211-ising-c4-02-entropy/ray/graph.md#网的选择)和[长度前沿 (1)](../../20261211-ising-c4-02-entropy/outgoing/length.md)，Git blob 为 7a7214ba、07e42005、48a7f0f6。无需长度生成空间约化质量。

## 两个标签空间

去掉质量零。在翻号奇、静止自旋零、横反射为正的内部空间用几何伸缩平凡化为 $L^2(dm;\mathcal Z)$。实结构为标签共轭 $\mathcal C$，全反演加回外部动量后也是系数共轭。此处用[第二份波的平凡化](second.md#质量平凡化)，允许可分无穷重数。几何伸缩和整未来锥的模伸缩在内部质量上分别作用为
$$
   v(m)\mapsto e^{s/2} v(e^s m),\qquad
   v(m)\mapsto e^{s/2} e^{isB} v(e^s m).
$$
$B$ 在 $\mathcal Z$ 上自伴。确实[共同磁列 (4)](column.md)给有限损失及整锥标准，模伸缩除去几何伸缩后与 Poincaré 及几何伸缩对易。整锥模共轭是动量标签上的常反酉 $J$，$J B J=-B$，使用同一平移关系及几何伸缩对易。上述空间各对称性为真空网的对称性，因而在此保持。共同磁标签记为实单位向量 $e$，真空波的质量幅度为 $m^j e$ 乘固定常数，$j=d-1$。这里在直积分上使用共同波。

以 $Y$ 表含[有理投影](module.md)的 $\mathcal L$ 的最小常质量标签空间，即
$\mathcal L\subset L^2(dm;Y)$。确实 $\mathcal L$ 在零自旋、翻号奇及正横反射中，最后一项因为横反射保持磁波和 $\Lambda$，故固定 $W$ 的像。记
$$
                  E=\operatorname{span}_{s\in\mathbb R} e^{isB}e .
$$
则
$$
 \boxed{\quad \dim E=\#\operatorname{supp}\rho\le n,\quad
              E+\mathcal C E\subset Y,\qquad
                        \dim Y\le n(2+\deg q).\quad}                 \tag{1}
$$
这里 $q$ 是清掉有理投影分母的多项式。$Y$ 在 $\mathcal C$ 下不变。没有断言 $B$ 保持 $Y$。$E$ 在 $J$ 下不变，因为在共同实磁波上 $Je=e^{i\pi d}e^{-\pi B}e$，再用 $J B J=-B$。第一条谱数等式用 02 剩余谱律。若取另一模参数方向，所有模公式须同时换号。

## 一份有限阶常微分方程

令 $\ell=\log m$，把质量表示改成 $d\ell$，即波乘 $m^{1/2}$。从内紧光滑长度波 $f(x)$ 经 $W L(p)$ 到此表示的核写为 $G(x+\ell)$。$x=\log\Lambda$，$L=qP$。$G$ 是实的 $\operatorname{Hom}(V,\mathcal Z)$ 值温和分布。可先取 $W$ 再投到上述物理扇区，得交织反向平移的有界算子，即 Fourier 反射后乘有界算子值函数。对其分布核施多项式微分得到 $G$。不要求原 $W$ 的像已在零自旋内。

对任一实标签 $v$ 记 $g_v=G^\top v$。在 $x$ 上，
$$
  \boxed{\quad
       q(p+2i)R(p)g_v=e^{2x}q(p-2i)g_v .
                 \quad}                                             \tag{2}
$$
确实以 $u_v$ 表未施 $L(p)$ 的 $W$ 压缩广义质量一波。由 $L(p)$ 保实且形式自伴，$g_v=L(p)u_v$。对 $L(p)f$ 用有理投影 (1) 的质量等式，有
$$
               L(p)H_0 u_v=L(p)u_v .
$$
上述写成 $\ell=0$ 合法，因为两边在 $\ell$ 连续取测试后都是分布的平移或再乘 $e^{2\ell}$。由有理投影式
$$
 q(p-2i)L(p) H_0
       =e^{-2x}q(p)L(p+2i)R(p)
       =e^{-2x}q(p+2i)R(p)L(p)
$$
即得 (2)。一步都未对 $u_v$ 用非局部投影。

(2) 的最高阶系数可逆。取到 $1+\deg q$ 阶导数的一阶系统，形式为 $z'=(D_0+e^{2x}D_1)z$，其中矩阵恒定。故分布解光滑，且首槽由维数至多 $n(2+\deg q)$ 的空间给出。于是 $v\mapsto g_v$ 的核的正交补正是 $Y$，证维数上盖。还得到
$$
       G(x)=\sum_{\gamma,k} e^{(\gamma+2k)x}P_{\gamma,k}(x)
                            \qquad(x\to-\infty) .                  \tag{3}
$$
$\gamma$ 取有限个根，$k\ge0$，系数为矩阵多项式。用[第二份波 (6) 后](second.md#质量核在长度零的展开)的一阶递推，故负端任意固定阶有余幂，容许对数和共振，级数在有限 $x$ 上收敛。把 $G(x+\ell)$ 对 $f$ 积分后，每个非零首项的 $\ell$ 指数实部严格正，由普通二次可积性排除非正的首段。因此一切实际出现的 $dm$ 幅度 $m^{j+\alpha}P(\log m)$ 均有 $\Re\alpha>-\delta$。其多项式的全部常向量系数在所有内紧 $f$ 下张满 $Y$，否则 (3) 的收敛和唯一性给出更小的 $Y$。

## 整锥标签为何全在其中

固定共同磁波 $f(m)e$，记 $v_t=e^{-itM}f(m)e$，取 $t\to+\infty$。因其仍为共同磁波，属于 $\mathcal L$。由 02 长度前沿 (1)，其真长度谱在 $r-t$ 紧，即先取大 $A$，$|r-t|\le A$ 外的范数可一致任意小。这里内部的模质量坐标为 $m^{iB}v(m)$。前沿式在单切线上用，再在磁权上积分亦成立，两种把模伸缩平凡化成普通伸缩的质量表示只差一个固定标签酉。

在 $x$ 坐标，上述带宽为 $O_A(1/t)$。有理投影 $P(p)$ 在正负实无穷有同一常数极限 $P_\infty$，剩余乘子平方可积。因此对任一有界 Borel 乘子 $h_t(r)$，$\|h_t\|_\infty\le1$，
$$
      \|(P(p)-P_\infty)\,h_t W^*v_t\|\longrightarrow0 .
$$
在带内用二次卷积核与输入一次范数的乘积作上盖，带外用原算子范数。再用 $h_t=1$ 和 $P_\infty$ 与 $h_t$ 对易，得 $h_t(\Lambda)v_t$ 距 $\mathcal L$ 趋零。

任取 $z\perp Y$ 和另一质量窗 $g$。$e^{-itM}g(m)z$ 同 $\mathcal L$ 正交，故对 $h_t=\mathbf1_{r>t+l}$ 上述两波的乘子矩阵元趋零。前沿式极化给任意 $l$，
$$
   \int_l^\infty
       \left\langle
          \int_0^\infty e^{ium}m^{iB} g(m)z\,dm,
          \int_0^\infty e^{ium}m^{iB} f(m)e\,dm
       \right\rangle du=0.
$$
取质量紧窗，内积连续，故在 $u=0$ 也为零。变动两窗即有
$\langle z,e^{isB}e\rangle=0$ 于一切 $s$。于是 $E\subset Y$。$Y$ 保实给出余下包含。

若 $q$ 为常数且有理投影为恒等，(2) 即普通二阶方程，允许外带经零端耦合。一般情形的阶数上盖仅用于有限性及 (3)，未取作最优。
