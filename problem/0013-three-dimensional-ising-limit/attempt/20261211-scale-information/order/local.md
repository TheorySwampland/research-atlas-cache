# 弱竖键下的内向双臂

ising-04，Lacia。原格是 [#13](../../../problem.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以下引入同格双层作为辅助模型，不改动题定的原态。使用 t16v 的 [双端严格幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[分区 (1)–(4)](../../20261211-tangent-uniqueness/box/sector.md)、[薄簇 (2)](../../20261211-tangent-uniqueness/box/thin.md)、[有号边界下竖键的指数矩 (4)](../../20261211-tangent-uniqueness/harnack/antisymmetric.md) 及所引上游，均按候选结论。步骤与 [单层内向两臂 (3)–(4)](../../20261211-tangent-uniqueness/thermal/product.md) 的内向切分相近。这里允许小盒有正竖键，且在待测内端不指定物理层。

## 图与量

取两层相同的格网，各层在所涉盒内完整，水平一词指层内的全部三维最近邻键。站为 $u=(x,\ell)$，$x\in\mathbb Z^3$，物理层 $\ell\in\{1,2\}$。以 $B_s(z)$ 表空间最大范数盒，$\mathcal B_s(z)$ 表两层上的并。每站的两层副本之间可有竖键，其指数系数在 $[0,\lambda]$。外部可接任意有限零场铁磁图。单层临界原格上记
$$
        q_s=G(se_1),\quad g_s=\sqrt{q_s},\quad
        v_s=s^3g_s,\quad u_s=s^3q_s,\quad
        c(s/L)^\beta\le g_L/g_s\le C(s/L)^\alpha,\qquad
                 1/2<\alpha\le\beta<3/4 .
$$
$s,L$ 在幂界中为 $1\le s\le L$。半径用整数，必要时取整，$q_0=g_0=1$。取固定大整数 $K$，例如 $K=256$。下文只在 $\mathcal B_{2Ks}(z)$ 内用完整假设，且
$$
                              b=\lambda u_s\le1 .
$$
记 $Q(a,c)=\langle\sigma_a\sigma_c\rangle$ 为当前整图二点。取该图两份独立自旋 $\sigma,\tau$，每份都有两层。设
$$
     S=(\sigma-\tau)/2,\qquad T=(\sigma+\tau)/2,\qquad
     D=\{S\ne0\},\qquad E=\{T\ne0\}.
$$
在 $D,E$ 两诱导图按双倍边权分别取零场 FK 实键。按 [四源分离 (4)](../../20261211-tangent-uniqueness/thermal/hit.md)，任取四站有
$$
 \begin{aligned}
  F(i,j;a,c)
     &=4\Pr(i\xleftrightarrow{D} a,\ j\xleftrightarrow{E} c)
       =4\langle S_i T_j S_a T_c\rangle,\\
  F(i,j;a,c)+F(i,j;c,a)
     &=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_a\sigma_c),\\
  F(i,j;a,c)-F(i,j;c,a)&=Q(i,a)Q(j,c)-Q(i,c)Q(j,a).
 \end{aligned}                                                       \tag{1}
$$
固定 $i,j$ 在 $\mathcal B_{2Ks}(z)$ 外。写
$$
     w_z(l)=\Pr(i\xleftrightarrow{D}\mathcal B_l(z),\
                        j\xleftrightarrow{E}\mathcal B_l(z)).
$$
每条路读到首次碰盒即止，$w_z(l)$ 的事件只读 $\mathcal B_l$ 的内边界及外部。特别，$w_z(l)$ 随 $l$ 增大非减。设 $U=\mathcal B_{8s}(z)$，$F^0,w^0$ 是把 $\mathcal B_{32s}(z)$ 全部竖键置零后的量。结果如下。

* 对 $a,c\in U$，有 $F(i,j;a,c)\le Cq_s w_z(Ks)$，删竖键的模型也满足相应上盖。$w^0_z(Ks)$ 与 $w_z(Ks)$ 的比在两个正常数之间，同时为零也允许。
* 对任意固定 $\eta>0$，存在 $b_\eta,c_\eta>0$，$s$ 充分大时有
  $$
   w_z(s)\ge\eta w_z(Ks),\qquad b\le b_\eta
   \quad\Longrightarrow\quad
      \sum_{a,c\in U} F^0(i,j;a,c)
                       \ge c_\eta v_s^2 w_z(Ks).                   \tag{2}
  $$
两臂不骤降的条件会在 [径向论证](positive.md) 通过多档平均选取，未对任意一档作此假设。

## 条件上盖与局部改权

给定 $\mathcal B_{Ks}$ 开内区以外的分区与外外实键，不给簇符号。对 $a,c\in U$ 的两个单站出臂，按 $D$ 增、$E$ 减的分区与实键正关联，联合率不超过两单臂率之积。每个单臂率至多 $C g_s$。确实，在以该站为中心的两层 $s$ 盒外，把外端都改为该域并接线，只会增加该域的连接率。让该外端符号取正，单臂率等于一份物理双层盒在全正边界下的磁化。将格距看成 $1/s$，用单位 $\sigma/g_s$，作用剂量至多 $b$，该磁化上盖为 $C g_s$，见 [钉面稿 (3)–(4)](../wall.md#条件均值)。此处固定尺寸盒足够，两层都取相同的活动半宽，外部边界可向内移固定比例以适应取整。对两臂的必要外事件保留 $w_z(Ks)$ 即得第一项的 $F$ 上盖。若内盒外另有记录，先在固定外记录下同时用正关联和两项单臂边界比较，最后混合。

给出同一区域外两份完整自旋，还可给定外外实键。相对于内部完全无竖键的条件自旋律，每份副本的倾斜系数为 $h_x\in[0,\lambda]$，只读其物理两层。由 [有号边界指数矩 (4)](../../20261211-tangent-uniqueness/harnack/antisymmetric.md#任意有号边界下的小盒倾斜)，
$$
    Z_h=\sum h_x \sigma_{x,1}\sigma_{x,2},\qquad
     \|Z_h-E_0 Z_h\|_{L^p(0)}\le C_{K,p} b,\qquad
     E_0 e^{v(Z_h-E_0Z_h)}\le e^{C_K v^2 b^2}.                      \tag{3}
$$
下标零是保持实际自旋边界、内部无竖键的条件律。$p$ 取任意固定有限次数，$v$ 实数。因先扣除条件均值，倾斜后的密度在原条件律的各有限次平均有一致上界。若 $h$ 只在 $\mathcal B_{32s}$ 有支撑，内部的单层条件均值绝对值至多 $C_K g_s$，由全正臂上盖。因此这时 $|E_0 Z_h|\le C_K b$，(3) 可给**未中心化**的 $Z_h$ 一次到任意固定次的 $O_p(b)$ 界。将 (3) 换到保留外圈竖键的条件律下，仅需提高中间次数，所有界仍一致。

特别把删去的竖键补回，每份副本的全图归一密度为 $Z$，则在给定上述外自旋和外外键后
$$
          \|Z-1\|_{L^p({\rm hole}\mid{\rm out})}\le C_{K,p} b,
          \qquad c_K\le E_{\rm hole}[Z\mid{\rm out}]\le C_K .      \tag{4}
$$
这里 $\mathrm{hole}$ 表只删内盒竖键的模型，归一常数用全图值。用 $|e^x-1|\le |x|e^{|x|}$ 与 (3) 的条件估计和 Jensen 即得。两份副本的密度乘积也满足同样结论。$w_z(Ks)$ 只用外部资料，故所称可比性成立。
## 穿越中用到竖键的费用

在 $\mathcal B_{4s}$ 内考察 $D$ 簇由内面 $\partial\mathcal B_s$ 到外面 $\partial\mathcal B_{4s}$ 的穿越，允许使用竖键。取 $B_{16s}$ 内各层的水平簇，将穿越路径用到的每个水平段换成所属的整枚水平簇。若有重复，去掉中间环段。结果或为一枚水平簇碰到两面，或有一列互异的水平簇，第一枚碰内面，最后一枚碰外面，相邻簇由一条位于 $\mathcal B_{4s}$ 的竖实键相接。给定前节的外记录，存在上述长度至少一键的简单簇链的概率至多
$$
                              C b^{1/2}                            \tag{5}
$$
对 $b$ 小于绝对常数成立。$E$ 域相同。用扩大盒内的水平簇是为了在揭簇后保留整圈余量。若簇链退化，退化的大簇仍在原双层整图的该次穿越簇中。

先用 (3) 的二次密度和 Cauchy 去掉内部全部竖键对自旋的倾斜。水平实键的条件规则不变。竖实键在给出副本自旋后即可按逐键独立的规则产生，打开概率至多 $1-e^{-4\lambda}\le4\lambda$，故可改用独立的概率 $4\lambda$ 预选边作上盖。内层 $\mathcal B_{16s}$ 自旋在给定实际自旋边界的无竖键律下，相对两层各自较大有限自由盒的密度一致有界，由 [任意图样比较 (3) 后的有限分片](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比) 得到。故只需对这份水平参考律作 $O(b)$ 的概率估计。

写 $a_1(x)=g_{1\vee\operatorname{dist}(x,\partial B_s)}$，$a_4(x)=g_{1\vee\operatorname{dist}(x,\partial B_{4s})}$，均用最大范数。对使用 $k\ge1$ 条竖键的简单簇链，其在空间上的竖键位置依次记为 $x_1,\ldots,x_k$。给第一层的选择后，层次交替。对固定位置，要求互异的水平簇依次实现这些连接的概率至多
$$
        C^{k+1} a_1(x_1) a_4(x_k)
                  \prod_{l<k} q_{1\vee|x_l-x_{l+1}|_\infty}.        \tag{6}
$$
确实，逐次给出当前水平簇在 $B_{16s}$ 里的全部站及内部实键。每枚已揭簇的闭出边只给其它 $D$ 站单体惩罚，见 [删簇说明](../../20261211-tangent-uniqueness/box/sector.md#碰到外面的上盖)。对从所读站到远面的要求，用删簇后的单臂上界。对连接两站的要求，用相距与两点距离固定小倍的两枚单臂上界，先给出其中一枚小盒外的分区与外外实键再在另一枚小盒使用。各估计盒皆在已读路径域内部，所需界与已删簇一致。不必指定簇的符号。若当前所需端点已被揭走，互异簇链事件不成立。

在 $B_{4s}$ 上有
$$
 \sum a_j(x)\le C s^3g_s,\quad
 \sum a_1(x)a_4(x)\le C s^3q_s,\quad
 \sup_{z'\in B_{4s}}\sum_x q_{1\vee|x-z'|_\infty}a_j(x)\le C u_sg_s .
$$
第二式用两面间距，最后一式用任意半宽 $l\le8s$ 的小盒上 $\sum a_j\lesssim l^3g_l$，再对 $l$ 取二幂环带，$3\beta<3$。故对 $k=1$ 用第二式，对 $k\ge2$ 从一端先用末式，再用 $q$ 的行和 $O(u_s)$ 和另一端的第一式。筛出的 $k$ 条竖键各不相同，独立预选概率为 $(4\lambda)^k$。总费用至多 $\sum_{k\ge1}(C\lambda u_s)^k\le C'b$，得到 (5)。

## 抽出两枚内标再撤竖键

若上段有水平大簇碰到两面，沿其内部从内面到外面的路径，取第一次碰外面前的部分。它只走 $B_{4s}$，在 $B_{8s}$ 中的所属水平簇也碰到两面。只要它的质量小于 $\delta v_s$，必有一枚 $B_{3s}$ 内的局部水平簇从 $B_s$ 到 $\partial B_{2s}$，质量也小于该值。按 [薄簇 (2)](../../20261211-tangent-uniqueness/box/thin.md) 及 (5) 前面使用的同一密度换回，条件概率至多 $C e^{-c\delta^{-a}}$。这些费用可对两色两层相加。若先固定足够小的 $\delta$，再取足够小的 $b$，在保留外事件 $w_z(Ks)$ 后丢失至多 $\eta w_z(Ks)/2$ 的概率。由 (2) 的前件，余下事件中两根的完整实簇在 $U$ 的站数都至少 $\delta v_s$。按 (1) 对 $a,c$ 求和，即有
$$
          \sum_{a,c\in U} F(i,j;a,c)\ge c_\eta v_s^2 w_z(Ks).
$$

最后用双副本向无竖键洞重写。左边的自旋读数为
$$
          4 S_i T_j \left(\sum_{a\in U}S_a\right)
                     \left(\sum_{c\in U}T_c\right).
$$
两份图在 $\mathcal B_{32s}$ 以外相同，密度增量只读这枚洞。给出外分区与外外实键，外面所有未接到 $\partial\mathcal B_{Ks}$ 的外实簇的符号可各自翻转。故将此读数乘两份归一密度之积减一后，若外事件不成立，均值为零。两根在不同域，不会靠同一个外簇抵消。留下外事件后，给定全部外自旋与外外实键，两份内和的四次范数均至多 $C v_s$。在无竖键时，这是由实际自旋边界下的局部相对密度比较和自由盒二点、Wick 上盖得到的，任意更高固定阶数同理。换回外圈竖键用 (3)。于是由 (4) 及 Hölder，撤键使上式的均值改变至多 $C b v_s^2 w_z^0(Ks)$。再缩小 $b_\eta$，即得 (2)。
