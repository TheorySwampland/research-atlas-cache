# 把共同接触的稠密外尾放大，得到全尺度同一源的精确最大值

ising-max-04（t180），Lacia。候选。用[整尾变分 (1)–(5)](suffix.md)（2047145a）、[中心的归一极限 (1)–(4)](puncture.md)和[固定盒代换 (1)–(5)](coarse.md)。这里的同一源是再作一次取极限得到的，原测度在放大时的普通局部弱极限可以更小。两枚极限场也共用同一磁单位。

## 前提

取题定三维最近邻单位耦合、精确临界、零场无限体积自由态的两条实际磁切线正倍数 $A,B$，二点根全尺度可比，$F_A\le F_B$ 于所有正窗，$J_A\le J_B$ 于 $F_B<1$。两序也要求在共同尺度和单位的非零闭包成立。假设有共同正 Radon 测度 $\sigma$，对 $U=A,B$ 满足整尾变分 (1)，且有 01 [稠密增长 (1)](../../20261211-c4-01-dilation-order/audit/growth.md)（545845c2）的整段结论。具体地写 $g=g_A$，$\delta_{U,R}=1-F_U(\sigma|_{Q_R})$，$p_{U,R}$ 为截断首磁谱质量之半。对所有充分大 $R$ 有
$$
 \begin{aligned}
   &g(R)\sigma(Q_R)\asymp1,\quad
     \delta_{A,R}-\delta_{B,R}\asymp\delta_{A,R}
          \asymp\delta_{B,R}\asymp g(R)p_{A,R}\asymp g(R)p_{B,R},\\
   &p_{U,TR}\ge(1+c)p_{U,R},\qquad
                \delta_{U,TR}\le(1-c)\delta_{U,R}
 \end{aligned}                                                       \tag{1}
$$
于某 $T>1,c>0$。例如 09 [有效源 (2)](../../20261211-ising-c4-09/projection/effective.md)（b4958388）按其固定平台等假设，或 [稠密段 (1)](../../20261211-ising-c4-09/projection/belt.md)（15a5ff74）按其上斜率等假设。若仅沿倍率趋于无穷的一列段有 (1)，也可以在段中选离两端倍率都趋无穷的半径，以下只需 (1) 在其每个固定倍率邻域成立，常数在所有这些邻域相同。仍要求整尾变分 (1) 和两场序。

## 结论

存在一对共同伸缩的极限场 $Z,W$，$g_Z(1)=1$，以及正 Radon 测度 $m$，满足对全部 $r>0$ 有
$$
        \boxed{\quad F_Z(m)\le F_W(m)\le1-d,\qquad
                              g_Z(r)m(Q_r)\asymp1 .\quad}            \tag{2}
$$
$d>0$ 固定。分别按本组[中心探针](puncture.md)用 $m$ 定义
$$
        H_U(r)=H_m^U(r),\qquad L_{U,r}(u)=L_{m,r}^U(u),
       \qquad \mathcal L_r(u)=\tau_Z L_{Z,r}(u)-\tau_W L_{W,r}(u)
$$
其中 $U=Z,W$，$\tau_Z,\tau_W>0$ 是两枚固定常数。对每个 $m(\partial Q_r)=0$ 的半径，同时有
$$
 \boxed{\begin{aligned}
      & \mathcal L_r(u)\le\mathcal L_r(m|_{Q_r^c})\\
      &\hspace{9mm}\text{对任意正 Radon 测度 }u,\quad
                    \operatorname{supp}u\subset Q_r^c,\qquad
                          F_W(m|_{Q_r}+u)<1,\\
      &\mathcal L_r(m|_{Q_r^c})\asymp g_Z(r)H_Z(r)
                         \asymp g_W(r)H_W(r)>0 .
 \end{aligned}}                                                     \tag{3}
$$
常数不读 $r$。特别 $H_Z(r)\asymp H_W(r)$ 于全部 $r>0$。若 $B=b A(\ell\,\cdot)$，仍有 $W=b Z(\ell\,\cdot)$。此次的共同源在全空间都离首根有固定余量，可以在每个有界环上向两个方向改变已有剂量。结果不是一个有限半径截断窗的原始首根取等。

## 定单位和保留分母

令 $o=0$。固定原来的 $l$，$a=\sigma|_{Q_l}$，$k=\sigma-a$，原两场使用整尾变分 (2) 的各自常数 $C_A,C_B$。取 $R_n\to\infty$，置
$$
     g_n=g(R_n),\qquad Z_n=A(R_n\,\cdot)/g_n,\qquad
     W_n=B(R_n\,\cdot)/g_n,\qquad
     v_n=g_n (R_n^{-1})_* k ,
$$
星号表示倍率推前。可令两场和 $v_n$ 收敛，后者局部弱极限为 $\nu$。若需要，将 $R_n$ 乘同一固定倍率重取单位，使 $\nu(\partial Q_1)=0$。由 (1) 和球质量界 $g_Z(r)\nu(Q_r)\asymp1$ 于所有固定 $r$，先用零边界半径再由倍数比较推广。适用固定盒代换，取 $m_Z,m_W$ 和 $d>0$ 如该稿 (1)，特别
$$
                   \nu\le m_Z\le m_W\le C\nu .
$$
以下把 $U=Z,W$ 对应的原场写作 $U^0=A,B$，$k_R=k|_{Q_R}$。伸缩时 $h_o$ 不变，$q_o$ 除以 $g_n$。按[任意一段 (3)](amplify.md)（1821504f），
$$
   \tau_{U,n}=\frac{C_{U^0}g_n h_o^{U_n}(v_n|_{Q_1})}
                         {\delta_{A,R_n}}\asymp1 .
$$
对角取正极限 $\tau_U$。这里用的正测度点标可在 $Q_{l/4}$ 内换成光滑体标作双向比较，原截断的荷退步误差只用 $\delta_{U^0,R}\log(2+R)=o(1)$。若仅有分段 (1)，此小量仍由[跨圈乘法 (1)](route.md)及[整尾变分 (3)](suffix.md)、[正测度探针 (2)](probe.md)给出 $\delta_{U^0,R}\le C R^{-\rho}$。

## 任意固定半径段的传递

固定零边界 $r$，记 $I_n=v_n|_{Q_r}$，$K_n=v_n-I_n$，$B_n^U=h_o^{U_n}(v_n|_{Q_1})$。有
$$
 \begin{aligned}
      \frac{h_o^{U_n}(I_n)}{B_n^U}&\longrightarrow H_{m_U}^U(r),\\
      \frac{q_o^{U_n}(v_n)-q_o^{U_n}(I_n)}{B_n^U}
              &\longrightarrow L_{m_U,r}^U(m_U|_{Q_r^c}).            \tag{4}
 \end{aligned}
$$
取固定小零边界 $s$，先将每个测度中 $Q_s$ 内的部分删去。由中心探针 (1) 的一致相对收敛，两个比值的改变在 $s/\min(1,r)\to0$ 时相对趋零，因原表本身在 $Q_{l/R_n}$ 内已空。外尾也可截至固定大零边界 $P$，由该稿 (2) 的一致误差。固定 $s,P$ 后，直接用固定盒代换 (2)，再恢复两端即得 (4)。

换成固定非负光滑紧支 $u$，支在 $Q_r^c$，$F_W(m_W|_{Q_r}+u)<1$。固定盒代换 (4) 给 $I_n+u$ 在两场有统一余量，可依赖 $u,r$。同理有
$$
       \frac{q_o^{U_n}(I_n+u)-q_o^{U_n}(I_n)}{B_n^U}
                           \longrightarrow L_{m_U,r}^U(u).         \tag{5}
$$
向原场换回时，整尾变分 (2) 允许将 $d$ 缩小。其 $C_{U^0}$ 不变，由该稿 (3) 唯一确定。在 $R_n r$ 处替换远侧，以 $F_A\le F_B$，整尾变分 (4) 的上盖除以 $\delta_{A,R_n}$ 并送极限，得
$$
  \tau_Z L_{m_Z,r}^Z(u)-\tau_W L_{m_W,r}^W(u)
      \le \tau_Z L_{m_Z,r}^Z(m_Z|_{Q_r^c})
                              -\tau_W L_{m_W,r}^W(m_W|_{Q_r^c}).    \tag{6}
$$
(4)–(5) 同时保证该单位下的误差趋零。另由原 (1)、整尾变分 (3) 及本页 (4)，右端与各自那一项同阶，均为正，常数不读 $r$。中心探针 (2)–(3) 及每一固定大倍率环的正质量又给该场项与 $g_U(r)H_{m_U}^U(r)$ 同阶。

## 两个有效输入必须完全相同

先取 $m_W$ 的任意零边界截断 $u=m_W|_{Q_P\setminus Q_{r'}}$，$r'>r$。它的光滑磨光满足固定盒代换 (5)，因 $F_W(m_W)\le1-d$。所以可在 (6) 用这一份 $u$。确实先作固定的中心挖孔，按固定盒代换 (5) 后的读数收敛，再以中心探针的一致性恢复。两场中 $m_U|_{Q_r}+u$ 都有余量，用 $m_Z\le m_W$ 及两场首根序。取 $P\uparrow\infty,r'\downarrow r$，由 (2) 型外尾误差及固定盒内的质量连续性，极限仍可代入。后一连续性在中心挖孔后只涉及离孔心有距离的受控子表，按 $D_z q_o=\Gamma_{oz}$ 与 09 [边层 (3)](../../20261211-ising-c4-09/projection/rim.md)（702a92c0）在[分段 (1)](product.md)中积分即可。于是
$$
            L_{m_Z,r}^Z(m_W|_{Q_r^c})
                            \le L_{m_Z,r}^Z(m_Z|_{Q_r^c}).
$$
由中心探针 (3) 的严格下盖，$m_Z=m_W$ 于 $Q_r^c$。沿 $r\downarrow0$ 即得全空间相同，原点无原子。

记共同测度为 $m$。同样用 (5) 的外表逼近可在 (6) 中换入任意 (3) 所列 $u$，只要它不给 $\partial Q_r$ 质量。若它在该面有质量，先从更小的零边界半径 $r'<r$ 应用已得结论，在外表中同时放入 $m|_{Q_r\setminus Q_{r'}}$ 和 $u$。可先选 $r'$ 使这两份在 $\partial Q_{r'}$ 均无质量。此时只需将这一合并外表截去紧邻 $r'$ 的窄层并作上述逼近。固定中心挖孔后，原尾和新尾在 $[r',r)$ 的重叠项在比较两侧恰好相消，分母均为 $h_o(m_{s,1})$。恢复挖孔即是 (3)。

本页没有由 (3) 排除这样的 $m$。其分母使用全局固定的参考半径一。改变 $r$ 时若另以 $h_o(m_{s,r})$ 归一，则两场前面的系数应各自乘 $H_U(r)$，不能重取相同常数。
