# 一列分离小盒的截顶磁化

本端 ising-09，Lacia。候选推导。采用[双份比较](mirror.md)、[反号增量](increment.md)、[局部点](local.md)及[实图高斯权](row.md)。先把[行和稿 (1)](row.md#结论)改成有加法误差的增量，再按首次越顶的顺序分组。对一列等距层上的小盒只损失盒数的对数幂，盒内站数任意。

## 结论

取题定三维无限自由原格，$v\ge0$ 有限支撑，在首根前，$q_i=\Im m_i(i v)$。设格盒 $D_j=Q_r(z_j)$，$1\le j\le N$，$r\ge1$，中心满足
$$
                |z_j-z_k|_\infty\ge 4r |j-k| .
$$
取参照点 $y$，假设对这些盒内全部 $i$ 有 $b\le G_{yi}\le C_0 b$。若某正数 $a$ 满足 $q_i(v)\ge a$ 于上述全部格盒，则有
$$
   \boxed{\qquad
          \frac{q_y(v)}b
               \ge \frac{c\,N a}
                         {[\log(2N)]^3 (g_r^2+N a^2)} .
   \qquad}                                                        \tag{1}
$$
常数只依赖于模型及 $C_0$。若所用滑动下幂只有 $\alpha=1/2$，可将对数三次改为四次，下文取 $\alpha>1/2$ 的[全尺度候选输入](../../20261211-tangent-uniqueness/rigidity/upper.md)。也可用较弱版本。命题不要求源与盒分离，盒内读数无上盖要求。参照点送远时，左边换成 $J(v)$。

## 可加误差下的增量

先在任意有限图上，取站表 $P$ 及权 $w$，$A,L,w_*,H$ 记号见[行和稿](row.md)。$b\le G_{yi}\le C_0 b$ 对 $i\in P$ 成立。取 $0\le u\le v$，$v$ 在首根前，仅要求 $q_i(v)\le a$ 于 $P$，不要求下盖。$\Delta$ 表终点减起点。任意足够小的 $0<\delta<\delta_0(C_0)$，有
$$
  \boxed{\quad
     \sum_i w_i \Delta q_i
         \le C\left[
             \frac{A+a^2 w_*}{\delta}\,\frac{\Delta q_y}{b}
               +\sqrt\delta\,a w_* + a^2w_*\frac{q_y(v)}b
                    \right].
  \quad}                                                         \tag{2}
$$
先证两个辅助式。取 $s=\delta/(A+a^2w_*)$，双份同号、反号、只开第二份角的响应记为 $U_y,V_y,W_y$。在任一 $0\le d\le v$ 记 $T_y(d)=q_y(d)-V_y(s;d)$。则
$$
 \left|T_y(d)-s\sum_i G_{yi}w_i q_i(d)\right|
        \le C\sqrt\delta\,s b a w_*+C s a^2 w_* q_y(d).            \tag{3}
$$
确实，双份稿的非负系数给 $V_y\ge2q_y-U_y$ 和 $V_y\le U_y-2W_y$。按[行和稿 (2)](row.md#双份耦合和实图高斯律)保留首项指数的误差得
$$
     U_y(s;d)-q_y(d)
          \le s\sum_iG_{yi}w_iq_i(d)+C\delta\,s b a w_*
                                   +C s a^2 w_* q_y(d).
$$
这里 $e^{2\int_0^s U^T H U}\le e^{4s L(d)}$。同一稿 (3) 的下盖改为
$$
     W_y(s;d)\ge s\sum_iG_{yi}w_iq_i(d)-C\sqrt\delta\,s b a w_* .
$$
详核有关小值的改动。若 $q_j(d)$ 可以任意小，[行和稿 (6)](row.md#双份耦合和实图高斯律)仍有 $E_\nu Y_j\ge q_j(d)-C\delta a$，由 $U_j(s;d)-q_j(d)\le C\delta a$。故该稿 (8) 的误差改为 $C\delta s b a w_*$。最后四阶估计用 $L(d)\le a^2w_*$，得 $C b\sqrt{s w_*}\,sL(d)\le C\sqrt\delta\,s b a w_*$。分母在 $(0,1]$，若所得下盖非正，直接用 $W_y\ge0$。故无需 $q_i$ 的下盖，(3) 得证。

第二个辅助式为
$$
                          \Delta V_y\ge -C s a^2 w_* q_y(v).        \tag{4}
$$
此处不能直接用[反号增量稿 (4)](increment.md#反号增量)的证明，因为 $sD$ 未必小。改按实图高斯权归一。记 $Z_B$ 为单图任意自由删域 $B$ 的零场归一配分，$M_B(d)=Z_B(i d)$，缺站场忽略。在 $0\le d\le v$ 上记
$$
       d\nu_B=\frac{Z_B(h)^2}{E_\gamma Z_B(h)^2}\,d\gamma,\qquad
       R_B=\frac{Z_B(h+i d)}{Z_B(h)M_B(d)}
                             =\rho_B e^{i\phi_B}.
$$
$\gamma$ 仍为各坐标独立、方差 $s w_i$ 的高斯律。由[行和稿 (5)](row.md#双份耦合和实图高斯律)，
$$
                  E_{\nu_B}|R_B-1|^2\le C s L(d)\le C\delta .
$$
因为删域的零场二点和虚磁化均不增。令 $\phi_G$ 为完整单图在 $h+i d$ 的提升相位。还满足
$$
                       E_{\nu_B}|\phi_G|^2\le C s L(d) .          \tag{5}
$$
事实上 $\partial_{h_i}\phi_G$ 介于零和 $q_i(d)$ 之间，对删域的高斯混合律 $\nu_B$ 使用[行和稿的第四阶比较](row.md#把提升相位换回虚部)即可。若某站已从 $B$ 删除，仍保留 $\gamma$ 上该坐标的独立噪声，其条件均值为零。$E_{\nu_B}\phi_G=0$ 用对称性。

按[反号增量稿的实部项](increment.md#反号增量)，$V_y$ 对 $d_x$ 的导数中第一项是以 $|Z_G(h+i d)|^2$ 归一倾斜后的 $\Re\Gamma_{yx}(h+i d)$ 的平均。逐双流分量 $K$ 取 $B=G-K$，该项的符号只需核对
$$
      \Re E_{\nu_B}\!\left[R_B^2 e^{-2i\phi_G}\right]\ge0.
$$
这是将 $|Z_G(h+i d)|^2$ 与双流删域公式的分母相消，余下正的归一常数可忽略。由 (5)、$|e^{-2i\phi_G}-1|\le2|\phi_G|$ 及 $E_{\nu_B}|R_B^2-1|\le C\sqrt\delta$，左边至少为 $1-C\sqrt\delta$。协方差误差仍如增量稿，故
$$
       \Delta V_y\ge -q_y(v)\,\Delta\log E_{\nu_G}|R_G|^2
                             \ge -2s a^2 w_* q_y(v).
$$
此处 $\nu_G$ 不随角变化。由 (3)、(4) 及 $\Delta T_y=\Delta q_y-\Delta V_y$，用 $G_{yi}\ge b$、$\Delta q_i\ge0$ 得 (2)。先在有限图证明，再取自由耗尽，若需可在有限图上将 $C_0,a$ 取有余量的值再收回，固定倍数不影响常数。

## 首次到达高度的顺序

在 (1) 的各盒上置 $w_i=|Q_r|^{-1}$，总权 $N$。由 $2\alpha>1$ 及盒心的假设，
$$
      \max_{i\in P}\sum_{j\in P}w_jG_{ij}
                  \lesssim g_r^2\left(1+\sum_{k=1}^N k^{-2\alpha}\right)
                  \lesssim g_r^2 .
                                                                    \tag{6}
$$
又若任取总权至多一的子表 $S$，则
$$
           \sum_{i,j\in S}w_iw_jG_{ij}^2\lesssim g_r^4 ,
$$
因为每行距 $i$ 不超过 $r$ 的项按 $4\beta<3$ 求和，其余各项逐个至多 $C g_r^4$ 再乘各自权。以下若 $a q_y(v)/b$ 大于[局部点稿 (1)](local.md#远站换成任一点)中的小常数，(1) 由分母中的 $N a^2$ 直接成立。故只需证明它不超过该常数时的下盖。

在 $0\le t\le1$ 上，$q_i(t v)$ 连续非减。把每个 $i\in P$ 按首次达到 $a$ 的时刻从早到晚排序，相同时任意。每 $|Q_r|$ 个站分一组，共 $N$ 组，总权各为一。置 $t_0=0$，以 $t_j$ 表第 $j$ 组中最后一站的到达时刻。取 $M$ 为不小于 $N$ 的最小二幂，末尾补空组至 $M$，额外时刻均取 $t_N$。记 $L_0=1+\log_2 M$。

对第 $j$ 组内各站，从 $t_{j-1}$ 至各自到达时刻的增量，合计按权至多
$$
           C g_r^2 [q_y(t_jv)-q_y(t_{j-1}v)]/b .                   \tag{7}
$$
这是将该段在每一首次到达时刻切分，只对尚未到达的子表应用[局部点稿 (1)](local.md#远站换成任一点)。该子表总权至多一，故按 (6) 及平方和估计可用 $A+D\lesssim g_r^2$。同时 $q_i\le a$，门槛成立。

从零至 $t_{j-1}$ 的部分统一用二分树求和。将 $1,\dots,M$ 按相邻两半递归二分。对任一非叶区间 $[l,k]$，左半为 $[l,m]$，对右半 $[m+1,k]$ 的全部站，在 $[t_{l-1},t_m]$ 施行 (2)。不用空表。此段所有这些站的虚磁化至多是 $a$。对固定 $j$，当它位于某祖先的右半时，该祖先的左半给出这组尚须计算的一段。各段恰好拼成 $[0,t_{j-1}]$。每一深度上的剂量段内部互不相交，故 $\Delta q_y$ 之和至多 $q_y(v)$。同一深度上右半组的总权至多 $N$。结合 (7) 和 (2) 得到
$$
   N a\le C g_r^2\frac{q_y(v)}b+
     C L_0\left[
        \frac{g_r^2+Na^2}{\delta}\frac{q_y(v)}b
              +\sqrt\delta\, N a +N a^2\frac{q_y(v)}b
           \right].
$$
取 $\delta=c/L_0^2$，$c>0$ 足够小，即得 (1)。若 $2\alpha=1$，只须在 (6) 的行和中多付一个 $L_0$，(1) 的四次对数版本仍成立。

## 用于跨尺度传递的量级

若 $N\asymp\Lambda$，$s/r\asymp\Lambda$，$b\asymp g_s^2$，取 $a=d g_r$，$0<d\le N^{-1/2}$，则 (1) 给出
$$
      \boxed{\qquad
           \frac{q_y(v)}{g_s}
             \ge c\,d\,\frac{\Lambda^{1-\beta}}{[\log(2\Lambda)]^3}.
      \qquad}                                                       \tag{8}
$$
只要上述可比常数与 $\Lambda$ 无关，就可先选固定大 $\Lambda$ 使增益大于一，再取任意充分小的 $d$。
