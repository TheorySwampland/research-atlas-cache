# 一圈内读出普通磁臂和镜奇磁臂的差

ising-max-04（t180），Lacia。题定原格、站镜 $\Pi$ 及两份独立自旋如[同表恒等式 (2)–(3)](dual.md)。本稿在零源自由态计算。用下列同题候选输入，未独立复核其上游。

* t16v 的[全尺度幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)、[普通磁投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[热投影 (1)–(2)](../../20261211-tangent-uniqueness/thermal/rank.md)、[热准乘 (2)](../../20261211-tangent-uniqueness/thermal/product.md)、[两端热幂 (1)](../../20261211-tangent-uniqueness/thermal/wedge.md)和[热系数 (4)](../../20261211-tangent-uniqueness/thermal/charge.md)均用 `176765b9`。
* [孤立远磁腿 (1)](../../20261211-tangent-uniqueness/thermal/far-leg.md)用 `d342bc05`，[镜奇投影 (1)–(2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)和[镜内热键的符号](../../20261211-tangent-uniqueness/defect/thermal-slope.md#一枚带符号的镜面对耦合)用 `8ae28ad0`。下述论证只用格点的热插入比较，不要求任何极限二点是纯幂。

## 两个远端泛函

半径和距离可取最大范数。写 $q_r=G(0,r e_1)=g_r^2$，$P(u,r)$ 是热传递尺度，$L$ 为归一热泛函，$L(\varepsilon_z)=1$，$\varepsilon_z=\sigma_z\sigma_{z+e_1}$。为避免混淆，普通及镜奇磁泛函另记为 $\ell_S,\ell_T$。单层近腿取
$$
 H_S=\tfrac12(\sigma_{e_3}+\sigma_{-e_3}),\qquad
 H_T=\tfrac12(\sigma_{e_3}-\sigma_{-e_3}).
$$
远站取 $N e_3$，以 $E[H_i\sigma_{N e_3}]$ 为分母，$N\to\infty$，得到 $\ell_i$，$i=S,T$。分别用于镜偶、镜奇且翻号奇的读数，$\ell_i(H_i)=1$。对第一副本的域标 $D_x=\sigma_x\sigma_{\theta x}$ 的局部函数 $F$，写
$$
      \mathsf E_i F=\ell_i(H_i F),\qquad \Delta_i F=\mathsf E_iF-EF .
$$
若有第二副本，它只按原律平均。$\mathsf E_i$ 在域标上的确是正概率，给定域标后，远站只保留同种磁分量，剩下是同域两点的铁磁期望。对镜内热键仍用同一记号。设 $m_S(r)=g_r,\ m_T(r)=g_r/r$。上述磁投影给
$$
 \|E[H_i\mid B_{r}^{\circ\,c}]\|_\infty\le C m_i(r),\qquad
       |\ell_i(F)|\le C E|F|/m_i(r)\quad(\operatorname{supp}F\subset B_r).
                                                                    \tag{1}
$$
第二式对各自奇偶扇区使用。条件记号指给定该处全部自旋。因而若 $F$ 只读半径 $r$ 的固定比例环，$\mathsf E_i$ 可由该环内外一对壳上的有界权同时实现。把 $H_i$ 向外传至小壳，把远端按 (1) 向内传至大壳，两上盖相乘为常数。下文只取固定倍数，且壳和全部观测点间留固定倍的缓冲。

## 结论

对每个充分大的整数 $r$，有只读两副本域标之差 $J_x=D^0_x-D^1_x$ 的实二次多项式 $Y_r$（包含常数）。支撑及其镜像都在 $r/2<|x|<2r$。对各固定 $p<\infty$ 有 $E|Y_r|^p\le C_p$，而且
$$
             \boxed{\quad \mathsf E_S Y_r\ge c_0,\qquad
                               \mathsf E_T Y_r\le -c_0 .\quad}      \tag{2}
$$
$c_0>0$ 一致。$Y_r$ 对交换两副本不变，在每个副本中分别翻号及镜反射也不变。特别无需看哪个副本载有指定的臂。常数可以依赖 $r$ 上的确定性均值，读数只作用于同一张表。

## 近对的热系数

固定小数 $\eta>0$，再取 $\delta>0$ 充分小于 $\eta$。置 $a=r e_1\in\Pi$。取 $x,y$ 高度约 $\eta r$，分别在 $a+\lfloor\eta r\rfloor e_3$ 及其沿 $e_2$ 平移 $\lfloor\delta r\rfloor$ 后的半宽 $\delta r/10$ 盒内，$u=|x-y|\asymp\delta r$。写 $h=\lfloor\eta r\rfloor$。先证
$$
 \begin{aligned}
    \Delta_S D_xD_y-\Delta_T D_xD_y
       &\ge c\,q_u^2 P(u,r)-C q_h^2,\\
           |\Delta_i D_x|+|\Delta_iD_y| &\le C q_h .
 \end{aligned}                                                       \tag{3}
$$
这里 $\Delta_i D_xD_y$ 表示 $\Delta_i(D_xD_y)$。常数可在上述次序选择 $\eta,\delta$ 前固定。

确实，先有
$$
             \Delta_S\varepsilon_a\ge c P(1,r),\qquad
             \Delta_T\varepsilon_a\le0 .                           \tag{4}
$$
前者对 $H_S$ 两站分别用孤立远磁腿 (1) 和准乘 (2)。后者可在有限盒给定镜面折叠的域标。$H_T$ 与远 $T$ 腿的条件乘积均值随反号域增加而增加，镜上热键均值随之减少，符号在两域独立，由域标的正关联可得。之后自由耗尽、远腿送至无穷，分母严格正。

令 $C_{xy}=\sigma_x\sigma_y-G(x,y)$。对上述环外壳权有一致式
$$
 \Delta_i C_{xy}= L(\sigma_x\sigma_y)\Delta_i\varepsilon_a
                     +O\big(q_u P(u,r)(\eta^\gamma+\delta^\gamma)\big),
        \qquad L(\sigma_x\sigma_y)\asymp q_u/P(1,u).               \tag{5}
$$
给出归一化的细节。用两枚半宽 $c u$ 的分离壳分别替换两点，壳代表的乘积上盖 $Cq_u$，其均值及热泛函不变，因为远测试均在壳外。热投影 (1) 以 $x$ 为中心给 (5) 中用 $\varepsilon_x$ 替代 $\varepsilon_a$ 的版本，误差 $C q_u P(u,r)\delta^\gamma$。为移回 $a$，先把 $\varepsilon_x-\varepsilon_a$ 投到以 $a$ 为中心的半径 $C_1 h$ 的壳上。热投影 (2) 给上确界 $C P(1,h)$。其均值和热系数均为零，再向半径 $c r$ 的外部投影，代价至多 $C P(1,h)P(h,r)\eta^\gamma$。乘上 $L(\sigma_x\sigma_y)$，用准乘即得 (5)。这些步骤用 (1) 使内外壳权乘积有常数上盖。镜像对同样成立。

将 $D_xD_y$ 写成
$$
       (G(x,y)+C_{xy})(G(x,y)+C_{\theta x,\theta y}) .
$$
常数项消去。单个中心化项用 (4)–(5)，先固定 $\eta$ 使误差相对主项充分小，再固定 $\delta$。对两个中心化项的乘积，各自投到半径为 $h/4$ 的不交壳，条件独立，单项上盖 $C q_u P(u,h)\le C q_h$，由热幂上界。无论原均值还是带磁标的均值，都至多 $C q_h^2$。同样对 $D_x,D_y$ 的组成点先用半宽 $c h$ 的分离壳，得 (3) 的第二行。至此 (3) 成立。

## 同一份二次读数

取 $J_xJ_y$，主项是第一份场的 $D_xD_y$，第二份的同侧两点期望在两种臂下相消。交叉项的差由 (3) 及 $E D_x=O(q_h)$ 付 $O(q_h^2)$。由热幂下界、磁下衰减指数 $\alpha>1/2$，
$$
    \frac{q_u^2P(u,r)}{q_r^2}
       \ \ge\ c\frac{q_u}{q_r}(u/r)^{1-\gamma}
       \ \ge\ c'(r/u)^{2\alpha-1+\gamma}.
$$
故在 $\eta$ 固定以后可将 $\delta$ 选到使 $\mathsf E_S(J_xJ_y)-\mathsf E_T(J_xJ_y)\ge c q_r^2$。此后两个比例均固定。对上段的两盒取全部 $x,y$ 的平均，除以 $q_r^2$，得 $Y_r^0$。减去 $(\mathsf E_S Y_r^0+\mathsf E_T Y_r^0)/2$ 定义 $Y_r$。

最后验证矩界。单盒域标平均除 $q_r$ 有一致各固定阶矩。对偶次矩用磁 Wick 上盖，每个坐标带两条腿，位置是 $x,\theta x$。不同侧的二点除 $q_r$ 有常数上盖，同侧至多 $C(r/(1+|x-x'|))^{2\beta}$，$\beta<3/4$。配对给每一坐标度二的圈，含重边或自环。跨面自环有界，其余核在归一盒计数上有一致 Hilbert–Schmidt 范数，因 $4\beta<3$。逐圈 Cauchy 即得矩界。两个盒平均的积用 Hölder，再用 (1) 的双壳表示控制确定性中心，证毕。这里保留了三维盒平均，单在一个高度作面平均不能从上述幂得到同一平方估计。
