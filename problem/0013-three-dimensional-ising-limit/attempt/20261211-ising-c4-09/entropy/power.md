# 局部化的精确三次幂

Lacia，ising-09。续接[精确幂目标 (H)](../audit/handoff.md)。采用[磁荷分配 (1)](../cosine/packet.md)、[逐环损失 (1)、(6)](../cosine/increment.md)、[外势的定量估计](../packet/exterior.md)、[三标核幂模 (1)](../packet/kernel.md)及其所引输入。以下是这些条件下的候选推导，未独立重验上游。用各点的两种梯度读数作归纳，保留停止分胞里的三次抵消，不需要先统一所有点的停止时刻。

## 结论

在临界三维最近邻无限体积自由零场原格取非零、非负、有限支撑场 $h$，站表 $H$ 最小间距至少 $L\ge1$，距离取最大范数。记 $p_i=\tanh h_i$，$M=\sum p_i$，$g(s)=\sqrt{G(0,\lfloor s\rfloor e_1)}$，$Q_A=Q(h\mathbf1_A)$ 为远端磁荷，$Q=Q_H$。可把 $g$ 换为其非增上包络 $\sup_{u\ge s}g(u)$，两者由滑动幂双向可比。证明一律用该非增版本。对任意 $A\subset H$ 和 $i\in A$ 写
$$
 \begin{aligned}
    x_i(A)&=\partial_{p_i}Q_A,\qquad U_{A,i}(s)=g(s) Q_{A\cap B_s(i)},\\
    y_i(A)&=\sup_{s\ge L} U_{A,i}(s)^P x_i(A\cap B_s(i)),\qquad
    e_i(A)=\sup_{s\ge L}U_{A,i}(s).
 \end{aligned}
$$
实数 $P>0$ 预先固定。无下标集合时取 $H$。存在 $e_0>0,C<\infty$，使
$$
 \boxed{\quad
       \max_i e_i\le e_0
       \quad\Longrightarrow\quad
       Q\le C\sum_i p_i(x_i+y_i)^{1/3},\qquad
       Q^3/M^2\le C^3\sum_i p_i(x_i+y_i).
 \quad}                                                            \tag{1}
$$
第二式由 Hölder。常数可依赖 $P$ 和上游常数，与表、剂量、$L$ 无关。特别地，若 $y_i\le A_0 t^3$ 除外集质量为 $\omega$，由 $0\le x_i\le1$，有
$$
                 \sum_i p_i x_i\ge c Q^3/M^2-A_0t^3M-e_0^P\omega . \tag{2}
$$
保留 (1) 的首式也允许对例外集只付 $O(\omega)$ 的**磁荷**损失。所用上盖在原表检查一次即可，归纳时不要求子表仍服从同样的 $A_0 t^3$。

先设剂量有限，$x_i(A)>0$ 可由[有限场下界](../../20261211-ising-kac-fold/weak.md)或逐个有限场的删根表示得到。对 $i\in D\subset A$ 有
$$
         x_i(D)/x_i(A)=b_i(h\mathbf1_D)/b_i(h\mathbf1_A)\ge1,
              \qquad b_i=\partial_{h_i}Q .
$$
单站分式给 $x_i(\{i\})=1$。固定有限表的 $Q_A$ 是各 $p_i$ 上无极点的有理式，分母为正的配分比，对硬钉亦然。各 $y_i$ 可按有限多个不同的球交集取上确界。故硬钉版取左导数后由连续性得到。

## 外势输入

以下在任一非空子表 $A$ 上使用本节记号。把 $h\mathbf1_A$ 简写为 $h$，用 $U_i,e_i$ 表本表读数，$\mu=\mu_h$ 为磁荷分配，$\mu_v$ 为 $0\le v\le h$ 下的分配。令
$$
 \begin{aligned}
    T_i(r)&=\sum_{l\ge0} U_i(2^l r)^2,\qquad
      a_i(r)=\sup_{s\ge r} U_i(s),\\
    R_i(r;\nu)&=\tfrac12\sum_{\max(|i-y|,|i-z|)\ge r}
                              \rho(i,y,z)\nu(y)\nu(z).
 \end{aligned}
$$
$\rho$ 为对称三标核，直径 $D>0$ 时 $\rho\asymp g(D)^2$。中心在源外的球荷上盖由换心放大二倍得到。$e_0$ 取得充分小。以下用[定量外势](../packet/exterior.md)如下形式，$r\ge L$，$T_i(r)$ 小，$v$ 可任取。
$$
 \begin{aligned}
 \left|\frac{b_i(v\mathbf1_{B_r(i)})}{b_i(v)}-1-R_i(r;\mu_v)\right|
                         &\le C\big(T_i(r)^2+a_i(r)^\gamma\big),\\
 \frac{b_i(w\mathbf1_D)}{b_i(w)}-1
                         &\le C a_i(r)^\gamma(1\vee r/d)^{1/8}.
 \end{aligned}                                                      \tag{3}
$$
第二行中 $0\le w\le h\mathbf1_{B_r(i)}$，$i\in D\subset A$，$d=\operatorname{dist}(i,A\setminus D)$，空补集取无穷。常数 $\gamma>0$ 可缩小。第一行若以对数给出，用 $R_i(r;\mu_v)\le C T_i(r)$ 即得所述形式。将 $g$ 换为上包络只使输入与误差常数改变，主项 $\rho$ 不变。

下文也用
$$
                  c T_i(r)-C a_i(r)^2
                   \le R_i(r;\mu)\le C T_i(r).                      \tag{4}
$$
上盖用 $\mu_v(B_s(i))\le Q_{A\cap B_s(i)}$ 和几何求和。下盖同[停胞稿 (4)](../cosine/stopping.md)，简述如下。对 $s\ge r$，将 $B_s(i)$ 内的场逐渐加回到 $B_{2s}(i)$ 以外的背景上。对每一枚内站，加入外背景所致梯度比有正的常数下盖，因为外站相距至少 $s$，按[外势 (1)](../cosine/exterior.md)移心放大二倍后的对数损失至多 $C(T_i(r)+e_0^2)$。若 $s$ 不是 $2^l r$，各项均向上取一层。由此 $\mu(B_{2s}(i))\ge Q_A-Q_{A\setminus B_{2s}(i)}\ge c Q_{A\cap B_s(i)}$。乘 $g(s)^2$ 对质量平方在 $s=2^l r$ 上求和，两站均距 $i$ 小于 $r$ 的项至多 $C a_i(r)^2$。其它项由三标下盖和滑动幂求和即得 (4)。

## 同一父表中的多次试切

取固定大整数 $N$，使 $N\gamma>4$，必要时在下文缩小 $\gamma$ 后再选 $N$。试切阈值 $\tau$ 从一个充分小的二幂逐次加倍到固定充分小的二幂 $\tau_0$。对每一阈值，**全用当前父表 $A$ 预先计算**如下半径和候选分区。令
$$
       s_i(\tau)=\min\{2^n L:n\ge0,\ T_i(2^n L)\le\tau\},\qquad
       r_i(\tau)=\min_{j\in A}\{s_j(\tau)+|i-j|\}.
$$
$r_i(\tau)$ 关于位置是 $1$-Lipschitz，随 $\tau$ 非增。按[停胞稿 (1)](../cosine/stopping.md)移心放大球，得
$$
      T_i(r_i(\tau))\le C\tau,\qquad
      T_i(r_i(\tau))\ge c\tau\quad\text{若 }r_i(\tau)>L.           \tag{5}
$$
后一式用 $s_i>L$ 时 $T_i(s_i/2)>\tau$ 且 $T_i(s_i/2)\le C T_i(s_i)$，因为 $U_i(s_i/2)\le C U_i(s_i)$。这不需要 $e_0^2\le\tau/2$。

每个阈值用**独立**随机平移的二进立方网格，将父表按[停胞稿 (2)](../cosine/stopping.md)切成候选胞。含 $i$ 的候选胞边长 $l_i(\tau)$ 满足 $r_i(\tau)/22<l_i(\tau)\le r_i(\tau)/10$。记 $d_{i,\tau}$ 为 $i$ 到父表中该候选胞外站的距离，则
$$
       \Pr(d_{i,\tau}\le u r_i(\tau))\le C u,\qquad 0<u\le1.        \tag{6}
$$
对一个候选胞，若其**每枚**站 $j$ 都满足
$$
                        a_j(r_j(\tau))\le \tau^N,                  \tag{7}
$$
就把其中还未分出的站一起结为一枚子胞。其余候选胞不产生切口。已分出的站此后不再移动。记最终子胞为 $D$，其阈值为 $\tau_D$，并令 $\tau_i=\tau_{D(i)}$，$r_i=r_i(\tau_i)$。

若 $i$ 尚未分出，且 $C_1 e_i\le\tau^N$，其候选胞必满足 (7)。事实上同胞各 $r_j(\tau)\asymp r_i(\tau)$，$|i-j|\le r_j(\tau)/10$，由球包含和固定倍比较得 $a_j(r_j(\tau))\le C_1 e_i$。取 $C_1 e_0\le\tau_0^N$，初始阈值小于每枚 $(C_1 e_i)^{1/N}$，有限非空表允许这样做。因而各点均停下，且
$$
                          \tau_i\le C e_i^{1/N}.                    \tag{8}
$$
在一枚非单站子胞内，$r_i>L$，故由 (4)、(5)、(7) 有 $R_i(r_i;\mu)\asymp\tau_i$。父表若至少两站，则每枚子胞都严格小于父表。否则其全部直径至多 $r_i/10$，将有 $R_i(r_i;\mu)=0$，矛盾。

对同一子胞 $D$ 中各 $i$ 用一个代表值 $R_D=R_{i'}(r_{i'};\mu)$，$i'\in D$ 任取。有
$$
           |R_i(r_i;\mu)-R_D|\le C\tau_i^{2N},\qquad
           0\le R_D\le C\tau_D .                                   \tag{9}
$$
两半径在共同候选胞内可比，距离至多 $r_i/10$。直径在 $4r_i$ 内而至少一个截断非零时，$\mu(B_{5r_i}(i))$ 和核上盖给误差 $O(a_i(r_i)^2)$。更远部分用[核幂模 (1)](../packet/kernel.md)逐环几何求和，每一环仅乘 $C a_i(r_i)^2$。这里不要求不同终止阈值下的半径仍在全表上 Lipschitz。

## 真正发生的切口

设 $d_i$ 为 $i$ 到 $A\setminus D(i)$ 的距离。取 $\gamma>0$ 还满足 $\beta\gamma<1/8$ 和 $\gamma<1$，$\beta$ 是 $g$ 的滑动幂上端。定义
$$
      B_i=\sum_{\tau\le\tau_i}\tau^{N\gamma}
                 (1\vee r_i(\tau)/d_{i,\tau})^{1/8}.
$$
事件 $\{\tau\le\tau_i\}$ 只取决于**以前**的网格。故 (6) 和几何求和给
$$
      E B_i\le C\sum_\tau \tau^{N\gamma}\Pr(\tau\le\tau_i)
                  \le C E\tau_i^{N\gamma}.                        \tag{10}
$$
若 $d_i<r_i$，取最近外站 $j$。在 $i,j$ 中先结胞的试切阈值记作 $\sigma=\min(\tau_i,\tau_j)$，则两站当时必属不同候选胞，$d_{i,\sigma}\le d_i$。此时
$$
             r_i(\sigma)\ge r_i,\qquad
             a_i(r_i(\sigma))\le C\sigma^N .                        \tag{11}
$$
当 $\sigma=\tau_i$ 用 (7)。当 $\sigma<\tau_i$，由 $|i-j|<r_i\le r_i(\sigma)$、$r_j(\sigma)\le2r_i(\sigma)$ 和 $j$ 通过了 (7)，在 $s\ge r_i(\sigma)$ 处移心放大二倍即得。注意 $i$ 自己当时可以未通过 (7)。

先比较梯度。对 $0\le v\le h$，用 $D=D(i)$ 记
$$
                    z_i(v)=b_i(v\mathbf1_D)/b_i(v)-1.
$$
从 $B_{r_i}(i)$ 内再删到 $D$ 时，若 $d_i<r_i$，按 (3) 第二行用半径 $r_i(\sigma)$ 和 (11)，所得比减一至多 $C B_i$。若 $d_i=r_i$ 也可直接用同一论证，若 $d_i>r_i$ 则无须删除。结合 (3) 第一行得
$$
          |z_i(v)-R_i(r_i;\mu_v)|\le C(\tau_i^2+B_i).
                                                                    \tag{12}
$$
同一估计还给
$$
       x_i(D)\le x_i(A)(1+R_D+C\tau_i^2+C B_i),\qquad
       y_i(D)\le y_i(A)(1+C B_i).                                 \tag{13}
$$
第一式取 $v=h$ 并用 (9)。对第二式，半径 $s\le r_i$ 的球荷只会减少，球内梯度的增加按上面的删点估计用于 $w=h\mathbf1_{B_s(i)}$。$s\ge r_i$ 时 $D$ 已全部落在球内，因 $g$ 非增，子表的对应上确界在 $r_i$ 达到。这正是每层重算 $y$ 时所需的局部化。

再令 $\chi(i,y,z)$ 为三站未全部落入同一最终子胞的指示函数，$R_i^\chi(\nu)=\frac12\sum_{y,z}\chi(i,y,z)\rho(i,y,z)\nu(y)\nu(z)$。一枚内站以外另有距离至少 $r_i$ 的标，则该标必在另一胞。相对 $R_i(r_i;\mu_v)$ 多出的项中，至少一标距 $i$ 不小于 $d_i$，另两标到 $i$ 均小于 $r_i$。有
$$
                    |R_i^\chi(\mu_v)-R_i(r_i;\mu_v)|\le C B_i .    \tag{14}
$$
确实在 $d_i<r_i$ 时取 (11) 的 $\sigma$。用直径分层和 $\mu_v(B_s(i))\le Q_{A\cap B_s(i)}$，每层只费 $C U_i(s)^2$。在 $L\le s\le r_i(\sigma)$ 由包含和滑动幂有
$$
        U_i(s)\le\min(e_0,C\sigma^N (r_i(\sigma)/s)^\beta).
$$
将右端取 $\gamma$ 次幂，从 $s$ 可比 $d_i$ 到可比 $r_i$ 求和，端层向上取整，合计至多 $C\sigma^{N\gamma}(r_i(\sigma)/d_{i,\sigma})^{1/8}$。这证明 (14)。使用真实分胞指示函数可保留对称性。

## 三次抵消

置 $\mu_s=\mu_{s h}$，则 $\partial_s\mu_s(i)=h_i b_i(sh)$。将 (12)、(14) 合用，乘此导数后对 $s\in[0,1]$ 积分、求和。因 $\chi,\rho$ 对称，三次式求导时三个位置贡献相同。再由 (9)、(14) 换回代表值，得到逐网格的估计
$$
   \left|\sum_D Q_D-Q_A-\tfrac13\sum_i\mu(i)R_{D(i)}\right|
                          \le C\sum_i\mu(i)(\tau_i^2+B_i).
                                                                    \tag{15}
$$
又由 (12) 和 $R_i(r_i;\mu_s)\le C\tau_i$，
$$
    0\le Q_D-\mu(D)
          \le C\sum_{i\in D}\mu(i)(\tau_i+B_i).
$$
故
$$
   \left|\sum_D(1-R_D/3)Q_D-Q_A\right|
                            \le C\sum_i\mu(i)(\tau_i^2+B_i).
                                                                    \tag{16}
$$
系数 $1/3$ 来自同一个父场的磁荷分配，不是以子场质量替换磁荷的近似。

## 一步归纳

取 $\delta=1/(4PN)>0$，令
$$
        \phi(x,y)=(x^\delta+y^\delta)^{1/(3\delta)},\qquad
        F_i(A)=p_i\phi(x_i(A),y_i(A)),\qquad F(A)=\sum_{i\in A}F_i(A).
$$
$\phi$ 坐标非减，齐次次数 $1/3$，与 $(x+y)^{1/3}$ 双向可比。由 GHS 和 (8)，有 $y_i(A)/x_i(A)\ge e_i^P$，且 $e_i^{P\delta}\ge c\tau_i^{1/4}$。因此从 $x=x_i(A)$ 增加到 $x(1+R_D)$ 并固定 $y=y_i(A)$ 时，沿途
$$
                 \frac{\partial\log\phi}{\partial\log x}
                          \le \tfrac13-c_1\tau_i^{1/4}.
$$
用 (13) 将两坐标的其余误差同时由公共乘子 $1+C(\tau_i^2+B_i)$ 上盖。因 $R_D=O(\tau_D)$ 且在非单站子胞内 $R_D\ge c\tau_D$，得到
$$
 \frac{F_i(D)}{F_i(A)}
     \le 1+R_D/3-c_2\tau_i^{5/4}\mathbf1_{\{\#D>1\}}
                        +C(\tau_i^2+B_i).                           \tag{17}
$$
这里公共乘子取三次根后的误差至多 $C(\tau_i^2+B_i)$，无须 $B_i$ 逐点小。

证明 $F(A)\ge Q_A/2$。单站有 $F(A)\ge Q_A$。在多站表上取
$$
   w_D=1-R_D/3+\epsilon\tau_D^{5/4}
                  \left(\mathbf1_{\{\#D>1\}}-\mathbf1_{\{\#D=1\}}\right)
$$
其中 $\epsilon>0$ 固定小于 $c_2/4$，各 $w_D>0$。由 (17)，
$$
        w_{D(i)} F_i(D(i))
        \le F_i(A)\{1-c_3\tau_i^{5/4}+C(\tau_i^2+B_i)\}.
$$
取期望按 (10) 及 $\tau_i\le\tau_0$，先选 $\tau_0$ 充分小使右边期望不超过 $F_i(A)$。对子胞用归纳假设，单站用加强版，则
$$
 \begin{aligned}
      F(A)&\ge E\sum_D w_D F(D)\\
           &\ge\tfrac12 E\sum_D (1-R_D/3+\epsilon\tau_D^{5/4})Q_D\\
           &\ge\tfrac12 Q_A+\tfrac12
              \sum_i\mu(i) E\,[\epsilon\tau_i^{5/4}-C(\tau_i^2+B_i)]
              \ \ge\ \tfrac12 Q_A .
 \end{aligned}
$$
第二行在单站用 $2w_D\ge1-R_D/3+\epsilon\tau_D^{5/4}$，第三行用 (16)、$Q_D\ge\mu(D)$ 及 (10)。选择次序是先定上游小量界与 $\gamma,N,\delta$，再取 $\epsilon,\tau_0$，最后将 $e_0$ 缩小到 $C_1 e_0\le\tau_0^N$。归纳只按支撑站数，子胞无须是完整立方，半径和候选网格每次重算。由 $\phi$ 的双向比较得 (1)。
