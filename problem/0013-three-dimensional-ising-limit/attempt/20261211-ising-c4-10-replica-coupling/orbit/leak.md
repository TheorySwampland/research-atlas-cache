# 从压力投影消失到全律选择

ising-10，Lacia。采用[共同导数 (1)–(5)](common.md)、[径向投影 (1)–(6)](quotient.md)、[正通量重建 (1)–(4)](attainment.md)及各自候选上游。固定一枚实际切线 $X$，磁压力量见[交叉型 (3)–(5)](radial.md)。结论中 $z$ 只需在一条有正内聚点的序列上变化，故不作逐参数搜索。

## 两种充分条件

记 $r=\Lambda,\ U_z=I[(m^2+z)^{-1}],\ L_z=M^2+z$，
$$
 \begin{aligned}
     T_z&=\tfrac14 L_z^{1/2} r^2 U_z,\qquad
     \Pi_{z,C}=\text{到 }L_z^{1/2}\mathcal G_C\text{ 的正交投影},\\
     d_C(z)&=\|(1-\Pi_{z,C})T_z\|^2,\qquad
     d(z)=\inf_{C\in\mathcal C_X}d_C(z).
 \end{aligned}
$$
投影用复闭包，实初值及实结构下与交叉稿同一。若初值集空，规定下确界为无穷大。由[交叉型 (4)](radial.md)，$d_C(z)$ 是 $N A$ 减去一维泛函的范数平方。它检测的是压力中 $T_z$ 的投影余量，不等于 $E$ 本身。

以下任一条件都使 $X$ 整场尺度固定。

* 有一枚 $z>0$ 和 $C_i\in\mathcal C_X$ 使 $d_{C_i}(z)\to0$，并对某个固定 $l>0$ 有 $\sup_i\|(C_i)_{\le l}\|<\infty$。特别只要**一枚** $z,C$ 有 $d_C(z)=0$。
* 有一列互异 $z_j\to z_*>0$ 满足 $d(z_j)=0$。不要求存在取到下确界的初值，亦不需要对初值有任何共同增长控制。

反向在固定点用 t16y [取等判据 (2)](../../20261211-scale-rigidity/lacunary/saturation.md)和[自由变分约化 (2)](../../20261211-scale-rigidity/lacunary/reduce.md)，可用同一初值使所有 $d_C(z)=0$。所以若 $X$ 不固定，则 $d$ 的零集在正轴没有内聚点。单点 $d(z)=0$ 时任一逼近列的初值质量必在**每个**正长度以内发散。尚未在一般实际切线上证明上述任一种消失。

## 暂时留住一个零端量

若 $d(z)=0$，取趋于下确界的列。$r^2 U_z$ 就在 $\mathcal G$ 中，且其与自身的共同导数逐长度平行，因可以用一个初值的径向图向量强逼近，见共同导数 (3) 后。于是对 $U=U_z$ 有
$$
 \boxed{\quad
     U\in\mathcal K,\qquad
     \chi U\in\mathcal G \quad(\chi\in C_c^\infty(0,\infty)),\qquad
     U,\ V=\mathcal D U\text{ 逐长度平行}.
      \quad}                                                       \tag{1}
$$
第一项来自 $r^2U\in\mathcal K$ 和无零长度，第二项用 $\chi/r^2$，末项由同一带上 $\mathcal D(\chi U)=\chi V+\chi' U$。$U\in\mathcal V$ 是已知的，此处还不能把它放在 $\mathcal G$。

照径向投影稿置 $p=|U|_r^2,\ E(a)=\int_a^\infty(|V|_r^2+zp(r))dr$。令 $R$ 为 $E$ 正区间的上端。现在只有
$$
          0<E(0)\le m_z,\qquad
          -\langle V,U\rangle_r=E(r),\quad V=-E U/p .
                                                                    \tag{2}
$$
后两式在 $(0,R)$，$p>0$ 几乎处处且 $p^{-1}$ 局部可积直到零。具体地，先只以紧支在开正轴的 $\chi$ 测 $\mathcal E_z(U,\chi U)=0$，此时第二槽在 $\mathcal G$，得到 $\langle V,U\rangle_r+E$ 在开轴为常数。因为前者可积，后者趋零，常数为零。再用平行性。$E(0)$ 不足 $m_z$ 时的差即为
$$
                    \mathfrak r(U,U),\qquad
    \mathfrak r(v,h)=\mathfrak m(v,h)
                          -\langle \mathcal D v,\mathcal D h\rangle
                              \ \ge0\quad\text{按型}.
$$
$\mathfrak r$ 消去 $\mathcal G$。以下目标是消去这一项，不能仅靠在开正轴局部化直接断言它消失。

## 初值的共同分量

记 $f_z(r)=\exp[-\int_0^r E/p]$，先限 $0\le r<R$。对每个 $C\in\mathcal C_X$ 有
$$
     \boxed{\qquad
       \langle U,C\rangle_r/p(r)=a_z(r)
                    =\frac1{E(0)f_z(r)}\qquad(0<r<R).
          \qquad}                                                  \tag{3}
$$
此处 $a_z$ 是点态系数，与交叉型稿的有号测度相差密度及共轭。取任一光滑紧支于 $[0,R)$、近零常数的 $\chi$，用 $\chi C\in\mathcal G$，
$$
     \chi(0)=\mathcal E_z(U,\chi C)
                    =\int_0^R[-\chi' E a_z+\chi z p a_z]\,dr .
$$
故 $(E a_z)'=-z p a_z,\ (E a_z)(0)=1$，代入 $E'=-E^2/p-zp$ 得 (3)。没有过多份初值的共同极限。特别 $\mathcal K$ 中由各 $C-C'$ 的紧窗乘积生成的闭空间与全部 $U$ 的长度乘子正交。

对两个满足 $d(z)=d(y)=0$ 的参数，$U_z,U_y$ 在长度重数上共线于二者不为零的区域。这里不需要对不可数个 $C$ 逐谱点取共同代表。具体对 $U_z,U_y$ 各用可数多个紧窗乘初值之和作普通逼近，合取这两组可数表。对每个初值，(3) 给出了与 $U_z,U_y$ 的共同投影。于是
$$
           \frac{U_z}{p_z a_z}
                 -\frac{U_y}{p_y a_y}
$$
在共同正长度段与这两个可数表内的全部初值逐点正交。先限制两个分母倒数有界且长度紧的事件，在此事件上向量自身属于两表生成的长度乘法闭空间，故为零。去掉限制即得共线。特别在 $(0,R_z)$ 上 $U_y$ 的分量总在 $U_z$ 的径向子空间中，$R_y<R_z$ 时余段为零。

## 在零端验标定

固定非负偶光滑紧 Fourier 支撑的 Schwartz 窗 $\psi$，$\psi(0)=1$，支撑半径按逆 Fourier 取一。令
$$
               h_n=\psi(M/n)\Phi=I[\psi(m/n)] .
$$
$h_n$ 支在 $r\le1/n$，$h_n\to\Phi$ 于质量型的反对偶，且 $\langle C,h_n\rangle=1$ 对每个初值成立。

先用第二种条件，固定列内一枚 $z$ 及 $0<l<R_z$。仅在 $(0,l)$ 上看径向空间。由于刚证的共线，每个 $U_{z_j}$ 在此段都属于 $U_z$ 的普通径向子空间。而 $U_y$ 关于 $y>0$ 在普通范数中实解析，故对一切 $y>0$ 这一点成立。磁预解的闭张成等于单磁空间，于是每个 $h_n$ 在此段也属于该空间。由 (3) 及任一固定初值，对 $1/n<l$ 有
$$
                          1=\langle a_z U,h_n\rangle .
                                                                    \tag{4}
$$

第一种条件只用一个参数。缩小 $l$ 使 $l<R_z$，由假设，沿子列 $(C_i)_{\le l}$ 有一个普通弱极限。取实或复 $b_i C_i\to r^2 U$ 于质量图，其中 $b_i$ 近零常数且光滑紧支。由 (3)，
$$
      \int_0^l |b_i a_z-r^2|^2 p\,dr\longrightarrow0 ,
$$
因为这是把误差投到 $U$ 的长度乘法空间。按子列 $b_i\to r^2/a_z$ 几乎处处。$p>0$ 几乎处处，区间内 $a_z$ 正且有界。于是 $(C_i)_{\le l}$ 弱趋于 $\mathbf1_{r\le l}a_z U$。为说明除法，在远离零的小闭段中删去任意小 Lebesgue 测度的集合，让 $b_i$ 一致收敛，则删后由 $b_i C_i\to r^2 U$ 得普通强收敛。再让删去的集合与靠零线段趋零，任一固定测试可先投到 $\mathcal K$，其长度谱绝对连续，而 $(C_i)_{\le l}$ 有共同普通界。因此 (4) 仍成立。

将 (4) 中的 $a_z$ 在 $[0,l/2]$ 以外光滑截断于 $[0,l)$。此处 $a_z$ 自身只需绝对连续，$a_z'=E a_z/p$ 有 $\int_0^l |a_z'|^2p<\infty$。对任一近零常值、导数紧支于 $(0,l)$ 的光滑乘子 $\phi$，取大端零值，磁点与双交换子等式给
$$
       \mathcal E_z(\phi U,\phi U)
              =m_z |\phi(0)|^2+\int |\phi'|^2 p\,dr,\qquad
       \langle\Phi,\phi U\rangle=m_z\phi(0).
                                                                    \tag{5}
$$
该式不需 $U\in\mathcal G$。首式从 $\mathcal E_z(U,|\phi|^2U)$ 极化，用实乘子即可，参考 08 [点源 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/screen/source.md)的同参数计算。按 $L^2(p\,dr)$ 逼近截断后 $a_z$ 的导数并从大端取原函数，$p^{-1}$ 的局部可积性使函数一致收敛，(5) 传到所需乘子。于是 (4) 令 $n\to\infty$ 得
$$
                    \boxed{\qquad 1=m_z/E(0).\qquad}               \tag{6}
$$
这一步只用点源近似的质量负图收敛，没有将 $C_i$ 的范数移出极限。

## 回到共同导数

由 (6) 和 $\mathfrak r$ 的非负性，$\mathfrak r(U,h)=0$ 对一切型域 $h$ 成立。同理 $\phi U$ 在 $\mathfrak r$ 的核中，$\phi$ 取近零常数、导数紧支且有界。确实用 (1) 的导数乘法式、(2) 及一次分部，$\|\mathcal D(\phi U)\|^2+z\|\phi U\|^2=E(0)|\phi(0)|^2+\int|\phi'|^2 p$，与 (5) 一样，大端不为零时亦可按扩大截断使用。故[径向投影 (1)–(6)](quotient.md)的全部推导成立，只须将其中的 $\mathcal G$ 换成 $\ker\mathfrak r$。它在 $\mathcal V$ 闭，且每个 $\phi U$ 上的共同导数公式已经证明。由此 $P_U$ 约化质量，$\operatorname{Ran} I\subset\mathcal H_U$，$R=\infty$。同样替换[重建 (1)–(4)](attainment.md)中的 $\mathcal G$ 得一份实现全部参数自由极小值的调和初值，遂证结论。

这个证明还说明第二种条件可只要求 (1) 在每个所选参数成立。若 $X$ 不固定且初值集非空，$d(z)$ 在避开其离散零点的任意正紧段有正下界。确实 $4\sqrt{d(z)}$ 是 $r^2 U_z$ 到固定集合 $\bigcup_C\mathcal G_C$ 的 $\mathcal E_z$ 距离，$\mathcal E_z$ 局部一致等价，$r^2 U_z$ 在 $\mathcal V$ 连续，后者见 02 [预解式长度图](../../20261211-ising-c4-02-entropy/pencil/magnetic.md)。
