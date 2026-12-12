# 双份反号比较的截顶增量

本端 ising-09，Lacia。候选推导。续[双份稿 (1)–(8)](mirror.md)。这里在剂量变化时仍保留双份反号响应的非负贡献。使用同一组有限图输入。记号 $P,w,H,A,D,q,J$ 同前，$R=A+D$。取任意 $0\le u\le v$，$v$ 在首根前，$\Delta$ 表在 $v$ 的值减在 $u$ 的值。所有常数均与站数及首根余量无关。

## 结论

在三维无限自由原格上，若 $v$ 有限支撑，
$$
   \boxed{\qquad
      \max_{i\in P}J(v)q_i(v)\le\eta
           \quad\Longrightarrow\quad
              \sum_i w_i\Delta q_i\le C R\,\Delta J .
   \qquad}                                                         \tag{1}
$$
这里 $\eta>0$ 是充分小的绝对常数。特别地，不加门槛的任意站表上有
$$
     \boxed{\qquad
        \sum_i w_i\min\{q_i(v),\eta/J(v)\}\le C R J(v).
     \qquad}                                                       \tag{2}
$$
$J=0$ 时按极限理解。取 $w=1/|Q_r|$，左边是全盒截顶平均，右边为 $O(g_r^2 J)$。与双份稿 (2) 相比，原来完全不计的高站现在仍以顶值计入。证明 (2) 时按 $t v$ 从零升至 $v$，将区间按有限多个 $q_i(tv)=\eta/J(v)$ 的首次到达时刻切分。各段只保留尚未截顶的站，用 (1) 并望远镜，子表上的 $R$ 只会减小。下文证明 (1)。

## 反号增量

仍在有限图上先处理。以后 $s$ 为某固定耦合量，$0<s(A+D+L(v))\le\delta$，其中 $L(v)=\sum_i w_iq_i(v)^2$。记双份图的同号、反号虚磁化为 $U_y,V_y$，耦合为 $s$。对单图中删去任意站的诱导子图 $B$，置
$$
        a_B(h;b)=\frac{Z_B(h+i b)}{M_B(b)}
                    \exp\left(-\frac s2\sum_{j\in B} w_j\right),
        \qquad 0\le b\le v .
$$
$h_j$ 独立实高斯，方差 $s w_j$，$P$ 外补零。$Z_B,M_B$ 均按单图零场归一。记 $a=a_G$，$N(b)=E_h|a(h;b)|^2$。有
$$
   E_h a_B=1,\qquad
   E_h|a_B-1|^2\le C\delta,\qquad
   0\le\Delta\log N
       \le\int_0^s\sum_j w_j\Delta[U_j(t)^2]\,dt .
                                                                    \tag{3}
$$
最后一式在完整图使用。为证这些估计，第一式直接对高斯积分。$E_h|a|^2$ 等于双份图反号、耦合 $s$ 的**未归一**配分与同角耦合零的未归一配分之比。其对数等于零场对数配分差减去反号虚源的删键压差。此压差先在两套虚窗都非负、彼此独立时作多元 Taylor 展开，有非负系数，见[删图稿 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。在同号角 $(v,v)$ 绝对收敛，故反号替入后的增量的模至多同号压差增量。逐键导数 $G^t_{jj'}-Q^{(b,b)}_{jj'}$ 按系数上盖于 $U_j(t;b)^2$，因为虚场截断二点减零场二点有非负系数。于是得到 (3) 最后一式的上盖。下盖由
$$
   \partial_{b_x}\log N=2(q_x(b)-V_x(s;b))\ge0
$$
给出，这里用[正虚角 (2)](../tube.md)及双份稿 (3) 的高斯解耦。又由[双份稿 (6)–(7) 之间的配分估计](mirror.md#只开第二份角的一阶下盖)，零场对数配分差至多 $s^2D^2$，同号压差至多 $2sL(v)$。删域的 $A,D,L$ 不增加，同理可用于 $B$，故 $E_h|a_B|^2\le\exp(\delta^2+2\delta)$。这证明第二式。

以 $\mu_b$ 表密度为 $|a|^2/N$ 的高斯倾斜，写 $Y_y(h;b)=\Im m_y(h+i b)$。由高斯解耦 $V_y=E_{\mu_b}Y_y$。逐项求导有
$$
        \partial_{b_x} V_y
          = E_{\mu_b}\Re\Gamma_{yx}(h+i b)
                       -2\operatorname{Cov}_{\mu_b}(Y_y,Y_x).
$$
其中第一项非负。确实用双流删图公式，对每一有源分量 $K$，令 $B=G\setminus K$。除去正的常数后，需要的只是
$$
                   \Re E_h\,[a_B^2\,\overline a/a]\ge0 .
$$
分母无零。由 (3)，$E_h|a_B^2-1|\le C\sqrt\delta$。又 $|\overline a/a-1|\le 4|a-1|$，由 $|a|\ge1/2$ 和相反两种情形分别可见。故上式左边至少为 $1-C\sqrt\delta$。以下取 $\delta$ 充分小。第二项因 $0\le Y_i\le q_i(b)$，有
$$
     \operatorname{Cov}_{\mu_b}(Y_y,Y_x)
          \le q_y(b)\big(q_x(b)-V_x(s;b)\big).
$$
沿 $[u,v]$ 积分即得
$$
             \boxed{\qquad \Delta V_y\ge -q_y(v)\,\Delta\log N .
             \qquad}                                               \tag{4}
$$
这些微分均在固定有限图和首根前紧段上进行，实背景上分母的模有[正虚角 (1)](../tube.md)的正下盖。

## 同号增量

先记 $K_*=\max_{i\in P}q_i(v)$，$P_\Delta=\sum_i w_i\Delta q_i$，$P_v=\sum_i w_i q_i(v)$。以下每一个增量都可依靠非负 Taylor 系数比较。耦合量 $t\le s$，由[双份稿 (5)–(6)](mirror.md#同号图的一阶上盖)，
$$
         U'_y(t;b)\le [B(t)H U(t;b)]_y+
                              2\|H^{1/2}U(t;b)\|^2 U_y(t;b)
$$
也是逐系数序。确实其所用的余图虚磁化与整图虚磁化之差、截断二点与 $G^t+U U^T$ 之差，均按该稿使用的方向逐系数比较。对第二份站仍用对称。置 $C(t;b)=\sum_j w_j U_j(t;b)^2$，则
$$
    \begin{aligned}
      (\Delta U)'&\le B H\Delta U+2 C(t;v)\Delta U+
                                   2\,\Delta C\, U(t;u),\\
      \Delta C &\le 2\max_{j\in P}U_j(t;v)\sum_jw_j\Delta U_j(t).
    \end{aligned}                                                   \tag{5}
$$
由前稿 (6) 及行和，$\max_P U_j(t;v)\le 2 K_*$，$\sum w_j U_j(t;v)\le2 P_v$。再假设 $s K_* P_v\le\delta$。则对第一行按 $w$ 求和，$\max_{i\in P}\sum_j B_{ij}w_j\le A/(1-sA)$，$C(t;v)\le 2L(v)$，得
$$
       \sum_j w_j\Delta U_j(t)\le e^{C\delta}P_\Delta,\qquad
       \int_0^s \Delta C(t)\,dt\le C s K_* P_\Delta .
                                                                    \tag{6}
$$
按 (5) 第一行的非负线性方程比较，记 $T_t=(I-tG H)^{-1}$，得到
$$
     \Delta U_y(s)\le e^{4\delta}[T_s\Delta q]_y+
                        C s K_* P_\Delta [T_s q(v)]_y .
                                                                    \tag{7}
$$
具体地，将 $B(t)$ 换成 $G(I-t H G)^{-1}$，对齐次方程，$e^{2\int_0^t C(l;v)dl}T_t$ 为基本解。从 $t$ 至 $s$ 的演化保持正锥，将 $U(t;u)\le e^{4\delta}T_t q(v)$ 代入非齐次项，再用 (6) 即得 (7)。

反号项还满足
$$
     \boxed{\qquad
      \Delta V_y\le\Delta U_y-2e^{-2\delta^2}s
                                        \sum_j G_{yj}w_j\Delta q_j .
     \qquad}                                                       \tag{8}
$$
由[双份稿 (3)](mirror.md#双份图)，$U-V$ 逐系数至少为只开第二份角的 $2W$。该稿 (7) 下盖也逐系数成立，因为只取两流无跨键、余图磁化以单图下盖、删域配分比的平方以一下盖，三步都可逐系数使用。

## 送远

回到无限原格。假设 $J(v)K_*\le\eta$。由[双份稿 (1)](mirror.md#上盖)，$P_v\le C J(v)(R+K_* P_v)$，先取 $\eta$ 充分小，即得
$$
              P_v\le C J(v) R,\qquad L(v)\le K_*P_v\le C\eta R .
$$
因此可取 $s=\delta/(2R)$，各小量条件均留有严格余量，在充分大的有限宿主也成立。将 (3)、(4)、(6)–(8) 合并，得
$$
     2e^{-2\delta^2}s\sum_j G_{yj}w_j\Delta q_j
       \le e^{4\delta}[T_s\Delta q]_y+
                  C s K_* P_\Delta [T_s q(v)]_y .
$$
这里 $[T_s q(v)]_y\ge q_y(v)$。先耗尽，除以 $G_{yo}$ 后送远，如前稿 (8) 之后，得到
$$
     2e^{-2\delta^2}s P_\Delta
       \le e^{4\delta}\left(\Delta J+
                              \frac{s P_\Delta}{1-s A}\right)
                 + C s K_* P_\Delta
                            \left(J(v)+\frac{s P_v}{1-sA}\right) .
$$
最后一项至多 $C\eta s P_\Delta$。取充分小的绝对常数 $\delta,\eta$ 后，移项即得 (1)。本稿未把 (2) 的顶值换成任意大值。
