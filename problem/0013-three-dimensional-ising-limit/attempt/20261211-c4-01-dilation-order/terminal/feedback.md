# 同时磁荷发散集的临界球质量障碍

ising-01 · Lacia。条件证明。采用[三点容量排除](../rank/removal.md)、[分离树](../rank/partition.md)、[代理校准](../rank/calibration.md)、[有限树选权](../audit/selection.md)、[扇形反解](../audit/inverse.md)与[真代理耦合](../rank/coupling.md)。本页给出固定中间代的复扰动、对数导数上盖和树上矛盾。校准在最细叶的共同原格上做，局部磁系数及磁荷都除以格胞单位 $U$。

## 结论

沿用[三点容量稿 (1)](../rank/removal.md)的场列 $Z_n\to Z$、正窗 $v_n$ 和有界闭集 $E$。即
$$
     F_{Z_n}(v_n)<1,\qquad
     J_{Z_n}(v_n\mathbf1_O)\to\infty
        \quad\text{对每个与 }E\text{ 相交的开集 }O .
$$
二点平方根用 $g_n(1)=1$ 的单位，在固定正尺度上趋于 $g$。则
$$
 \boxed{\quad\text{不存在支在 }E\text{ 上的概率 }\nu
       \text{ 和有限常数 }C_\nu\text{ 使 }
     \nu(Q_r(x))\le C_\nu/g(r)\quad(0<r\le1,\ x\in E).\quad}       \tag{1}
$$
特别是[同时发散集 (1)](peak.md)中保留极限二点根的情形不可能。沿子列先对二幂尺度取极限即可，再由滑动幂覆盖其它半径。本页只需一个场，不用同窗三次严格差。由小侧超额造出同时发散集时，仍须另用该步骤的场序假设。

## 在有限代选权

反设有这样的 $\nu$，可先把 $E$ 改成其支撑。按[分离树](../rank/partition.md)取嵌套的有界分叉树，根记 $o$，第 $j$ 代尺度为 $r_o L^{-j}$。节点 $A$ 的尺度为 $r_A$，其儿子记 $D$。取 $L$ 足够大，使相邻代有 $2\le g_D/g_A\le C_L$，其中 $g_A=g(r_A)$。先有
$$
                          \sum_A g_A^2\nu(A)^3=\infty .             \tag{2}
$$
确实取任意互异三点最后的共同祖先，至少两点分居不同儿子。分离几何给出
$$
    g(\operatorname{diam}\{x,y,z\})^2
      \lesssim_L\sum_{A:\ x,y,z\in A} g_A^2 .
$$
因 $\nu$ 无原子，对三点积分并用[三点容量排除 (2)](../rank/removal.md)即得 (2)。

现在固定充分小的 $\epsilon>0$。对任意 $h>0$，按[有限树选权 (2)](../audit/selection.md)取中间代 $k$ 及支在第 $k$ 代的权 $0\le m_D\le\epsilon\nu(D)$。在前面各代用后代总和，在第 $k$ 代以后把每枚正权 $m_D$ 按 $\nu|_D/\nu(D)$ 分给子孙。舍去全树的零质量节点，可得
$$
 \begin{aligned}
   &m_o>0,\qquad b_A=g_A m_A\le C_0\epsilon,\qquad
     p_{AD}=m_D/m_A,\qquad
     d_A=b_A^2\left(1-\sum_{D\text{ 儿子}}p_{AD}^2\right),\\
   &H_j=\sum_{i<j}d_{A_i},\qquad H_k\ge h
         \quad\text{沿每条保留路径 }o=A_0,A_1,\ldots,A_k.
 \end{aligned}                                                      \tag{3}
$$
这里 $C_0$ 可以依赖原几何和 $\nu$，不用依赖 $h$。选权时 (2) 对 $\epsilon\nu$ 仍成立，故可在固定 $\epsilon$ 后取任意大的路径门槛。上游校准和收缩都只用 $b_A$ 的共同小量及分离几何。保留选权后的总质量，归一成概率可能破坏这一小量。以下没有对 $m_o$ 作共同正下界假设。

## 两种剂量变化

对上述固定权取最底代 $l>k$，按[原格试验 (4)–(5)](../rank/partition.md#原格试验)、[代理校准 (1)–(3)](../rank/calibration.md)和[真代理耦合 (1)–(7)](../rank/coupling.md)用同一张原格。随 $l$ 增大，重选场列的行号和该行的原格。以下省略代理上的 $l$。记
$$
      \Omega=\{0<|z|<3,\ |\arg z|<\pi/12\}.
$$
每个节点有代理站表 $U_A(z)$，满足 $J(U_A(z))=z m_A$。站表 $w$ 用 $M(w)=E e^{i\sigma(w)}$，$J(w)=\ell(\sin\sigma(w))/[U M(w)]$。代理表在 $\Omega$ 全纯，在 $0<t\le2$ 各剂量非负非减，自零起。在上半扇形内每个有效站剂量虚部严格正。各节点的配分都无零。若 $A$ 非叶，则
$$
       U_A(z)=\sum_{D\text{ 儿子}}U_D(u_A(z)),\qquad
                         u_A\colon\Omega\to\Omega.
$$
从[扇形反解 (1)–(2)](../audit/inverse.md)及单层三次系数与 $d_A$ 的两面比较，对 $0<t\le 2$ 有
$$
 \begin{aligned}
   0<u_A(t)&\le t,\qquad
       0\le u_A(t)^{-2}-t^{-2}\le C d_A,\\
   0<\frac{t u_A'(t)}{u_A(t)}&\le 1-c d_A t^2 .
 \end{aligned}                                                      \tag{4}
$$
单儿子时 $u_A(t)=t$。令 $s_o(t)=t$，自上而下置 $s_D(t)=u_A(s_A(t))$，只迭到第 $k$ 代。下文 $s_D=s_D(1)$，$s_D'=s_D'(1)$。沿任意路径，
$$
 \begin{aligned}
   s_{A_j}^{-2}&\le 1+C H_j,\\
   \frac{s_{A_k}'}{s_{A_k}}&=
        \prod_{j<k}\frac{s_{A_j}u_{A_j}'(s_{A_j})}{u_{A_j}(s_{A_j})}
     \le \exp\!\left(-c\sum_{j<k}\frac{d_{A_j}}{1+C H_j}\right)
     \le(1+C H_k)^{-c/C}.
 \end{aligned}                                                      \tag{5}
$$
最末步是对递减函数作左端和。各常数不随 $h,k,l$。

第一种变化是依上述 $s_D(t)$ 同步改动第 $k$ 代参数。由根校准有
$$
    J\left(\sum_{|D|=k}U_D(s_D(t))\right)=t m_o .
$$
第二种变化把 $s_D(1)$ 固定，另加共同乘子 $z$。记
$$
    W(z)=\sum_{|D|=k} U_D(z s_D),\qquad
    S_{k,l}(z)=\frac{M(W(z))}
       {\prod_{|D|=k} M(U_D(z s_D))},\qquad Q_{k,l}(z)=J(W(z)).
                                                                    \tag{6}
$$
这里 $|D|$ 表深度。两种变化在参数一处相交，$W(1)=U_o(1)$。下一节证明
$$
       \boxed{\quad 0\le Q'_{k,l}(1)\le C m_o
               \quad\text{对每个 }k\text{ 及充分大的 }l=l(k).\quad} \tag{7}
$$
对 $l$ 的门槛可以依赖 $k$ 和所选的权，导数常数统一。不要求各代相对配分的连乘有与 $k$ 无关的正下界。

## 固定中间代的正常族

先固定 $k$。由[代理校准](../rank/calibration.md)及给定这一代墙后的独立性，$S_{k,l}$ 等于第 $k$ 代各自归一给壁读数相乘后的零场期望。各读数在 $\Omega$ 上一致有界，故 $S_{k,l}$ 在 $\Omega$ 全纯且模至多为 $C_k$。又有
$$
                           S_{k,l}(1)\ge c_k>0 .
$$
确实此时处在原校准路径上，(6) 的商正好是深度小于 $k$ 的有限多个局部相对配分的乘积，各因子至少为 $1/2$。

在 $0\le z\le2$ 上把 $U_D(zs_D)$ 各自换成相同磁荷参数的真窗，所得商记 $R_{k,l}(z)$。上部 $s_D$ 始终取自代理。由[真代理耦合 (7)](../rank/coupling.md#固定粗层)，
$$
              \sup_{0\le z\le2}|S_{k,l}(z)-R_{k,l}(z)|\to0
                                     \quad(l\to\infty).             \tag{8}
$$
每枚真窗的剂量随 $z$ 非减，合窗在原真窗以内，始终在首根前。故 $R_{k,l}$ 正且非增。具体地，商的负对数从全窗负对数中扣去了第 $k$ 代各胞的负对数，只留下跨胞的非负混合项，见[非增的配分商](../rank/polar.md#非增的配分商)。

抽任意紧开收敛子列得到解析极限 $S$，在 $(0,2)$ 非负非增，且 $S(1)\ge c_k$。故 $S$ 在 $(0,2)$ 无零，否则在一段上恒零。正常族因而给充分大 $l$ 时 $S_{k,l}$ 在 $[3/4,5/4]$ 上严格正。由 $W(1)=U_o(1)$ 先知其在首根前，因为沿根校准路径配分不消失，自零起可用 $F$ 的连续性。再沿实 $z\in[3/4,5/4]$ 由 (6) 配分不消失，同样处在首根前。

取一个绝对小盘 $|z-1|<\delta$，使它含于 $\Omega$ 且实径在上述区间内。上半盘中 $W(z)$ 的有效剂量虚部严格正。由多变量 Lee–Yang，分母无零且 $\Im Q_{k,l}(z)\ge0$。后者可照[远端正实部](../../20261211-conformal-locality/choice/magnetic/odd.md#远端磁响应的正实部)逐站使用。具体地，将全部物理场取为 $-iW(z)$，其实部在有效站为正，故远站磁化实部非负。翻号后远站磁化恰为 $-i$ 乘对应的正弦商，除以正的远端二点和 $U$ 后取极限即得。非有效站先加正实场再取极限。有限支撑站表在乘积上半面中配分无零按有限图耗尽和 Hurwitz 传递，取纯虚正剂量时配分严格正，排除恒零极限。

实径上 $Q_{k,l}>0$，下半盘用共轭。由开映射，或 $Q_{k,l}$ 恒正，或整个盘的像避开非正实半轴。于是 $\sqrt{Q_{k,l}(z)/m_o}$ 映入右半面，中心值一。Schwarz 引理给 $\left|Q'_{k,l}(1)\right|\le4m_o/\delta$。非负性由正参数站表非减及磁荷的非负混合系数，得 (7)。正常族只用于固定 $k$ 下的无零性，最后的导数常数来自共同小盘。

## 两条链式法则

固定上述 $k$ 和权，取使 (7) 有效的 $l>k$。在基点 $(s_D)_{|D|=k}$ 定义
$$
      Y_D=s_D\partial_{y_D}
            J\left(\sum_{|B|=k}U_B(y_B)\right)\Big|_{y_B=s_B}.
$$
此处全窗在首根前，代理在实参数上逐站非减，故磁荷的混合系数非负给每枚 $Y_D\ge0$。由 (6)、(7) 和第一种校准变化，
$$
     \sum_{|D|=k}Y_D=Q_{k,l}'(1)\le C m_o,\qquad
     \sum_{|D|=k}Y_D\frac{s_D'}{s_D}=m_o .                         \tag{9}
$$
对第二式逐项用 (5) 和 (3)，再用第一式并除以 $m_o>0$，得到
$$
                            1\le C(1+C h)^{-c/C}.
$$
因 $h$ 任意大且右侧常数统一，得矛盾，证明 (1)。

## 用于有效磁荷门槛

保留[穿源树稿](general.md#结论)的共同场族、同窗三次一致严格差、首根前磁荷序、终端控制 (1) 及其它几何和上游条件。则其 (3) 可去掉额外的强分枝假设。具体地，有一枚与窗和 $\kappa$ 无关的 $c>0$ 使
$$
 \boxed{\quad
    d(P)\le c\quad\Longrightarrow\quad
       F_Z(af)<1,\qquad J_Z(au)<\Theta J_W(bu)
                  \quad(0<u\le f).
 \quad}                                                            \tag{10}
$$
同样，在[分离团稿](packet.md#结论)中，条件 (1) 可直接放宽为 $d_p\le c$，保留其 (2) 的整团子表结论。

若任一断言失效，[穿源树稿末段](general.md#强分枝的反向必要现象)或[分离团的反向选择](peak.md#结论)给一列共同重标度后的大侧场、窗和极限概率 $\nu$。取归一场的收敛子列，保留各正二幂半径的极限二点根。于是 $E=\operatorname{supp}\nu$ 满足本页同时发散条件，$\nu(Q_r(x))\le C/g(r)$ 先在二幂半径成立，再由滑动幂推广。违反 (1)。这里没有推出[强分枝稿 (1)](repulsion.md#尚需的上盖)中两枚孤立盒的大磁荷上界，也没有控制 $d(P)$ 本身较大的窗。
