# 在标记点消失的仿射速度

采用[刚体通量 (8)](../../../20261211-conformal-locality/choice/comparison/flux.md)、[相对梯度与分部 (3)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[双点核 (1)–(4)](../../../20261211-ising-c4-05/energy/kernel.md)、[投影 (1)–(3)](projection.md)、[正磁窗比较 (4)–(5)](rate.md)、[小片质量 (1)–(3)](density.md)及各自候选输入。$H$ 为固定正磁参考窗，$M=M^H$，$\mu=\pi(d\xi)M(dy)$，$M_y=M(dy)$。本页 $u=u_F$ 先取有界正高度紧支读数的预测，$b=D u=b_F$，$c=c_F$ 为对称的条件三点核。$k$ 为标记跳核。取严格自由壁幂 $1<p<3/2$。

## 结论

令 $d=|y-z|$，$R>0$，$\psi_R(d)=\min(1,d^2/R^2)$。对任意 $0<\delta<1/10$，
$$
 \boxed{\begin{split}
   E\iint \psi_R(d) k(y,z)|b_y b_z| M_y M_z
        &\le C\delta^{2p-2} E\iint \psi_R(d)|c(y,z)|^2 M_y M_z\\
        &\qquad + C\delta^{2p-3}R^{-1}\|b\|_{L^2(\mu)}^2 .
 \end{split}}                                                       \tag{1}
$$
常数一致于实际切线、$R$、$F$ 和 $\delta$。这使两端的一阶跳误差可吸收到**同一位置分辨率**的三点平方，余下为一次逆长度。区别于[单尺度凹平均](rate.md)中的总型上盖，本式保留了三点核所在的位置和尺度。

具体地，设 $\chi_j$ 为任意有限或可数列实有界 Lipschitz 位置权，满足
$$
   \sum_j\chi_j(y)^2=1,\qquad
   c_0\psi_R(d)\le\sum_j|\chi_j(y)-\chi_j(z)|^2\le C_0\psi_R(d).
$$
在 $L_f=D^* f D$ 的记号下，有
$$
 \boxed{\quad
    \sum_j\|L_{\chi_j}u\|_2^2
       +c_1 E\iint \psi_R(d)|c(y,z)|^2 M_y M_z
             \le \|A u\|_2^2+C_1 R^{-1}\|D u\|^2 .
        \quad}                                                      \tag{2}
$$
$c_1,C_1$ 只另依赖两项几何常数。可取 $R$ 网格上非负紧支光滑平方分割，并在每格与 $\cos(y_a/R),\sin(y_a/R)$ 作张量积，$a=1,2$，令所得向量长度为一；需要时将相位速度再同乘一枚小的固定常数，使两支撑可交时的相位差不绕整圈。也可在 (2) 对参数改用积分，例如对中心 Gaussian 频率的正弦、余弦取期望。

## 一点消失的分部

设 $J$ 为正高度光滑非负磁窗，$a=D u_J$。令 $g_y(z)=\lambda(y)\cdot(z-y)$，$\lambda$ 有界可测。对 $0\le h\le1$ 的紧支确定权，
$$
 \begin{split}
 E\int h(y)b_y^2 u_J L_{g_y}u_J\,M_y
   =E\iint h(y)g_y(z)\big[a_z^2 b_y^2
                    +2u_J a_z b_y c(y,z)\big] M_y M_z .
 \end{split}                                                        \tag{3}
$$
先取实读数。对复读数左侧和首个平方取模方，最后把 $b_y c$ 换成 $\Re(\overline b_y c)$。左侧的 $L_{g_y}$ 按固定 $y$ 作用，其位置权为 $z\mapsto g_y(z)$。由于是仿射权，$L_{g_y}u_J$ 是刚体转动的光滑窗导数预测，在有界 $y$ 集内一致有界。

对分离的紧支位置权，(3) 来自[标记分部 (3)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)和
$$
                 D_z b_y=c(y,z)-b_y c_H(y,z).
$$
可把 $v_y=b_y^2$ 用在该分部公式。由[联合入域](domain.md)，$b$ 有界且在联合型域，取有界光滑平方断延，先在代数上计算再按闭性传递。分离处微分的识别也可在该稿给出的显式逼近上使用。取测试的面系数为 $u_J$，其微分是 $a$，参考项 $2c_H b_y^2$ 正好消掉。任意有界可测的 $y$ 位置权可由有界逼近和分离处可积性传递。紧片之外的 $z$ 截断由[通量远环 (4)](flux.md)、$M$ 的二次矩及[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)传递。具体地，$y$ 限于紧片时，$E[M_y M_z]$ 在 $|z|\asymp S\gg1$ 的总量为 $O(S^{2-4p})$，由该尾部稿末节的单位格二次界。故首项可带一次远权，第二项按 Cauchy 用 $E[c^2 M_y M_z]$ 的远环上盖 $O(S^{-4})$ 即可。

需要排除 $z=y$ 的接触项。按半宽 $l\ll1$ 的格子分割 $y$ 的紧片，在每个格中心 $o$ 以 $\eta_o(z)$ 截住半宽 $3l$ 的方片，支在半宽 $5l$，斜率 $O(l^{-1})$。在该格内
$$
                 g_y(z)=\lambda(y)\cdot(z-o)+\lambda(y)\cdot(o-y).
$$
左侧近部因此只需处理固定数目支在 $5l$ 方片、上确界 $O(l)$、斜率 $O(1)$ 的权 $f$。由[投影 (1)、(3)](projection.md)
$$
                       \|L_f u_J\|_2^2\le C_J l^3 .
$$
确实首个内积用 $a,b_{AJ}$ 有界及 $E M(Q_l)\lesssim l^2$，跳项在内部用 $E[k M_y M_z]\lesssim |y-z|^{-3}dy\,dz$，一个端在远处再用全平面尾。令 $a_0=3-2p<1$。由[质量二次矩](density.md)及小片比较，$\|M(Q_l)\|_{L^2(\pi)}\lesssim l^{2-a_0/2}$。于是左侧删去项的总上盖为 $O(l^{-2} l^{3/2} l^{2-a_0/2})=o(1)$。右侧在近对角绝对可积，因为 $E\iint_{d\le1} d^2 c^2 M_y M_z<\infty$ 且 $E M(P)^2<\infty$。故可先应用分离式再去截断，证 (3)。

同一公式还允许在 $g_y$ 中加上任意有界可测的常数项 $g_y(y)$。此时删去项所用的近部权改为上确界 $O(1)$、斜率 $O(l^{-1})$，故左侧费用为 $O(l^{1/2-a_0/2})=o(1)$。右侧在 $l\le d<2l$ 的紧集内有 $E\iint M_y M_z\lesssim l^{2-a_0}$，按近邻格的二次矩求和；同时 $E\iint |c|^2 M_y M_z\lesssim l^{-1}$，故 $E\iint |c| M_y M_z\lesssim l^{(1-a_0)/2}$ 可和。这里严格用到 $a_0<1$。本页下一节仍用无常数项的版本，以保留 $d/r$ 的近端增益。

## 逐环磁质量

取二幂 $r$，$i_r(y)$ 为 $r$ 网格中距 $y$ 最近的中心。用 $H_{r,i}$ 表在水平点 $i$ 正上方高度 $2r$、半宽 $r/10$ 的标准正磁窗，按尺度 $r$ 归一。写
$$
      a_{r,y}(z)=D u_{H_{r,i_r(y)}}(z),\qquad
      T_r=E\iint_{r\le d<2r} |b_y|^2 a_{r,y}(z)^2 M_y M_z,\qquad
      C_r=E\iint_{r\le d<2r}|c(y,z)|^2 M_y M_z .
$$
以下三条比较均不改变全局参考 $H$。在 $d\asymp r$ 时，
$$
                 k(y,z)\le C a_{r,y}(y)a_{r,y}(z).                 \tag{4}
$$
在 $d\asymp s$ 时，若 $J=H_{\delta r,x}$、$|x-y|\asymp r$，则
$$
 \begin{array}{ll}
   a_{r,y}(z)\le C\delta^p D u_J(z), & |z-x|\le C_0\delta r,\\
   D u_J(z)\le C\delta^p\min(s/r,r/s)^p a_{s,y}(z),
       & |z-x|\ge c_0\max(s,r).
 \end{array}                                                         \tag{5}
$$
首行仍取 $d\asymp r$。确实 (4) 按[双点核 (4)](../../../20261211-ising-c4-05/energy/kernel.md)在 $r$ 单位下直接比较两个低根与同一清洁窗的条件协方差，低根的参考分母在两边相同。第二组的第一式从 $\delta r$ 高度到 $r$ 高度付严格壁臂。第二式在两端各付从 $s,\delta r$ 至 $\max(s,r)$ 的严格壁臂，具体同[交线比较 (4)](axis.md)。只在固定倍率处用清洁 Harnack。最近中心换成距 $y$ 至多 $C s$ 的任一同尺度中心只改固定常数。每级使用可数枚中心即可。

由 (4)、$2|uv|\le |u|^2+|v|^2$ 和两位置交换，
$$
             E\iint_{r\le d<2r} k(y,z)|b_y b_z| M_y M_z
                              \le C T_r.                            \tag{6}
$$
这里分拆为 $|b_y|a_{r,y}(z)$ 与 $|b_z|a_{r,y}(y)$。先验有 $\sum_r\psi_R(r)(T_r+C_r)<\infty$，暂时允许常数依赖 $F,R$。$C_r$ 用全平面尾。对 $T_r$，按 $i_r(y)$ 分组，每格扩大固定倍的 $M^{H_{r,i}}$ 质量二次范数 $O(r^{-1})$，由尺度换元和质量矩。若 $r\ge1$，$M$ 在这些格上的二次范数之和一致有界，按单位格上盖求和即可。若 $r\le1$，每格有 $C r^{2-a_0/2}(1+|i|)^{-4p}$ 的二次范数上盖，这里 $i$ 是物理位置；用单位高度的邻近参考在该格上先换元，远处再用[双端比较 (5)](rate.md)取平方。对 $i$ 求和为 $O(r^{-a_0/2})$。$b$ 有界，即得先验可和性。

## 对远处小磁窗分部

先把 $y$ 分成半宽 $r/100$ 的小格，各格选定固定的 $O(\delta^{-2})$ 枚中心 $x$，使该格所有 $y$ 的 $r\le d<2r$ 环可由相应的 $\delta r$ 片覆盖，且 $r/2\le |x-y|\le3r$。对每枚取
$$
         J=H_{\delta r,x},\quad a=D u_J,\quad
         g_y(z)=\frac{(x-y)\cdot(z-y)}{|x-y|^2}.
$$
按[刚体通量 (8)](../../../20261211-conformal-locality/choice/comparison/flux.md)，
$$
                      \|u_J\|_\infty\le C,\qquad
               \|L_{g_y} u_J\|_\infty\le C/(\delta r).              \tag{7}
$$
确实该权为绕 $y$ 处直线的法向速度，窗内的速度为 $O(1)$，对光滑窗微分多付 $(\delta r)^{-1}$；清洁磁平均的壳预测按尺度单位一致有界。$g_y\ge1/2$ 于 $|z-x|<r/4$，在整个 $s\le d<2s$ 上有 $|g_y|\le C s/r$。

在 (3) 取 $h$ 为该小格示性。保留 $|z-x|<r/4$ 上的正项 $g_y|b_y|^2 a_z^2$，该区内的交叉项用固定小倍该正项及 $C |c|^2$ 支付，且此区 $s\asymp r$。外部有 $|z-x|\ge c\max(s,r)$。由 (5)，该区的负项及交叉项的绝对值被
$$
             C\,\omega(s/r)\left[\delta^{2p}|b_y|^2 a_{s,y}(z)^2
                                                +|c(y,z)|^2\right]
$$
上盖，其中
$$
             \omega(t)=\begin{cases}t^{1+p},&t\le1,\\
                                       t^{1-p},&t>1.
                         \end{cases}
$$
对交叉项只需用 $|g_y| a_z\le C\delta^p\omega(s/r) a_{s,y}(z)$，再用二次不等式。$\omega$ 在两端都留有严格余量。

将上述估计乘 $C\delta^{2p}$，按 (5) 首行将每枚 $\delta r$ 片贡献改回大窗质量；出现 $r/4$ 边缘时可缩小覆盖片，仍只用 $O(\delta^{-2})$ 枚。对各片及 $y$ 的各格求和，(3)、(7) 给
$$
        T_r\le C\delta^{2p-3}r^{-1}\|b\|^2
          + C\delta^{2p-2}\sum_s\omega(s/r)
                                      (\delta^{2p} T_s+C_s).         \tag{8}
$$
取足够小的 $\delta$ 即可。因 $1+p>2$ 且 $1-p<0$，有
$$
              \sum_r\psi_R(r)\omega(s/r)\le C\psi_R(s).
$$
对 (8) 求和并吸收 $T$ 项，再用 (6) 得 (1)。对其余固定范围的 $\delta$ 增大常数。以上只对确定的格子分部，未把依赖随机面记录的中心拿来作测试。

## 位置分割

在[投影 (1)、(3)](projection.md)取 $f=\chi_j$ 再相加。若分割无限，首个内积之和按 $|b b_{AF}|$ 和 $\sum_j\chi_j^2=1$ 绝对可积。跳项用 (1)，三点平方非负。由此有
$$
 \sum_j\|L_{\chi_j}u\|_2^2
       +\tfrac12 E\iint \sum_j|\chi_j(y)-\chi_j(z)|^2 |c(y,z)|^2 M_y M_z
 =\|Au\|_2^2+
       E\iint \sum_j|\chi_j(y)-\chi_j(z)|^2 k(y,z)
                         \Re(\overline b_y b_z) M_y M_z .
$$
在 (1) 中选 $\delta$ 使 $C C_0\delta^{2p-2}< c_0/4$ 即证 (2)。对 $u\in\operatorname{Dom} A$，用预测算子核逼近。由 (2) 对差的估计，$c$ 在 $\psi_R M M$ 的平方空间有强极限，与各 $R$ 相容；由[相对算子界 (3)](rate.md)每一 $L_{\chi_j}$ 的极限也已识别。用 Fatou 传递 (1) 即可。此处没有要求每个标记点的无权二次导数平方有限。

等式还给一个选择。令 $B=\|Du\|^2$，$Y=\|Au\|_2^2$，将 (2) 用在固定形状的标准分割，则 (1) 中取 $\delta$ 为 $(1+R Y/B)^{-1}$ 的小固定倍，得
$$
  E\iint \psi_R(d)k(y,z)|b_y b_z|M_yM_z
              \le C\left[R^{-(2p-2)}Y^{3-2p} B^{2p-2}+R^{-1}B\right].
$$
这里 $B=0$ 时左边为零。与[凹平均 (2)](rate.md)相较，真梯度上允许取到由严格壁幂给出的端点 $2p-2$。
