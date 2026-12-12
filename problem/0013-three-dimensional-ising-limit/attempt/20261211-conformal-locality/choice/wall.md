# 用一条自由表面键的总响应读取整场

固定临界最近邻零场自由态。仍写 $H=\{x_3\ge0\}$、$P=\{x_3=0\}$，$\varepsilon_i=\sigma_i\sigma_{i+e_1}$，$q_R=g_R^2=G_{\mathbb Z^3}(0,\lfloor R\rfloor e_1)$。对任一实光滑紧支平面窗 $f$，取
$$
        Y_{R,h}(f)=\frac1{R^2g_R}
                  \sum_{z\in\mathbb Z^2} f(z/R)\,\sigma_{(z,h)} .
$$
不要求 $R$ 为整数。定义
$$
        B_R(f)=\sum_{h\ge0}\sum_{i\in P}
                 \operatorname{Cov}_H(\varepsilon_i,e^{Y_{R,h}(f)}).
$$
本页给出以下原格读数公式，$c_\partial$ 为[整层标定](front.md)的正常数，
$$
   \boxed{\quad
     E_{\mathbb Z^3} e^{Y_{R,0}(f)}-1
                   =c_\partial B_R(f)+O_f(R^{-\eta_1}) .
       \quad}                                                        \tag{1}
$$
$\eta_1>0$，两个求和绝对收敛。这里没有先令格距趋零再让外壁远离。第一项可换为完整磁矩母函数，余项对固定窗有限维线性组合上的紧致复参数同样成立。特别地，这一组自由壁响应的全序列选择足够决定三维全部磁矩，并非只决定二点。

## 低高度的磁二阶矩

对 $a=1+h$、同高度两点 $x,y$、$d=1+|x-y|_\infty$，记
$$
           D_a(d)=
                \begin{cases}
                 q_d,&d\le a,\\
                 q_a(a/d)^{2+2\kappa},& d>a .
                \end{cases}
$$
则 $G_H(x,y)\le C D_a(d)$。远距时将各点先投影到半径 $c a$ 的小盒边界，条件期望至多 $C g_a$，然后传到距点为小固定倍 $d$ 的贴壁分隔面，由[严格贴壁臂](../surface/arm.md)至多再付 $C(a/d)^{1+\kappa}$。两处大盒内条件独立。$a$ 有界的情形第一步直接用一。近距用全格二点。特别有
$$
       \sum_{y:\ y_3=h} D_a(1+|x-y|_\infty)\le C a^2 q_a,
       \qquad
       E_H Y_{R,h}(|f|)^2
              \le C_f (a/R)^{2-2\gamma}\quad(a\le R).              \tag{2}
$$
所有高度都有常数上盖，由全格平面二点可积性。磁矩和指数矩均由 Wick 控制。

## 单键的平面和

有
$$
       \sum_{i\in P}\operatorname{Cov}_H(\varepsilon_i,\sigma_x\sigma_y)
                           \le C a^{-1}D_a(d).                        \tag{3}
$$
证明如下。令 $b$ 为从 $i$ 到 $x,y$ 两点的较小距离加一，故 $b\ge a$。若 $b$ 至少为 $d$ 的小固定倍，先把中心化的 $\varepsilon_i$ 投影到半径 $b/8$ 处，绝对值至多 $C b^{-3}$，用[三次上盖](../surface/third.md)。若 $d\gg a$，将 $x,y$ 分别投影到半径为 $d$ 小固定倍的两张分离半盒面，投影积至多 $C D_a(d)$，与键的缓冲亦分开。若 $d\lesssim a$，则改在两点周围各取半宽 $c d$ 的完整小盒，一阶投影积至多 $C q_d$。有界距离用平凡界，重合的协方差为零。

若 $b\ll d$，设 $x$ 更近。仍先将键和 $x$ 各投影到宽 $c b$ 的分开缓冲，积的上确界至多 $C b^{-3}g_a(a/b)^{1+\kappa}$。两小端的联合函数翻号奇，再推到宽 $c'd$ 的半盒，多得 $C(b/d)^{1+\kappa}$。另一端 $y$ 直接推到相同量级的分离半盒。故两种情形单项都至多 $C b^{-3}D_a(d)$。当 $b$ 为有界常数且键与 $x$ 相交时，先把两项作为一枚有界奇函数即可。每一二幂范围的 $i$ 有 $O(b^2)$ 个，GKS 给非负性，求和证 (3)。

由 (2)、(3)，当 $H_0=\lfloor R^{1-\delta}\rfloor$，$0<\delta<1$，
$$
 \begin{aligned}
   \sum_{0\le h<H_0}\sum_i
             \operatorname{Cov}_H(\varepsilon_i,Y_{R,h}(|f|)^2)
          &\le C_f\sum_{a\le H_0}\frac{a q_a}{R^2 q_R}\\
          &\le C_f R^{-\delta(2-2\gamma)}.                          \tag{4}
 \end{aligned}
$$
这里的严格表面幂确保平面行和中不丢大倍径项。

## 短高度中的全部磁阶

先对 $|i|_\infty\le R^3$ 估计。采用[双域实簇](../../20261211-tangent-uniqueness/box/sector.md)的两份独立自旋，记同一窗的两份线性量为 $Y,Y'$。令 $p,q$ 跑遍 $D,E$ 的实簇，给定无号记录后各取独立公平符号，$\sigma$ 在各簇取本簇符号。$M_p$ 为以 $|f|$ 计算的该簇归一磁质量，$M_q$ 同样。只有键两端分属两域时 $\varepsilon_i(\sigma)-\varepsilon_i(\tau)$ 非零，这时为两倍对应符号乘积。因而
$$
 \begin{aligned}
   \operatorname{Cov}_H(\varepsilon_i,Y_{R,h}(|f|)^2)
     &= 4 E L_i ,\\
   |\operatorname{Cov}_H(\varepsilon_i,e^{Y_{R,h}(f)})|
     &\le 2 E[L_i V],\\
 L_i&={\bf1}_{\text{键两端异域}} M_{p(i)}M_{q(i)},\qquad
 V=\prod_{p,q}^{\rm all}\cosh M .
 \end{aligned}                                                      \tag{5}
$$
末项表示所有簇各贡献一次 $\cosh$，无磁质量的因子为一。式 (5) 由 $E[(\varepsilon_i(\sigma)-\varepsilon_i(\tau))F(\sigma)]$ 对簇符号积分即得。核对常数时，平方展开在两个不同簇上有两种顺序，且键差本身还有系数二。对于复窗，逐项取绝对值，以 $|\sinh z|\le |z|\cosh |z|$ 估计即可。

由 Jensen 和 (2)，$E V^p\le E\exp(pY_{R,h}(|f|))\le C_{p,f}$ 对每个固定 $p$ 一致。$L=\sum_{|i|\le R^3}L_i$ 逐份记录至多 $C_f R^{6+2\gamma}$。因此 Hölder 给
$$
        E[L V]\le C_{p,f} R^{(6+2\gamma)/p}(E L)^{1-1/p}.
$$
再对 $h<H_0$ 用同样的求和 Hölder，按 (4) 先固定 $\delta$，再取足够大 $p$，得到严格负幂上盖。对 $|i|>R^3$ 的尾直接用三次混合界，单层 $O_f(R^{-3})$。这样 (4) 对指数的绝对协方差和亦有某个严格负幂。

## 逐层移动

[整层标定 (7)](front.md)用于 $A=e^{Y_{R,h}(f)}$，$h\ge H_0$。每个底层删图中的绝对一阶矩由全格 Wick 一致上盖。把删去整层的图平移一格就有
$$
  E_H e^{Y_{R,h}(f)}- E_H e^{Y_{R,h-1}(f)}
       = c_\partial\sum_i\operatorname{Cov}_H(\varepsilon_i,e^{Y_{R,h}(f)})
                                                  +\mathrm{err}_h .
$$
在 $H_0\le h\le R$，$\sum_i d_i^{-j}\le C_f R^2 h^{-j}$，$j\ge3$；在 $h\ge R$，上盖为 $C_f h^{2-j}$。于是
$$
        \sum_{h\ge H_0} |\mathrm{err}_h|
            \le C_f\big(R^2 H_0^{-2-\eta}
                      +R^4 H_0^{-5}+R^{-\eta}+R^{-1}\big).
$$
取 $0<\delta<\min(\eta/(2+\eta),1/5)$ 即为严格负幂。按 (2) 与翻号对称，起始端期望为 $1+O_f(R^{-\delta(2-2\gamma)})$。末端为全格期望，由半空间自由耗尽。对非负窗各项非负，故两重和收敛。对一般实窗和复窗，在指数展开中每一项取绝对值，由 GKS 以非负包络的级数支付，得到绝对收敛与 (1)。以上可统一用于有限维紧参数族，取复微分也给全部磁阶。
