# 实际切线上的重叠首根严格正性

采用[一般余弦锥 (1)–(3)](cone.md)、[差窗模比较 (1)](difference.md)、[严格 Rayleigh 及其法向结论][ray]、[短点平方 (1)][square]和 [t13w 严格插入 (4)][strict]。此处按所引工作稿为前提，未独立复核上游。以下读数均来自同一实际切线 $X$。用 $M(w)=E\cos X(w)$。

## 定理

设 $x,y$ 是非零非负光滑紧支窗，各在首根前或恰在首根，则
$$
     N(x,y):=E[\cos X(x)\cos X(y)]
                     \ge M(x)M(y).
$$
以下两种情形严格大于。

* 两个窗至少一枚严格在首根前。
* 两个窗的正区有非空交集。

第一项不要求支撑接近。第二项允许同时取首根，无须两窗同比例。

## 首根前与单侧导数

设 $x$ 严格在首根前。固定 $y$ 并考虑
$$
                 T(s)=\frac{N(sx,y)}{M(sx)}-M(y).
$$
它在首根前非减，由 [归一余弦导数配对](cone.md) 及端点连续性。零点处二次项为 $-\operatorname{Cov}(X(x)^2,\cos X(y))/2$，严格正。若 $y$ 恰在首根，这是 [严格插入 (4)][strict]。若 $y$ 在根前，则 $-\operatorname{Cov}(X(x)^2,\cos X(ty))/M(ty)$ 的零点级数逐项非负，由[逐键删图](../../20261211-conformal-locality/choice/magnetic/delete.md) 传递；由首根处严格性该级数不恒零，故在 $t=1$ 严格正。因此 $T(1)>0$。

现在两窗都在首根，反设 $N(x,y)=0$。刚才同样的单调性和二次项给
$$
      \alpha=\frac{D_x N(x,y)[x]}{DM(x)[x]}
           =\lim_{s\uparrow1}\frac{N(sx,y)}{M(sx)}>0 .
$$
极限有限用首根简单。交换两端得 $\beta>0$。对任何 $p$ 紧支在 $\{x>0\}$，可将 $x+t p$ 重新校准到首根，对小正负 $t$ 都是非负窗，且首根曲线可微。$N$ 在曲线上的值非负，当前取零。因此
$$
 D_xN[p]=\alpha DM(x)[p],\qquad
 D_yN[q]=\beta DM(y)[q]\quad(\operatorname{supp}q\Subset\{y>0\}).     \tag{1}
$$

## 实背景的二阶约束

设 $m=M(x-y)=-M(x+y)\ge0$，后一个等号来自 $N=0$。对任一实窗 $p$，函数
$$
 |E\exp(tX(p)+\mathrm i X(x-y))|^2-
 |E\exp(tX(p)+\mathrm i X(x+y))|^2
$$
在实轴非负，在零点取零。取 $t^2$ 的系数，利用 $DM(x\pm y)[p]=D_xN[p]\pm D_yN[p]$，得到
$$
       4 D_xN[p]D_yN[p]\le
           2m E[X(p)^2\cos X(x)\cos X(y)].                         \tag{2}
$$
这里也允许 $m=0$，不用除以两个配分。

若正区有交，取小球 $O$ 的闭包在交内。令 $p=\eta_{z,a}$ 为半径 $a$ 的光滑非负概率窗，$z\in O$，$a$ 足够小。由 (1) 和 [严格 Rayleigh 法向][ray]，左边在球内有统一严格正下界。右边对 $z\in O$ 积分可将 $X(p)^2$ 换成中心化平方，因为 $N=0$。由[短点平方 (1)][square]，该积分趋于零，矛盾。这证明第二项。

若两个正区不交，上述方法不能将 (1) 同时用于同一枚概率窗。此时的严格性已由[后续删根比较](strict.md)给出。相隔足够多尺度的指定形状已有 [分离尺度 (1)](separation.md)。本页不声称有不同尺度之间的协方差余项速度。

[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[square]: ../../20261211-tangent-uniqueness/field/square.md
[strict]: ../../20261211-scale-rigidity/zero/strict.md
