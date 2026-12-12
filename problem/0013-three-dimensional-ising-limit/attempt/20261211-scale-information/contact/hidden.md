# 一枚固定内标的交换估计为何不能只用超模性

ising-max-04（t180），Lacia。抽象反测。本页没有构造题定 Ising 切线或有限 Ising 图。测试的是[倾斜交换 (1)–(4)](slope.md)（12b76a4f）配上 09 [小球填入 (2)](../../20261211-ising-c4-09/projection/fill.md)（81d5246e）中**只看指定一枚内标**的 $P,L$ 和增长三式。保留了升角公式、正分式及按全部比例删减的超模性。改变内标为另一枚外区探针时，下面的例子会被真实二点估计排除。

## 两维例子

设 $H\to\infty$，$\delta=H^{-100}$，$a=1/3,\ b=1-\delta$。外部标签在一枚体积一的单位立方 $D$ 内，当前激活为可测 $0\le f\le1$，记 $t=\int_D f$。一枚指定内标 $x$ 在距 $D$ 一的地方。以下读数全在既有的内角背景上。记
$$
 R=(1-at)^{-1},\quad S=(1-bt)^{-1},\quad
 B=\sqrt H(1,\sqrt\delta)^\top,\quad w=\sqrt H(1,\delta^{1/4})^\top,
                   \quad T=\operatorname{diag}(R,S).
$$
给出一份行列式 $M_\theta=\det(T^{-1}-\theta w w^\top)$，$\theta$ 只在首个坐标极点前取值。取 $J_\theta=B^\top(T^{-1}-\theta w w^\top)^{-1} B$。沿 $t$ 有正半定铅笔，任一固定允许的 $\theta\ge0$ 下均为正权实极点分式。写无下标为 $\theta=0$。则
$$
   J=H(R+\delta S),\qquad q_x=-\partial_\theta\log M=H(R+\delta^{1/2}S),
           \qquad h_x=\partial_\theta J=H^2(R+\delta^{3/4}S)^2 .
$$
确实 $J_\theta=J+\theta h_x/(1-\theta q_x)$，所以有 09 [单站扰动 (6)](../../20261211-ising-c4-09/projection/perturb.md)的同一秩一更新，按分母 $Q=J$ 或 $1+J$ 计算均可。

## 升角与交换

先取 $Q=J$。$p=-1/J$、$p_\theta=-1/J_\theta$ 都是 $t$ 上递增凸函数，故对全部外标签非负增量都是超模。由 Cauchy 直接有 $J_\theta J_\theta''\ge2(J_\theta')^2$。另有
$$
      p_\theta-p
         =\frac{\theta\,h_x/J^2}
                     {1-\theta(q_x-h_x/J)},\qquad
      q_x-h_x/J=H(\delta^{1/4}-\sqrt\delta)^2\frac{R S}{R+\delta S}.
$$
右端分母中的量递增。分子亦递增，因为 $S/R$ 递增而 $\delta^{3/4}>\delta$。故 $p_\theta-p$ 非减。$p$ 和 $p_\theta$ 加常数后是总变化量至多 $1/H$ 的两份测度分配。$Q=1+J$ 时凸性同样成立，$h_x/(1+J)^2$ 递增。$q_x-h_x/(1+J)$ 是 $\inf_c\{(w-cB)^\top T(w-cB)+c^2\}$，随 $t$ 非减，所以差的单调性也保留。

对每枚外标签方向 $y$ 取单位质量，则 $h_y=J'$、$\Gamma_{xy}=q_x'$、$J_{xy}=h_x'$，撇号为 $t$ 导数。记
$$
         P=\frac{Q^2q_x'}{h_xJ'},\qquad
                    L=\frac{Q h_x'}{h_x J'} .
$$
有 $2\le L\le 2\sqrt P$，来自上述比值非减和 Cauchy。设在半宽 $l\le1$ 的空盒中填入支在同心半宽 $cl$ 的新标签，$c>0$ 充分小，且小盒与 $D$ 相交。则填入后仍有 $1-t\gtrsim l^3$，因大盒与单位立方交集的体积有 $c_0 l^3$ 下盖，而小盒至多 $8c^3l^3$。只要 $l\ge H^{-2}$，$S\lesssim H^6$，于是沿任一填入顺序
$$
              P=1+O(H^{-1}),\qquad L=2+O(H^{-1}) .
$$
例如 $q_x'/H$ 中第二项至多 $C H^{-50+12}$。第一项在所有读数中就是同一枚极点。相应 $\log(h_x/Q^2)$ 的增量至多 $C H^{-1}$ 乘该步 $Q$ 的相对增量。故在 $g(l)=l^{-\beta}$、$1/2<\beta<3/4$ 的情形，凡 $Q\gg g(l)$ 都通过这个固定内标的小球检验。

然而沿全盒的增加，$Q\asymp H$，在 $t=1$，
$$
                    h_x/Q^2\asymp\delta^{-1/2}\longrightarrow\infty .
$$
而在 $t=0$ 该值趋一。第二枚极点在 $1+O(\delta)$，其磁荷权极小。任意真实先后次序都将最后一小段增量分给最后完成的那部分空间标签。[交换稿 (1)](slope.md) 对此例完整成立，所以单靠该几何条件还不能消去这部分。

## 可区分的检验

将两枚不同外标签 $y,z$ 都作为配分的方向，若直接沿用本例的裸行列式，则
$$
        \Gamma_{yz}=a^2R^2+b^2S^2,\qquad
          \left.\frac{Q^2\Gamma_{yz}}{h_yh_z}\right|_{t=0}
                                      \longrightarrow 1+1/a^2 .
$$
这已经与 09 填球 (3) 允许任意外标的入口要求不符。若把外侧标签的自然剂量记为 $df/H$，真实相距固定的两枚单位标签在此计量下真空协方差应为 $O(H^{-2})$，也不能用额外真空项填补上述差。抽象行列式在其初始背景下的单标签磁化为 $a+b$，不满足高荷真实点磁化与远标导数的精确关系。下一步应在实际分解中使用外部角表自身的配分和全部外向方向，避免仅跟随指定 $x$。
