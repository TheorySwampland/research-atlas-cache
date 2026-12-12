# 增添强源后三标权的变化

在[平面速度稿](motion.md)的条件下，记 $P_{xyu}(f)$ 为 10 端[三标权 (1)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)的同一份分解。记
$$
  D=\operatorname{diam}(x,y,u),\quad
  V_A(p)=\iint K(\operatorname{diam}(p,y,u))A(y)A(u)\,dy\,du ,
  \qquad s_f=DQ(f).
$$
最后一个导数按面积密度理解。$A,B$ 为非负有界紧支面密度，$f=A+B$。只要求 $s_f\ge\delta>0$ 在 $A$ 几乎处处成立。两份源不要求互离，$B$ 也不需要满足反向的阈值条件。下文常数可依赖 $\delta$。

## 结论

取 $0<c\le1$，
$$
 \boxed{\quad
  \iiint A(x) A(y) A(u)
        \big[P_{xyu}(c A)-P_{xyu}(c f)\big]\,dx\,dy\,du
                    \le C_\delta Q(B).
        \quad}                                                       \tag{1}
$$
被积量非负。因另有[法向标上盖](../../../20261211-ising-c4-10-replica-coupling/tilt/marginal.md)和[第三标上盖 (8)](motion.md#两枚弱端点见到的强源)，在 $c=1$ 时，从 $A$ 换到 $A+B$ 引起的三标正测度的总变差至多为 $C_\delta Q(B)$。特别是几何速度的差也有此上盖乘速度的 Lipschitz 常数。该结论使用 $A$ 上的导数下盖。未证去掉此条件的总变差上盖。

## 按标记分值

以 $a_p(R)=\int_{B(p,R)} A$，$b_p(R)=Q(B\mathbf1_{B(p,R)})$ 记球内质量和磁荷。定义
$$
  U_B(p)=\sum_{R}K(R)b_p(R)^2,\qquad
  W_{A,B}(p)=\sum_R K(R)a_p(R)b_p(R),
                  \quad R\in 2^{\mathbb Z}.
$$
对每份固定的 $A,B$，不需导数下盖，证明
$$
  0\le P_{xyu}(A)-P_{xyu}(f)
       \le C K(D) \sum_{p\in\{x,y,u\}}
                              [U_B(p)+W_{A,B}(p)].                 \tag{2}
$$
将 $A,B$ 同乘 $c\le1$ 仍可保留右端，因两种量均非减。

先在格上保留固定高度和固定远端。略去 $x,y,u$，写 $P(h)=\int\Phi(h)\,d\omega$，各正权与源无关。每个 $\Phi$ 是少数个删图衰减因子的乘积
$$
        \Phi(h)=\exp\left(-\sum_\nu c_\nu
                      A_{G_\nu,D_\nu}(s_\nu h)\right).
$$
此处 $c_\nu,s_\nu$ 与 (1) 中的缩放无关。按[补图式 (3)](monotone.md#两次使用删图式)，
$$
   -\partial_i \Phi(h)=\sum_j h_j L_{ij}(h),\qquad
       L_{ij}(h)\ge0 .
$$
每个 $L_{ij}$ 都是同类删图指数乘积的正混合，按 $h$ 各坐标非增，沿 $h=\sqrt t g$ 对 $t$ 完全单调。并且对全图 $G$，
$$
        \sum_j h_j L_{ij}(h)
                    \le C m_i^G(h) .                              \tag{3}
$$
这是因每一份压差导数至多为强图磁化，$s_\nu\le1$，所有子图的磁化均由完整原图磁化上盖。这里使用格站坐标，若包括场单位，则磁化也按同一站坐标归一。

沿 $t A$ 与 $t A+B$ 从 $0$ 至 $1$ 对 $t$ 积分。因 $L_{ij}(t A+B)\le L_{ij}(t A)$，含 $t A_j$ 的差项非正，留下
$$
  \Phi(A)-\Phi(A+B)
       \le 1-\Phi(B)+\int_0^1\sum_{i,j} A_i B_j L_{ij}(t A+B)\,dt .
                                                                    \tag{4}
$$
首项对 $\omega$ 积分正是 10 端[三标损失 (2)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md#三标权)所估计的量，故付给 (2) 的 $U_B$。

## 混合项的近远两类

对 (4) 第二项，把 $B_j$ 按离 $j$ 最近的标记 $p\in\{x,y,u\}$ 分配，等距时固定选择。再按 $R\le |j-p|<2R$ 分组，$R$ 为二幂。记一份为 $V$，有 $Q(V)\le b_p(2R)$，且 $V$ 离所有标记至少 $R$。为简明，下文已写成取极限后的空间坐标。

先处理远离 $V$ 的各项。对 $|i-p|\ge 8R$，先指定 $i$ 所在层 $l\le |i-p|<2l$，将 $8R\le l$ 的 $V$ **合并**为一份 $V'$，支在 $B(p,l/4)$。由 $L$ 的非增性将背景降到 $V'$，再用 (3)，该组对内积分的贡献至多
$$
   C \int_{l\le |i-p|<2l} A_i m_i^G(V')\,di
               \le C' K(l) a_p(2l)b_p(l/4).
$$
末式由[环带磁化 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marked.md#环带中实际磁荷的和)，因距离都与 $l$ 可比。不能直接把各个小层的磁荷相加后以合并后的磁荷上盖。若 $|i-p|<8R$ 但 $i$ 离任一标记小于 $R/4$，则因 $V$ 离全部标记至少 $R$，仍有分离，贡献至多 $C K(R) a_p(8R)b_p(2R)$。以上两份估计乘上 $\omega$ 的总质量 $P(0)\le C K(D)$，按层求和付给 $W_{A,B}$。二幂球半径统一放大固定倍不影响上盖，由滑动幂及换下标即可。

余下的 $i$ 对应 $A$ 中一份 $U$，支在 $B(p,8R)$，离所有标记至少 $R/4$。$U,V$ 可以接触。令
$$
        F(t)=\int\sum_{i,j} U_i V_j L_{ij}(tU+V)\,d\omega .
$$
它非负非增，所估混合项先由 $\int_0^1 F(t)\,dt$ 上盖。对 $0<\epsilon\le1$ 有
$$
 \begin{aligned}
      \int_0^1 F(t)\,dt
       &\le \epsilon^{-1}\int_0^\epsilon F(t)\,dt\\
       &\le \epsilon^{-1}[P(V)-P(V+\epsilon U)]\\
       &\le C\epsilon^{-1} K(D)K(R)
                                     [Q(V)+\epsilon |U|]^2 .
 \end{aligned}                                                       \tag{5}
$$
第二行把遗漏的 $tU_j$ 非负项加回。末步用 $P(V)\le P(0)$ 和同一三标损失，因 $V+\epsilon U$ 离三标至少 $R/4$，各标的环带和由从该尺度起的几何级数控制。取 $\epsilon=\min(1,Q(V)/|U|)$，零质量情形直接丢掉。于是 (5) 至多
$$
             C K(D)K(R)
                 [b_p(2R)^2+a_p(8R)b_p(2R)] .
$$
按层、按标记求和得到 (2)。

上述论证可按[三标稿的极限顺序](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md#极限顺序)理解为测度比较。先限制三标互离并用有限个固定二幂层，在标记紧集上分小片。各片内先以代表点决定距离分组，保持固定倍的缓冲，远离组所用的磁化可按非负密度积分。近组的 $\epsilon$ 只依赖固定片上选定的两份源，在格极限前指定。然后令片径趋零。对极内层可先把 $A,B$ 在三个小圆盘内同时撤去，因有界紧支和完整图二点的局部可积，源和势的积分乘积趋零，故所有 $\Phi$ 的改变量一致趋零。再按非负和增加层数。所有近碰撞可由 $P(0)$ 和面内二点可积处理。这些步骤只用有限多个背景的共同测度比较。

## 用一份磁荷分配积分

恢复 $A$ 上的导数下盖。按[平面速度稿 (4)–(5)、(9)](motion.md)，
$$
     \sup_p V_A(p)\le C_\delta,\qquad
       b_p(R)\le C_\delta\mu(B(p,LR))\quad(A\text{ 几乎处处}),
                 \qquad \mu=B\int_0^1 s_{tB}\,dt .
$$
同一证明将 $1/2$ 换成 $\delta$ 即可。$|\mu|=Q(B)$，任意集合 $I$ 有 $\mu(I)\le Q(B_I)$。因而
$$
                        E_3(\mu)\le C Q(B).                       \tag{6}
$$
这是[容量对偶 (2)–(3)](../../../20261211-scale-rigidity/capacity/dual.md#从任意子集回到三次能量)的软源版。对半开二幂方盒，置 $w_I=K(\operatorname{side} I)$，
$$
          Y=\sum_I w_I\mu(I)^2\mathbf1_I,\qquad
          E=\int Y\,d\mu=\sum_I w_I\mu(I)^3\asymp E_3(\mu).
$$
比较用同稿的相邻盒法，在平面上仍成立。因 $\mu\le B$，有 $E<\infty$。对每个 $S=\{Y>t\}$，按[实源容量](../../../20261211-ising-c4-10-replica-coupling/tilt/envelope.md)取 $\nu\le B_S$ 使 $|\nu|\ge c Q(B_S)\ge c\mu(S)$，$E_3(\nu)\le C|\nu|$。若 $\mu(S)>0$，则
$$
       t|\nu|\le\int Y\,d\nu
           \le E^{2/3}\left(\sum_I w_I\nu(I)^3\right)^{1/3}
           \le CE^{2/3}|\nu|^{1/3}.
$$
故 $\mu(Y>t)\le CE t^{-3/2}$。在充分大的固定阈值 $t_0$ 以上积分并吸收，得到 $E\le2t_0 |\mu|$，即 (6)。这里若只将全部盒的 $\mu(I)$ 换成 $Q(B_I)$ 后作父子磁荷差的望远镜，所得通常只有 $C|B|$，不足以完成此步。

最后按二幂层的几何求和，
$$
 \begin{aligned}
      \int A(p) W_{A,B}(p)\,dp
          &\le C_\delta\int V_A\,d\mu\le C'_\delta Q(B),\\
      \int A(p) U_B(p)\,dp
          &\le C_\delta\int\!\iint K(\operatorname{diam}(p,y,u))
                            A(p)\,dp\,d\mu(y)\,d\mu(u) .
 \end{aligned}
$$
对末式，将核按以 $y$ 为中心的二幂球展开。内层两枚质量为 $a_y(R)$ 和 $\mu(B(y,R))$。用 $2ab\le a^2+b^2$ 再按层求和，结果至多 $C_\delta[\int V_A\,d\mu+E_3(\mu)]\le C'_\delta Q(B)$。把 (2) 乘三份 $A$ 积分，每个标记的另两份积分至多为 $\sup V_A$，证明 (1)。

## 强度平方下的完全单调余项

记
$$
 D(t)=\iiint A(x) A(y) A(u)
       [P_{xyu}(\sqrt t A)-P_{xyu}(\sqrt t f)]\,dx\,dy\,du .
$$
已有 $0\le D(t)\le C_\delta Q(B)$ 对 $0<t\le1$。此外 $D(t)/t$ 完全单调。确实对每一份删图指数，有
$$
     \frac{\Phi(\sqrt t A)-\Phi(\sqrt t f)}{t}
        =\int_0^1\sum_{i,j}B_i(A_j+sB_j)
                           L_{ij}(\sqrt t(A+sB))\,ds .
$$
右端沿正实 $t$ 完全单调。有限图上先对正权积分，再沿正有理 $t$ 同时抽取极限，有限差分符号保留。此处若三标分解未唯一指定，可对上述所有几何项一起取子列。正实紧区间内，完全单调函数及各固定阶导数由稍小正参数的函数值上盖，故收敛可提升为局部光滑收敛。$D(t)$ 本身无需完全单调。
