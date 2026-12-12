# 旋量圆盘的真实磁测试

Lacia。题定三维最近邻单位耦合、精确临界、零场无限自由态。取[存留 (1)–(3)](survival.md)、[标量纤维 (1)–(5)](scalar.md)、[单磁质量 (1)](../light/scalar.md)、t16y [传播 (1)–(5)][tube]、[光锥系数 (1)–(6)][charge]的候选输入。沿用逆权 $\tau$，$d=1/2+\delta$，$\delta_+=\beta-1/2<1/4$，$B=\sup_j B_j$。$P_\lambda$ 是共同上谱 $P$ 的低谱，$p$ 是 $P_1$ 中**先积分**的全部系数代表的闭张成投影，$p_Q$ 是相应单轴投影。本文由 03 [旋量多项式][axis]的对偶构造测试。只对这一页和[频格稿](packet.md)把第一根动量坐标取反，故 $p_1=b-a,\ p_2=k$，$4ab=M^2+k^2$，$Q=b(Y^2+\Lambda^2)$。

## 提升

写 $D_r=\{x\in\mathbb R^2:|x|<r\}$。取 $G\in C_c^\infty(D_r)$，$G(-x)=G(x)$。令
$$
    \widehat G(\xi)=\frac1\pi\int e^{-2i x\cdot\xi}G(x)\,d^2x,\qquad
     \xi=(u,v),\qquad (b,a,k)=(u^2,v^2,2uv)
                          \quad\text{在零质量锥上}.
$$
这是平面上的酉 Fourier 规范。写 $s=|x|^2$，$G=\sum_m g_m(s)e^{2im\arg x}$，$m$ 遍历整数。定义真实单磁波 $V(G)$，其在每份切线上的单磁振幅为
$$
 \boxed{\quad
   \sum_{m\in\mathbb Z}
     \left(\frac{p_1+i\operatorname{sgn}(m)p_2}{E}\right)^{|m|}
     (-1)^m\int_0^\infty J_{2|m|}(2\sqrt{sE})g_m(s)\,ds .
          \quad}                                                     \tag{1}
$$
$E=a+b$，零行前因子为一。则
$$
 \boxed{\begin{aligned}
   V(G)&\in P_{r^2}\mathcal L,\qquad
   \|V(G)\|\le C\|G\|_{H^{2\delta_+}(\mathbb R^2)},\\
   (-1)^j(j+m)!(j-m)!\,c_{j,m}(V(G))
       &=\int_0^\infty s^j g_m(s)\,ds\quad(j\ge |m|).
 \end{aligned}}                                                      \tag{2}
$$
在取反的角约定下读系数。称右侧给出的全部系数为 $\widehat G$ 的锥上系数，因在 $M=0$ 时 (1) 就是 $\widehat G(u,v)$。系数配对也等于用 $d^2x/\pi$ 把 $G$ 与 $x_+^{j+m} x_-^{j-m}$ 做二次配对，$x_\pm=x_1\pm i x_2$。

证明。径向 Fourier 展开给 $\widehat G$ 的 $2m$ 行为 (1) 中的有号积分。对固定 $m$，该积分看作 $\sqrt E$ 的偶整函数，支配指数型不超过 $2r$，实轴 Schwartz，在零点有至少 $2|m|$ 阶零。因此除以 $E^{|m|}$ 后仍有同样的型和实轴性质。以这份偶窗先造[纯时间磁波](scalar.md#消去中心标签)，再作 $|m|$ 次物理动量乘法，按[传播 (4)][tube]不增加上端。光锥上的公式是 $p_1+ip_2=(u+iv)^2$，取 Bessel 级数系数即得 (2)。质量 $M>0$ 时前因子模至多一。按单磁质量公式对普通角求平方和，用 $\rho_X([0,E])\le C(1+E)^{2\delta_+}$ 即得范数上盖和角截断的收敛。每个固定系数在该带连续，故可用全角。

此外 $V(G)$ 及其纵推进的一阶导数都在每个 $(1+E)^k$ 的图内，图范数由有限阶测试半范数控制。在适配轴上纵推进是 $b\partial_b$，固定 $M,k$。它作用于 $E,p_1,p_2$ 的变化量模不超过 $E$，故前因子导数的代价至多 $2|m|$，后因子只需一次 $E\partial_E$。逐壳光滑和这些二次上盖给实际强导数。允许 $G$ 支在同一内紧集内变化。

## 单轴下盖

当 $r<1$ 记 $T G=p V(G)$。以 $\mathcal F_1 G(u,z)=\pi^{-1/2}\int e^{-2i u x_1}G(x_1,z)\,dx_1$ 表第一坐标的酉变换，有
$$
 \boxed{\quad
   \|T G\|^2\ \ge\ \|p_Q V(G)\|^2
        =\frac{2}{B}\int_\mathbb R\int_{-1}^1
           \frac{|u|^{2\delta}}{(1-z^2)^\delta}
                       |\mathcal F_1 G(u,z)|^2\,dz\,du .
       \quad}                                                       \tag{3}
$$
约定 $1/\infty=0$。首项不等式因 $p_Q$ 消去 $P_1$ 中全部零系数的部分。若 $B$ 有限，[标量 (2)、(4)](scalar.md)中的泛函作用在 (1) 上给 $\widehat G(\sqrt b,k/(2\sqrt b))$。可先做有限角，此时整展开在各动量紧段一致；无限角用 (2) 的范数收敛及普通 Schwartz 收敛。对 $k$ 换到 $Y$ 后，得到
$$
      \sqrt{2b}\ \mathcal F_1G(\sqrt b,\sqrt b Y).
$$
按标量稿的一维投影，模平方除以 $B(1/b-Y^2)^\delta$，以 $db\,dY/b$ 积分。取 $u=\sqrt b,z=\sqrt bY$，再以同时翻号把 $u>0$ 换成整轴，就得 (3)。若 $B$ 无限，由标量 (1) 得 (3)。

在任一非空 $D_r$，$B<\infty$ 时 $T$ 对 $H^\delta$ 范数不可能紧。确实固定非零实偶内窗 $G$，取 $L^{-\delta}\cos(2Lx_1)G$，其在 $H^\delta$ 弱趋零，(3) 右侧有严格正极限。反向及临界阶连续性见[频格稿](packet.md)。

## 真实的平移平均

若 $G$ 支撑在 $D_r$，$r+|t|<1$，$e$ 是旋量平面的单位方向，$b_e$ 为在锥上等于 $(e\cdot\xi)^2$ 的光向平移频率，则
$$
     T\left(\frac{G(\cdot-te)+G(\cdot+te)}2\right)
                         =p\cos(2t\sqrt{b_e})V(G).                  \tag{4}
$$
用[有限传播 (2)][tube]得右侧投影前在 $P_1$ 内。其锥上各系数由乘 $\cos(2t e\cdot\xi)$ 得到，逐个次数只须有限 Taylor 项，见[标量稿](scalar.md#消去中心标签)。故 (2) 即证。左端取平均是因为翻号偶，单独一次非偶平移不在这份空间上。在多项式一侧，固定 $r+|t|<1$，以 $\mathfrak n_r(F)$ 表 $F$ 的有号阶乘代表截在 $P_{r^2}$ 后的范数。则
$$
 \boxed{\qquad
      \mathfrak n_r\!\left(\tfrac12(F(x+te)+F(x-te))\right)
                              \le \mathfrak n_{r+|t|}(F).
         \qquad}                                                   \tag{5}
$$
对任一 $P_{r^2}$ 波移槽，逐次锥上 Taylor 乘法把有号阶乘代表变为两向平移平均。可直接由偶次导数的二项式核对，或由 (2) 测任意内支 $G$，因变换前后均是有限系数泛函，且多项式配对被这些窗分开。最后用余弦收缩。

[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[charge]: ../../20261211-scale-rigidity/mirror/casimir.md
[axis]: ../../20261211-ising-c4-03-even-channel/jet/axis.md
