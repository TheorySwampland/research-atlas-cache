# 单腿与片内远端磁荷的统一上盖

固定实际磁切线 $X$，用[片内密度](addition.md)的 $a_D$ 和[位置矩 (1)–(3)](../screen/moment.md)的 $\nu_F,l_F$。$D$ 为有界开面矩形有限并，边沿坐标轴，记 $Q_r(x)=x+(-r,r)^2$ 为面方片。所用[平面实场比较](sheet.md)、[真面递增锥](cone.md)、t13s [片迹 (1)–(2)][piece]、t13v [有序投影 (1)][order]、t13t [点插入末式][point]及各自输入仍按候选。记
$$
 E[\xi(f)a_D]=\int f(x)q_D(x)\,dx,\qquad
 E[V(f)a_D]=\int f(x)l_{a_D}(x)\,dx .
$$
则几乎处处有
$$
             \boxed{\quad 0\le l_{a_D}(x)\le C q_D(x)\le C .\quad}  \tag{1}
$$
常数不依赖切线、区域大小、各块间距和块数。特别地，覆盖磁窗支撑时，[标量稿](scalar.md)的 $L_X(D,f)$ 有 $C\|f\|_1$ 的界。

先说明 $q_D$。对嵌套 $D\subset E$，远端先用一枚非负的远平面磁窗除以远二点。给定 $D$ 的格自旋后，$E$ 上的预测及非负面窗都是递增函数，故其条件协方差非负。对给定 $E$ 后的远窗与非负面窗同理。由[片迹 (2)][piece]得连续场的比较，再以[远端磁荷 (2)–(3)][charge]取远端极限。这里远端可在同一水平面，用格上 (2) 对固定窗中各站一致，或以窄体层趋面。故按非负光滑面窗，
$$
            0\le q_D\le q_E\le1,\qquad q_D|_D=1                    \tag{2}
$$
作为分布成立，因而有上述密度。在 $\overline D$ 外可用光滑的点插入 $E[X(x,0)a_D]$。

## 挖孔时对外部位置的双向比较

固定 $z\in\mathbb R^2,r>0$，令
$$
 D'=D\setminus\overline{Q_{r/4}(z)},\qquad
 U=D\cap Q_{3r/4}(z),\qquad U'=D'\cap Q_{3r/4}(z).
$$
则在 $x\ne y,\ |y-z|_\infty>3r/4$ 上有测度比较
$$
                   \nu_{a_D}(dx\,dy)\asymp\nu_{a_{D'}}(dx\,dy).     \tag{3}
$$
常数为绝对常数。证明的要点是先补一份**只读内区**的递增函数，使全差在各位置都递增。具体而言，在任一包含 $\overline D$ 的开方片，以下两者属于[递增闭锥 (1)](cone.md)，
$$
                    C(a_{D'}+a_U)-a_D,\qquad
                    C(a_D+a_{U'})-a_{D'}.                           \tag{4}
$$
按[位置矩 (1)](../screen/moment.md)，其测度非负，且 $a_U,a_{U'}$ 的第二位置在 $\overline{Q_{3r/4}(z)}$ 内，故 (4) 给出 (3)。

证明 (4) 时，先把 $a_D$ 等换为在同一原格上预测远处面站 $o$ 的自旋。对读区 $A$ 中的站 $i$，单站改正的增量为
$$
 \Delta_i E[\sigma_o\mid\sigma_A]
       =2\frac{\Gamma_h(i,o)}{\operatorname{Var}_h(\sigma_i)},
$$
$h$ 表给定 $A\setminus\{i\}$ 的记录，$i$ 自身未加场，方差由有限能量一致离零。$i$ 在读区外时增量为零。所有读区同时按同一组格站作交并差。以格宽换算物理长度，远端距离充分大于所有固定几何尺度。

* 若 $|i-z|_\infty\ge r/2$，$i\in D$ 与 $i\in D'$ 等价。两种记录只相差内孔，距 $i$ 介于 $|i-z|_\infty/2$ 和 $3|i-z|_\infty/2$。由[平面实场 (3)](sheet.md)，两增量逐图样可比。
* 若 $|i-z|_\infty< r/2$，对 $D$ 与 $U$，两种记录在 $i$ 旁半宽 $r/4$ 内相同，$U$ 记录支在其半宽 $2r$ 内。由[平面实场 (4)](sheet.md)，前一增量至多为后一增量的绝对常数倍。$D'$ 与 $U'$ 同理。

合并得两份差的逐站递增。对 $o$ 在固定的非负远面窗取平均并用同一远二点归一。固定几何和足够大的远端距离，先用[片迹 (2)][piece]取格极限，再取远端极限。后一极限在每个有界读区的条件预测上有一致误差，由[远端磁荷 (2)][charge]测任意一次可积读数。用递增闭锥得 (4)。

## 挖孔读数的相对导数

若有界面片 $D_1\supset D_2$ 都与 $Q_{\rho}(x)$ 不交，写 $H=a_{D_1}-a_{D_2}$，则
$$
 \left|\partial_t^2 E[X(x,t)H]\big|_{t=0}\right|
          \le C\rho^{-2}\big(q_{D_1}(x)-q_{D_2}(x)\big).            \tag{5}
$$
右端是同一增量的零阶读数。这一步只用嵌套给出的条件 FKG，未假设 $H$ 本身递增。

确实先在格上固定远处非负磁窗，令 $H_n$ 为两份格预测之差，用 $n$ 表单位长度的格数，$X_n=g_n^{-1}\sigma$。取以 $x$ 对应站 $i$ 为心半宽 $\lfloor n\rho/2\rfloor$ 的完整立方壁。以 $H_n$ 加权的壁边际总质量为零，且与任意壁递增函数配对非负，如 (2) 的证明。故由有限有序耦合，此有号测度可写为正权重的有序壁图样差之和。$H_n$ 只读壁外记录，给出壁后内区是无场完整盒。因此仿 [05 中转 (3)][relay]，将[有序投影 (1)][order]按这些权重相加。对只读内侧半宽 $\epsilon n\rho$ 盒的任意 $Z_n$，$\epsilon$ 为充分小的固定常数，有
$$
              |E[Z_n H_n]|
                \le C E|Z_n|\,\frac{E[\sigma_i H_n]}
                                         {g_{\lfloor n\rho\rfloor}} .
$$
对内盒有界连续磁柱取格极限。右端单点除以 $g_n$，可先在任意小邻域磨光，再由[有号点正则性 (6)][trace]对壁记录的一致界去磨光。其余用片迹传递和固定比二点。再取远端极限，得
$$
              |E[Z H]|\le C E|Z|\,E[X(x,0)H]/g(\rho) .
$$
$H$ 有界，故该式延拓到所述较小开内盒的任意可积读数。在该盒内取半径为固定小倍 $\rho$ 的开壳，[点插入的磁腿导数][point]给出 $X(x,0)$ 的法向二阶导数在壳上的代表，绝对值至多 $C g(\rho)/\rho^2$。用此代表作 $Z$ 得 (5)。

## 二幂求和

在每个二幂尺度 $r$ 只用可数个孔心 $z\in(r/32)\mathbb Z^2$，因此 (3) 分解到第一位置及[位置矩 (3)](../screen/moment.md)都可在共同的满测集逐点使用。对给定 $x$ 在每档取一枚 $|z_r-x|_\infty\le r/32$ 的孔心。写
$$
 D_r=D\setminus\overline{Q_{r/4}(z_r)},\qquad
 N_r=-\partial_t^2 E[X(x,t)a_{D_r}]\big|_{t=0}.
$$
孔随 $r$ 嵌套扩张，$D_{2r}\subset D_r$，且 $D_r$ 避开 $Q_{r/8}(x)$。在 $r\le|y-x|_\infty<2r$ 有 $|y-z_r|_\infty>3r/4$，由 (3) 及外点的零阶矩，
$$
 \begin{aligned}
 l_{a_D}(x)&\le C\sum_{r\in 2^{\mathbb Z}} r^2 N_r,\\
 r^2|N_r-N_{2r}|&\le C\big(q_{D_r}(x)-q_{D_{2r}}(x)\big).
 \end{aligned}
$$
第二式为 (5)。$D_r$ 在充分大的 $r$ 为空，所以每项 $N_r$ 可往大尺度望远镜求和。每个位置的差分系数总计至多 $C\sum_{j\ge0}4^{-j}$，由 (2) 和非负项换序即得 (1)。

本页只给标量的统一上界。(3) 的双向常数在每次改动后都可能损失，未取得嵌套增量的方向。

[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[point]: ../../20261211-conformal-locality/local/point.md
[relay]: ../../20261211-ising-c4-05/relay.md
