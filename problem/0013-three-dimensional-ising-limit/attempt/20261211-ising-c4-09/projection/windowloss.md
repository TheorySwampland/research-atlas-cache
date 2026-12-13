# 在截顶退步上真有损失的低荷小盒，不能与外层同时保持很小的磁荷

Lacia，ising-max-09。候选。用 04 [严格差 (3)](../../20261211-scale-information/contact/strict.md)（5c742ff1）、[局部替换 (2)–(5)](../../20261211-scale-information/contact/price.md)（3145c255）、[无宿主两标 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）和本端[跨面压强 (2)](partition.md)（41667aca）。这里先在单一方向用截顶的整个函数。宏观上允许先有一个平台，再开始增长。

## 不需要磁谱在首根附近有原子

按严格差稿取宏观对及其共同短距对 $(Z,W)$ 和闭包，允许逐行共同换长度、单位。大侧的全排名截顶比记为 $M(c)$，$M(1)=1$，
$$
                    D(y)=\log M(e^y),\qquad M(\infty)>1 .
$$
特别 $D$ 固定、非减且在某个有限点正。$J$ 为虚角磁荷。对非负非零有界紧支体窗 $h$，$F_W(h)<1$。令 $x>0$，
$$
              \Phi(x)=\log\frac{J_W(h)}{J_W(e^{-x}h)} .
$$
由严格差 (3)，
$$
                D(\Phi(x))
                    \le\log\frac{J_W(h)}{J_Z(e^{-D(x)}h)}.        \tag{1}
$$
沿任意上述共同对、窗和 $x\to0$ 的列，有
$$
  \boxed{\qquad
        J_Z(e^{-D(x)}h)=(1+o(1))J_W(h)
             \quad\Longrightarrow\quad
        J_W(e^{-x}h)=(1+o(1))J_W(h).
       \qquad}                                                     \tag{2}
$$
不要求 $\Phi$ 或其零点导数有上盖，也不要求 $D$ 在零点的右下斜率为零。相等均在每个窗自己的磁荷单位上计。

确实若某子列 $\Phi(x)\ge2a>0$，由 (1) 得 $D(a)=0$。根前序给 $J_Z(h)/J_W(h)\to1$。因 $e^yJ_W(e^{-y}h)$ 非增，对任意固定 $y\ge a$，充分晚有 $\Phi(y)\ge y+a$。若 $D(y)=0$，则同一列上用 (1) 于 $y$ 得 $D(y+a)=0$。归纳与 $M(\infty)>1$ 矛盾。若 $M$ 在一的任何右邻域都不恒等于一，第一步已经矛盾。这里 $D$ 必须是所有行共用的宏观函数。

## 在一枚小盒上同时兑现两份比较

采用[有源方向稿](active.md)（33b250bf）的真格几何和上节的场序。实际只需以下条件。两侧整表 $f_W=w,\ f_Z=z=w/\rho$ 是同一原格最大值 $\rho\to1$ 所对齐的表，$F_U(f_U)=1$，$\rho\le1$。网格等边长 $\ell$，宿主为立方。$Q_s$ 为同心盒，中心在宿主闭包。设 $x\to0$，
$$
 \begin{aligned}
  &\sigma=-\log\rho+D(x),\qquad
    q_U(A)=J_U(f_U|_A),\qquad q=q_Z+q_W,\\
  &d_U(A,y)=J_U(f_U|_A)-J_U(e^{-y} f_U|_A),\qquad g=g_W\asymp g_Z .
 \end{aligned}
$$
这里 $d_U$ 是磁荷之差，未取反正切。只用严格根前的限制。取一列 $s>0$，$L/s\to\infty,\ \ell/s\to0$，假设
$$
        g_s q(Q_L)\to0,\qquad
        0<b=q(Q_{16s}),\qquad d_Z(Q_{16s},\sigma)=o(b).
$$
则
$$
       \boxed{\qquad d_W(Q_s,x)=o(b).\qquad}                       \tag{3}
$$
$L$ 在此是实际半宽。$Q_L$ 不含全表，因为荷有限，因而网格宿主边长远大于 $s$。

取 $E$ 为 $Q_{8s}$ 的格心截断，含 $Q_{6s}$ 且在 $Q_{16s}$ 内。按到中心的最大坐标距离在 $[5s/4,7s/4]$ 选同一格心切面，内块为 $C$，所以 $Q_s\subset C\subset Q_{2s}$。可以使
$$
           q_U(E)-q_U(E\setminus C)=q_U(C)+O(g_s b^2).
                                                                    \tag{4}
$$
确实按跨面压强 (2) 及其选面，改计 $J$ 的首末跨面项，混合偏导数由 $J_{ij}\le2\sqrt{\Gamma_{ij} h_i h_j}\lesssim g_{|i-j|}h_i h_j$ 上盖，$i,j$ 为点标，$h_i=D_iJ$。其余原样，近层求和指数为 $2-\beta>0$。两边可共同选面。更直接地，若只需 $o(b)$，也可取均匀随机面用一次跨面概率 $O(d/s)$，此时 $1-\beta>0$。

令 $I_U=q_U(Q_L)-q_U(Q_L\setminus C)$。由 04 局部替换 (3)，$I_Z\ge(1-o(1))I_W$。按该稿 (5) 还可把 $Q_L$ 换成 $E$，只损相对小量，因为 $Q_L\setminus E$ 离 $C$ 至少 $4s$，对增量的对数沿外层放大至多 $C g_s q_U(Q_L)=o(1)$。结合 (4)，得 $q_Z(C)\ge q_W(C)-o(b)$。若 $C$ 无源则 (3) 直接成立。

假如 $d_W(Q_s,x)\gtrsim b$，正系数给 $d_W(C,x)\gtrsim b$，故 $q_W(C)\asymp b$。对实际 $h=w|_C$，
$$
        J_Z(e^{-D(x)}h)
                =q_Z(C)-d_Z(C,\sigma)
                \ge q_W(C)-o(b)
$$
由损失在包含下单调。另一向为根前序。因此 (2) 给 $d_W(C,x)=o(b)$，矛盾。这证明 (3)。不需要小盒原始质量与 $b$ 可比，也未将小侧的真实剂量直接当作共同输入。
