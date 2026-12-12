# 单磁读数的转动余项在联合型中消失

用[正交分解 (1)–(4)](projection.md)、c4-05 的[平方标定 (1)、(8)](../../../20261211-ising-c4-05/energy/square.md)、[平移交换 (6)](../../../20261211-ising-c4-05/energy/second.md)、c4-07 的[真磁强入口 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/entrance.md)、[分离磁端 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/shell/bridge.md)及 c4-03 的[双端标定 (2)](../../../20261211-ising-c4-03-even-channel/plane/chain.md)等候选输入。

设 $X_h(\phi)=\int \phi(x) X(x,h)d^2x$，$\phi$ 为紧支光滑面窗，$m_h(\phi)=E[X_h(\phi)\mid\xi]$，$B_h[\phi]=D m_h(\phi)$。采用真面 $M=M^H$、一次标记 $M_1$ 及联合闭型 $\mathfrak h$。对任一坐标 $i=1,2$，
$$
 \boxed{\quad
 W_h(y)=y_i B_h[\phi]\!(y)-B_h[x_i\phi]\!(y)
                      \longrightarrow0\quad\text{于 }\mathscr V .
           \quad}                                                        \tag{1}
$$
特别有
$$
 \boxed{\quad
       E\iint |y-z|^2 |c_{X_h(\phi)}(y,z)|^2 M(dy)M(dz)
                            \longrightarrow0 .\quad}                   \tag{2}
$$
这里 $c$ 由正高度壳代表计算。固定 $h>0$ 时，面窗和其高度导数的预测均可用有界壳代表，所需高度余量可依赖 $h$。本结论不要求 $B_h[\phi]$ 自身在联合空间有界。

## 二次范数和一次高度导数

设 $g(h)$ 为距离 $h$ 的二点平方根，$g(h)\lesssim h^{-\beta}$ 于小高度，$\beta<3/4$。按平方标定的六次尾及[正高度点壳](../../../20261211-conformal-locality/local/point.md)，在单点能量范数 $\|\cdot\|_y$ 中，
$$
       \|D u_{\partial_h^j X(x,h)}\|_y
           \le C h^{-j}g(h)h^{3/2}(h+|x-y|)^{-3},\qquad j=0,1 .
$$
确实以 $h$ 为长度单位时点壳及其一阶导数分别付 $C g(h)$ 和 $C g(h)/h$，单位尺度的能量密度有一致六次尾，换回去再乘 $h^{-3}$。正高度固定时可在同一壳上取导数，沿紧高度段有一致的可积上盖。

对紧支窗与 $y_i-x_i$ 积分，用 Minkowski，在 $y$ 处于固定紧集时所需的绝对积分至多 $C(1+|\log h|)$，远处至多 $C(1+|y|)^{-2}$。因此
$$
       \|W_h\|_{\mathscr H}+h\|W_h'\|_{\mathscr H}
                      \le C h^{3/2-\beta}(1+|\log h|),             \tag{3}
$$
其中 $\mathscr H=L^2(\mu)$。特别 $\langle W_h,W_h'\rangle\to0$。

## 联合型的三项

写 $u=m_h(\phi)$、$u_i=m_h(x_i\phi)$、$B_i=L_{y_i}$。按[正交分解 (3)](projection.md)，
$$
 \begin{split}
    \mathfrak h(W_h,W_h)
       &=-\langle W_h,W_h'\rangle
          +\langle u,\partial_i u_i\rangle+J_i(h),\\
    J_i(h)&=E\iint (y_i-z_i)^2 k(y,z)
                            B_h[\phi]\!(y) B_h[\phi]\!(z) M(dy)M(dz).
 \end{split}                                                            \tag{4}
$$
这里 $\partial_i$ 按移动读数支撑取实导数。展开左边，并用 $K D u_i=D A u_i$；扣去 $-\langle W_h,W_h'\rangle$ 后，跳项以外正好剩 $\langle Au,B_i u_i\rangle-\langle B_i u,A u_i\rangle$。由刚体平移交换式即为所写导数。令 $G(r)=g(r)^2$，由真实面二点对称性及水平分部积分，
$$
    \lim_{h\downarrow0}\langle u,\partial_i u_i\rangle
       =\frac12\iint \phi(x)\phi(z)(x_i-z_i)^2
                 \frac{G'(|x-z|)}{|x-z|}\,d^2x\,d^2z .               \tag{5}
$$
具体核在正高度用距离 $\sqrt{|x-z|^2+4h^2}$，对称化后近对角由 $C|x-z|^{-2\beta}$ 支配。

## 跳项的极限

先将 $J_i(h)$ 的两个标记位置限于分离紧片，允许连续紧支权。在各片上 $B_h[\phi] M$ 按强入口稿 (1) 趋于 $\phi M_1$，且以非负光滑窗上盖 $|\phi|$ 给总变差的一致二次上盖。$k$ 在分离片上有确定上盖和一致连续模，先用固定网格近似可传两份乘积的期望。由[双端标定 (2)](../../../20261211-ising-c4-03-even-channel/plane/chain.md)，离对角有
$$
       E[k(y,z)M_1(dy)M_1(dz)]
             =-\frac{G'(|y-z|)}{2|y-z|}\,d^2y\,d^2z .               \tag{6}
$$
以下给所需的近对角和远尾一致性。只需取支配 $|\phi|$ 的一枚固定非负光滑窗，仍记 $\phi$。因 $B_h$ 对正窗非负，允许扩大区域及分割原磁窗。

对尺度 $r$、中心 $o$，记 $H_r^o$ 为在 $o$ 正上方高度 $2r$ 的小正磁平均，按 $g(r)$ 归一。记 $B_r^o=b_{H_r^o}$，$M_r^o=(B_r^o)^2 M$。在 $o$ 附近半宽固定倍 $r$ 的片 $Q$，按单梯度换单位，$\|M_r^o(Q)\|_2\le C/r$。下面有
$$
   \left\|\int_Q B_r^o B_h[\phi],dM\right\|_2
            \le C r^{\gamma-1},\qquad
     0<r\le1,\quad 0<h\le1,\quad \gamma=\min(p,2-\beta)>1.         \tag{7}
$$
只对 $o$ 有界使用。分三种情况证明。

* $h\le r$，且原磁窗只取 $|x-o|\le C_1 r$。用 $r$ 为长度单位，改用 $H_r^o$ 为参考。左边的标记积分正是混合测度 $M^{H_r^o,X_h(\phi)}$ 的局部质量。尺度换元付 $r^{-1}$，面窗付 $r^2 g(r)$。余下是在单位片上、相对高度 $h/r\le1$ 的强入口总量，二次范数有统一常数。可用一枚固定正光滑窗覆盖换元后的支撑，使用[强入口稿 (1)、(3) 后的近端矩界](../../../20261211-ising-c4-07-radial-comparison/shell/entrance.md)；当高度有正下界时直接用局部质量高矩。故此项至多 $C r g(r)$。
* 原磁窗在距 $o$ 约 $s\gg\max(r,h)$ 的二幂档。给定底面，在两端各用互隔半盒侧顶壁作预测。位于 $x$ 高度 $h$ 的正磁点振幅至多 $C g(h)(h/s)^p$，用点壳及严格自由壁臂，见[原格平方 (5)](../../../20261211-ising-c4-05/second.md)。位于 $y\in Q$ 的近壁测试 $A_l^y$，其振幅至多 $C\Gamma_\xi(A_l^y,H_r^o)(r/s)^p$，用[两段乘法](../../../20261211-ising-c4-03-even-channel/mark.md)先切到 $r$，再用 $r$ 至 $s$ 的壁臂。给出两壁后独立，除以 $\Gamma_\xi(A_l^y,H_r^o)$ 并送 $l\downarrow0$，按原磁点面积积分即得该档
$$
             |B_h[\phi_{s}]\!(y)|/B_r^o(y)
                       \le C s^2g(h)(h/s)^p(r/s)^p .
$$
    以上两端上盖可先用清洁小正窗在原格证明，再用正距壳代表传到点。因 $2p>2$，对 $s$ 求和后至多 $C r^{2-\beta}$ 当 $h\le r$，以及 $C h^{2-\beta}(r/h)^p$ 当 $h>r$。乘 $M_r^o(Q)$ 的二次上盖得所需费用。
* $r<h$，原磁窗在 $|x-o|\le C_1 h$ 内。将测试端从 $r$ 接至高度 $h$，用同样的第一侧振幅界，另一端只用点磁化上盖。故两梯度之比至多 $C h^2 g(h)(r/h)^p$。$r,h$ 固定倍可比时也可直接用清洁 Harnack。该项也给 (7)。

在固定紧集内，$|y-z|\asymp r$ 的点对可用 $O(r^{-2})$ 枚上述 $Q$ 覆盖。对每对用当地参考，$k(y,z)/(B_r^o(y)B_r^o(z))$ 正是新参考的核，在该档由单位尺度分离上盖至多常数。因此将 (7) 平方，乘位置差平方并求所有片，得到本档 $J_i(h)$ 的绝对费用至多 $C r^{2\gamma-2}$，可和。

最后核对无穷远。以原点为中心的半径 $R\gg1$ 二幂环上，写 $B_R^0$ 为上述当地参考梯度。对整份固定磁窗按第二种情形的远端估计，测试端直接取 $r$ 为 $R$ 的固定小倍，得
$$
               B_h[\phi]/B_R^0\le C g(h)(h/R)^p\le C R^{-p} .       \tag{8}
$$
若两个位置都在此环或固定倍相邻环，用 $H_R^0$ 换参考和单位。$|y-z|^2$ 带 $R^2$，两份当地质量带 $R^{-2}$，核换到单位尺度无量纲。由[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)在单位紧区的近对角可积性及 (8)，本档至多 $C R^{-2p}$。

若两档为 $1\le S\ll R$，最内固定球并入 $S=1$，则
$$
           k(y,z)/(B_S^0(y)B_R^0(z))\le C(S/R)^p .
$$
具体是两小窗给定真面后的协方差，分别除以各自对 $H_S^0,H_R^0$ 的协方差。两端以 $cS,cR$ 的半盒振幅上盖，再在靠内一端从 $S$ 至 $R$ 多取一次壁臂，见[全平面尾稿的两端分解](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。由 (7) 或 (8)，$S$ 档 $\int B_S^0 B_h[\phi]dM$ 的二次范数至多 $C/S$，$R$ 档上相应至多 $C R^{-1-p}$。故两档费用至多 $C (S/R)^{p-1} R^{-p}$，可双重求和。

由此可撤去全部截断，(6) 给 $J_i(h)$ 的极限正是 (5) 的相反数。应用 (3)–(4) 得 (1)。$d W_h(y,z)=(y_i-z_i)c_{X_h(\phi)}(y,z)$，由闭型的反对称差平方与散度平方分解即得 (2)。

## 含义

(2) 表明[投影稿 (7)](projection.md)所需消去的量，在真实单磁读数上有无条件的零极限。这里不能把真实单磁换成任意依赖高度的有界壳读数，尤其没有控制逆质量多项式序列的壳代表。原始面磁窗本身的法向型域也未由 (1) 断言。
