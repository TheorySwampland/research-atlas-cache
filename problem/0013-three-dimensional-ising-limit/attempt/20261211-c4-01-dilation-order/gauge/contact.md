# 磁荷逼近单站界时任意两条插入的强迫形式

本端 ising-c4-01。候选。采用[条带表示 (1)–(5)](strip.md)、09 端[磁化最低点 (1)][minimum]以及[非负系数 (3)][positive]。下列两条插入允许随主窗改变，不作尺度、紧性或方差限制。

## 结论

令 $Q$ 取有限铁磁图非负探针的磁化，或题定三维临界原格、实际磁切线的远端磁荷。记 $I(v)=DQ(0)[v]$，远端情形为积分或站权和。令 $P$ 是 $-[t^3]Q(t f)$ 的三线性极化。取任意一列非零非负窗 $f$，每项均可另换场、探针和正单位。取有限支撑站权或光滑紧支体窗，记 $I=I(f)>0$，以主窗强度规定
$$
             F(f)=2/\pi,\qquad \frac{3P(f,f,f)}{I}\longrightarrow1 ,
                                                                    \tag{1}
$$
$F$ 为首根倒数。这正是 $P(f,f,f)/(I F(f)^2)$ 逼近条带上盖 $\pi^2/12$。对任意实插入 $|u|,|v|\le f$，则
$$
 \boxed{\begin{aligned}
          Q(zf)/I &=\tanh z+o(1),\\
          D_u Q(zf)/I &=\frac{I(u)}{I}\operatorname{sech}^2 z+o(1),\\
       -D_uD_v Q(zf)/I
          &= \frac{6P(f,u,v)}{I}\tanh z\,\operatorname{sech}^2 z+o(1).
 \end{aligned}}                                                     \tag{2}
$$
误差在 $\Re z\ne0$ 与 $|\Im z|<\pi/2$ 的并域中紧开一致，可以在 $z$ 上任意固定阶求导。特别是以 $B$ 表 $[t^5]Q(t f)$ 的对称极化，有
$$
 \boxed{\qquad
      3P(f,f,u)=I(u)+o(I),\qquad
      5B(f,f,f,u,v)=2P(f,u,v)+o(I).
       \qquad}                                                      \tag{3}
$$
若 $P(f,f,u)$ 按正密度表示，则第一式给相对于 $I$ 的全变差控制。第二式的误差只按左右两枚独立插入读，不宣称在双标全变差下小。

## 正规族

由[条带稿 (5)](strip.md)，概率测度在 $[0,1)$ 内的一阶矩是 $1/3-P(f,f,f)/I\to0$，故 (2) 第一式在正实轴成立。下面每次选取一枚 $|v|\le f$，记
$$
                 R(z,w)=I^{-1}Q(z f+w v).
$$
在 $\Re z>|\Re w|$ 有 $\Re R\ge0$，在 $|\Im w|<\Im z<\pi/2-|\Im w|$ 有 $\Im R\ge0$。第一项用 Lee–Yang，第二项用[任意实背景的虚部正性](../angle/tube.md)及首根单调性。极限传递同条带稿。由正实部或正虚部的正规性，在各自的连通域可取紧开收敛子列。固定正实 $z$ 已有收敛，第二个域可用正虚 $z$ 的条带界。在 $|z|+|w|<\pi/2$ 亦有正规性。确实按非负系数绝对值上盖于
$$
        I^{-1}Q\big(i(|z|+|w|)f\big)/i
                          \le\tan(|z|+|w|).
$$
因此可在这些区域、翻号和共轭区域取同一子列极限，仍记为 $R$。有 $R(z,0)=\tanh z$。对 $x=\Re z>0$，右半面到圆盘的分式给
$$
 \big|\partial_w^k R(z,0)\big|\le C_k x^{-k}\Re\tanh z,\quad k=1,2 .
                                                                    \tag{4}
$$
例如在 $|w|<x$ 中减去常数 $i\Im\tanh z$，再除以 $\Re\tanh z$ 即得在零取一的正实部函数。类似地可在虚部为正的域估计，以 $d=\min(\Im z,\pi/2-\Im z)$ 替 $x$、$\Im\tanh z$ 替 $\Re\tanh z$。

## 整数次虚移

记
$$
          a(z)=\partial_w R(z,0),\qquad r(z)=-\partial_w^2R(z,0).
$$
$a$ 偶、$r$ 奇。在 $x>0$，由实场正关联和 GHS，
$$
     |a(x)|\le\operatorname{sech}^2x,\qquad
         |r(x)|\le2\tanh x\,\operatorname{sech}^2x.
$$
在每个 $n\in\mathbb Z$，磁化最低点给
$$
          \Re R(x+i n\pi,w)\ \ge\ R(x,\Re w)\qquad(|\Re w|<x).
$$
$w=0$ 取等。一阶和二阶条件分别为
$$
       a(x+i n\pi)=a(x),\qquad
       \Re\big(r(x+i n\pi) w^2\big)\le r(x)(\Re w)^2 .
$$
特别地 $r(x)\ge0$，且
$$
             |r(x+i n\pi)|^2\le r(x)\Re r(x+i n\pi) .              \tag{5}
$$
第二个结论直接由实、虚部两个变量的二次型行列式得到。

$a(z)$ 于是有周期 $i\pi$。用此周期、给定开条带和左右半面，延拓到全平面，只剩 $i\pi/2+i n\pi$ 处可能有奇点。以 $z_*=i\pi/2$ 为例，在 $\Re z\ge|z-z_*|/2$ 用 (4)；靠近虚轴从条带内侧用虚部估计，另一侧先作周期平移，其余象限用翻号。得 $|a(z)|\le C|z-z_*|^{-2}$。故 $a(z)\cosh^2 z$ 整。它在 $\Re z\ge1$ 有界。事实上在各条水平线 $\Im z=n\pi$ 有共同上盖，在 $\Re z=1$ 亦然，内部按 (4) 至多 $C e^{2\Re z}$。在每条相邻水平线间先乘 $e^{-\epsilon(z-i n\pi)^2}$ 截断再送 $\epsilon\downarrow0$，即有共同上盖。偶性和周期性补全平面，故此函数恒等于 $a(0)$。这给出 (2) 第二式。

## 二阶插入的右半面

置 $h(z)=r(z)\cosh^2 z$。这是奇函数，$h(x)\ge0$ 于正实轴。按 (4)、(5) 和上一节同一截断，
$$
        |h(z)|\le C\quad(\Re z\ge1),\qquad
        |h(z)|\le C x^{-3}\quad(0<x=\Re z\le1).                    \tag{6}
$$
这里不假定 $r$ 有周期。关键为
$$
                   \Re h(z)\ge0\qquad(\Re z>0).                   \tag{7}
$$

现给出边界分布的细节。对实 $\tau$ 且 $|\tau|\le1/4$，$z\mapsto R(z,i\tau)$ 在右半面实部非负。对 $k=0,1,2,3$，$0<x\le1$ 时有
$$
       |\partial_\tau^k R(x+i y,i\tau)|
                    \le C_k(1+|y|)^2 x^{-1-k}.
$$
为见此式，先让 $\tau$ 为复数且 $|\Im\tau|\le x/2,\ |\tau|\le1/2$，在 $\Re z>x/2$ 用正实部估计，以 $z=1$ 处的一致界为准，再对 $\tau$ 求导。于是取 $x\downarrow0$ 的温和分布边值和取 $\tau$ 的前两阶导可交换。直接证明可对任意 Schwartz 函数 $\varphi$ 作配对，取关于 $x$ 的六阶 Taylor 积分余项，从 $1$ 展至 $x$。各阶 $x$ 导数按全纯性移到 $\varphi$ 的 $y$ 导数上，余项核在 $x\le s\le1$ 时上盖于 $C s^5$，故余项对所需 $\tau$ 导数均一致可积。此证法也给出一致的有限个 Schwartz 半范数上盖。

记 $\nu_\tau$ 为该实部边值，故 $\nu_\tau\ge0$，而 $\nu_0$ 是 $\Re\tanh z$ 的边值，仅支于 $\pi/2+\pi\mathbb Z$。对任意非负 Schwartz 测试 $\varphi$，
$$
             \langle\nu_\tau,\cos^2(y)\varphi(y)\rangle\ge0
$$
在零取等。取二阶导给 $\Re h$ 的边值为正分布。确实 $\partial_\tau^2 R(z,i\tau)|_0=r(z)$，且 $\cosh^2(x+i y)\to\cos^2 y$ 连同所有 $y$ 导数一致，故乘子可先后取极限。

在 $a<\Re z<b$ 令 $0<a<x<b,\ b\ge1$。由 (6)，$\Re h$ 是有界调和函数，可用竖条带 Poisson 核恢复。左边的核为
$$
 \frac{\sin(\pi(x-a)/(b-a))}
      {2(b-a)\{\cosh(\pi(y-t)/(b-a))-\cos(\pi(x-a)/(b-a))\}} .
$$
令 $a\downarrow0$，核在 $t$ 的 Schwartz 空间收敛，极限非负，故左边贡献非负。右边贡献下盖为 $-C x/b$，令 $b\uparrow\infty$ 即得 (7)。

## 两个方向给出相反的界

若 $h$ 恒零则已证所需结论。否则 $\Re h>0$ 于右半面，$h'(0)>0$，后者也可从零处 Taylor 展开看出。由 (5)，
$$
                \Re\frac1{h(x+i n\pi)}\ge\frac1{h(x)} .
$$
正实部表示中 $1/h$ 在每个 $i n\pi$ 的原子质量至少为 $1/h'(0)$，以核 $\Re(1/(z-i n\pi))$ 计。确实将上式乘 $x$ 送零即取到该原子。因而在正实轴
$$
           \frac1{h(x)}\ge\frac1{h'(0)}
                 \sum_{n\in\mathbb Z}\frac{x}{x^2+n^2\pi^2}
                     =\frac{\coth x}{h'(0)} .                     \tag{8}
$$

另一方面，$x>0$ 时
$$
                \Im R(x+i\pi/2,w)\ge0\qquad(w\in\mathbb R,\ |w|<x)
$$
由内条带连续性成立，在 $w=0$ 取等。取二阶导给 $\Im r(x+i\pi/2)\le0$，故 $\Im h(x+i\pi/2)\ge0$。奇性和共轭给 $x<0$ 的同一结论。由此在 $0<\Im z<\pi/2$ 有 $\Im h(z)\ge0$。

说明上边中点的处理。沿 $z\to z_*=i\pi/2$ 从条带内部及上边靠近，(4) 和对应的虚部估计给 $|h(z)|\le C/|z-z_*|$。在内半圆上有
$$
          s\,h(z_*+s\zeta)\longrightarrow \frac{c_*}{\zeta}
              \quad(|\zeta|=1,\ \Im\zeta\le0),\qquad c_*\ge0.
$$
在 $\Re\zeta>0$ 这是 (7) 的右半面表示取原子，紧开一致，由奇性和共轭得左半面。靠近 $\zeta=-i$，上述增长界给正规性，故极限仍一致。因此挖去的半圆上虚部下盖为 $-o(1/s)$。半圆在固定内点的调和测度至多 $O(s)$，可用半平面中同一半圆外的解作比较，或先反演到半圆盘再在直径奇反射。由 (6) 及左右对称，两远侧的有界影响消失。由极小原理得到所称条带正性。

最后把 $\exp(2z)$ 作为条带坐标，对 $h$ 用[条带稿](strip.md)同一证明。由奇性、实轴有界及条带正性，有有限正对称测度 $\mu$ 使
$$
         h(x)=\int\tanh(x-u)\,d\mu(u)
          =\tanh x\int
             \frac{\operatorname{sech}^2 u}
                  {1-\tanh^2 x\,\tanh^2 u}\,d\mu(u)
          \ge h'(0)\tanh x .
$$
合并 (8) 即得 $h=h'(0)\tanh$。因 $h'(0)$ 正是 $6P(f,v,v)/I$ 的所取极限，极化可用 $(u\pm v)/2$，得 (2)。任意子列都可这样提取，故误差对所有插入一致。分别取一阶、三阶系数即得 (3)。

## 范围

单站或若干独立单站等剂量的情形有精确等号，(2) 不会强迫二阶插入是秩一型。这里没有由全排名比较得到两场间混合三次序，也未在本页排除实际切线的 (1)。

[minimum]: ../../20261211-ising-c4-09/coefficient/minimum.md
[positive]: ../../20261211-ising-c4-09/radius.md
