# 径向能量的一阶分裂

采用[割线](secant.md)、[两端能带](space.md)、[振幅局部化](exchange.md)的设定。
在固定切线 $X$ 的能级 $\lambda>0$，取 $a,b\in E$，令
$$
 K^\lambda_v(a,b)
   =(S/s)^\lambda\int_{S^2}
          \langle a_s\,O_v(n)\,(b)_S\rangle\,d\omega(n),
                   \qquad 0<s<1<S .                                \tag{1}
$$
$d\omega$ 是总面积 $4\pi$ 的面积元。
球面读数取保范代表。
插入为[割线 (3)](secant.md)的局部点态，所用三处始终分离。
上述双线性型与 $s,S$ 的选择无关，由端点的球面条件传递。
对局部插入先取正余量的截断，再用球面 Markov 性，送截断到点即得。
它关于 $a,b$ 对称，由单位球反演、$S=1/s$ 及[维数三标量的初级性](../../../20261211-conformal-locality/choice/drift/band.md)。
取得 $\lambda=3$ 的翻号偶立方不变子空间时，三枚态全是标量，(1) 等于通常单位球面规范的三点系数乘 $4\pi$。

本页结论为
$$
 \boxed{\displaystyle
  \left\{\frac{\mu-\lambda}{d_j}:
            \mu\in\operatorname{Spec}D_{Y_j}\cap I\right\}
             \ \longrightarrow\
      \operatorname{Spec}(K^\lambda_v|_E) .}                        \tag{2}
$$
两端都用[能带稿](space.md)中同一对称部分，按重数计。
符号采用 $\log p_X-\log p_{Y_j}$ 和 $Y_j$ 的能量减 $X$ 的能量。
极限沿给出割线 $v$ 的子列。
不假定这些切线嵌入一个预先给定的可微族。

## 两项伸缩之差

固定 $a,b$，使用[能带稿 (1)](space.md)的报告函数。
记 $F_0=U_a V_b$，$F_1=U_a V_b^{(2)}$。
$F_1$ 作为固定数据上的函数时，外端只作白噪坐标的拉回，物理信号系数在两个端都先取 $b_{2h}$。
在 $Y_j$ 上另将外端额外乘 $q=2^{\Delta_j-\Delta}$ 才是该稿中的实际读数。
令
$$
    M_i=\frac{C_{2^i}^X(a,b)-C_{2^i}^{Y_j}(a,b)}d,\qquad i=0,1.
$$
把 $F_1$ 的两端物理几何都缩小一半得到 $F_1^\downarrow$，这时外端与 $F_0$ 完全相同。
两端均用强度 $b_h$。
记 $S_h(F)$ 为这一共同高报告下的两边期望差除 $d$。
$F_0$ 的内端使用高报告减弱到 $b_{2h}$ 后的版本，故 $M_0=S_h(F_0)$。
另取径向光滑函数 $\eta$，在半径四内为一，在半径八外为零。
由[振幅局部化 (3)–(4)](exchange.md)，
$$
 M_1=S_h(F_1^\downarrow)+L^j_{2h}(\eta,F_1)
                 -L^j_h(\eta(2\,\cdot),F_1^\downarrow)+o(1).        \tag{3}
$$
事实上将 $Y_j$ 两端都乘 $q$ 后，差商等于 $S_h(F_1^\downarrow)$。
把第一端振幅改回一，应加的正是该稿 (3) 右侧。
这一步处理了两模型磁维数不相同的情形。

对紧支权 $H$ 简写
$$
            R_h(H,F)=S_h(F)-L^j_h(H,F).
$$
下两式只用 $X$ 内部的传递，
$$
 \begin{aligned}
  2^\lambda R_h(\eta(2\,\cdot),F_1^\downarrow)
                    &= R_h(\eta(2\,\cdot),F_0)+o(1),\\
  2^\lambda L^j_{2h}(\eta,F_1)
                    &= L^j_h(\eta,F_0)+o(1).                       \tag{4}
 \end{aligned}
$$

说明第一式。
用[无条件一阶式 (4)](../../../20261211-conformal-locality/choice/drift/secant/observe.md)展开两份 $S_h$。
固定母盒足够大，包含两端和所需权，另留固定正余量。
盒内常强度，向外延拓为同一径向报告。
两份都在 $X$ 真输入下配对，若测试另需独立噪声，先平均即可。
除 $d$ 后余项上盖 $C d^{1/4}h^{-6}=o(1)$。
常强度区内取平移均匀的边长 $h$ 网和独立顺序，域外同用一份自然网及顺序。
距权支撑有固定余量时，网格衔接只需在外面处理。
由[加强尾部](../../../20261211-conformal-locality/choice/drift/secant/extension.md)，把权内单元换成平稳全空间版本，总代价至多 $C h^{-3}p(h)h^{500}=o(1)$。
故 $R_h$ 就是同一径向单元和乘权 $1-\eta(2\,\cdot)$ 的结果，差 $o(1)$。

这些单元中心全部在半径二以外。
可把它们截到不碰半径一的区域，误差 $o(1)$。
具体对第 $l$ 个远二幂层，用观测距离 $c(1+l)/h$ 截断，在固定母盒内令 $l=0$。
这份截断仍在半径一外，由[观测几何](../../../20261211-conformal-locality/choice/drift/secant/geometry.md)的径向对数距离，$c$ 取固定小量。
各层有 $O(h^{-3})$ 格，总费用至多
$$
        C h^{-3}p(h)\sum_{l\ge0}(1+l)^{32}
                              \left(\frac h{1+l}\right)^{500}.
$$
所有截断单元与外端共同只读半径一外。
按[能带稿 (2)](space.md)，在 $X$ 下两种内端向半径一的条件投影分别是 $2^{-\lambda}a$ 与 $a$，均差任意 $h$ 幂。
两份投影配对的其它资料完全相同。
此误差可在整个[无条件一阶式](../../../20261211-conformal-locality/choice/drift/secant/observe.md)所用的有限域中直接求和。
该式至多用 $O(d^{-1/1000})$ 个二幂层，每层格数 $O(h^{-3})$，每格除差后的范数至多 $C(1+|\log h|+l)^{32}$。
故总费用只损失固定负 $h$ 幂，任意幂精度足够。
这样得到第一式，无须先按 $j$ 截到某个固定外半径。

第二式中，先将单元截到与两份外端均有正距，代价仍为 $o(1)$。
$F_1$ 的内端与 $F_0$ 完全相同，两份外端投到半径 $R$ 后为 $2^{-\lambda}(b)_R$ 与 $(b)_R$ 加任意 $h$ 幂。
将 $F_0$ 的强外端按[换精度稿](exchange.md)的两路耦合放在弱单元中，此处截断已与该端分离。
先得 $2^\lambda L^j_{2h}(\eta,F_1)=L^j_{2h}(\eta,F_0)+o(1)$。
再用该稿 (1) 第二行得到 (4)。

## 留下一个闭环带

将 (4) 代入 (3)，按 $M_0$ 的定义精确整理，有
$$
  2^\lambda M_1-M_0
       = L^j_h\big(\eta-\eta(2\,\cdot),F_0\big)+o(1).               \tag{5}
$$
权支撑在半径二至八之间。
所有单元可截到半径一和 $R$ 之间，故由[能带稿 (2)](space.md)将两报告端换成原场端 $a,(b)_R$，配对误差为 $o(1)$。
此时端点固定，按[换精度稿 (2)](exchange.md)，(5) 的极限为
$$
   \int\big[\eta(x)-\eta(2x)\big]
                      \langle a\,O_v(x)\,(b)_R\rangle\,d^3x .
$$
在 $x=r n$ 处将所有资料伸缩到单位半径。
$O_v$ 有 $r^{-3}$ 因子，两球面半径为 $1/r,R/r$。
按 (1)，角向积分为 $r^{-3} R^{-\lambda}K^\lambda_v(a,b)$。
而
$$
         \int_0^\infty[\eta(r)-\eta(2r)]\,\frac{dr}{r}=\log 2 .
$$
所以 $2^\lambda M_1-M_0$ 的极限是 $R^{-\lambda}\log 2\,K^\lambda_v(a,b)$。
[能带稿 (4)](space.md)中 $X$ 的项相消到任意 $h$ 幂，故这正是该稿末节所需的 $D_j^*/d$ 极限，得到 (2)。
