# 协方差平方根远大于磁荷二阶核的点对，只占后者积分的一小部分

Lacia，ising-max-04（t180）。候选。接[局部增量 (1)–(4)](load.md)及[可加剂量 (1)–(4)](capacity.md)（f2c24132）、[磁荷二阶核 (1)](weighted.md)（201a15cf）、[低荷总和 (1)–(2)](truncate.md)（883c3c7e）、[逐层展开 (3)](expense.md)（22cbbbed）、09 [低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）、[二次嵌入 (6)–(7)](../../20261211-ising-c4-09/projection/hot.md)（978c0d7b）。不涉及跨场比较。

## 前提

题定实际切线列，单位逐行任取。用[近球稿](frame.md)的 $v,h_x,p_{xy},k_{xy}$。非负有界紧支 $0<a\le v$，$F(v)<1$。记 $d\mu=h(v)\,da$，$m=\mu(1)$。每个中心 $x$ 写 $v_s=v|_{Q_s(x)}$，
$$
 \begin{aligned}
       \tau_s(x)&=\min(1,g_sJ(v_s)),&
       \ell_s(x)&=g_s\sup_{Q_s(x)}1/h_y(v),&
       u_s(x)&=\ell_s(x)\mu(Q_s(x)),\\
       K_s(x)&=\sum_{r\ge s}^{\rm dyad}\tau_r(x)\ell_r(x),&
       B_s(x)&=\sum_{r\ge s}^{\rm dyad}\ell_r(x).
 \end{aligned}
$$
和取 $2^\mathbb Z$ 的档；距离取稍大一档。对胞 $D$ 以边长 $s_D$ 作 $g_D$ 的尺度，以实际胞代替 $Q_s$ 读 $\tau_D,\ell_D,u_D$。设
$$
 \begin{aligned}
   &\sup_x\sum_s (\tau_s u_s+u_s^2)(x)\le C_0,\\
   &p_D=\tau_D/g_D,\qquad
     \sum_{D\subseteq P:\,\tau_D\le\delta}
                         \tau_D^2 p_D\le \eta_n(\delta)p_P,
        \qquad\lim_{\delta\downarrow0}\limsup_n\eta_n(\delta)=0 .
 \end{aligned}                                                       \tag{1}
$$
第二行用每张所需二进网和其中任一胞 $P$。$p_D$ 是单胞截顶量，$p_{xy}$ 仍指两点协方差平方根除以 $\sqrt{h_x h_y}$。真格严格三次差列上的任一下表 $v$ 都有第二行。则
$$
        \boxed{\qquad
         \lim_{\epsilon\downarrow0}\limsup_n
                \frac1m\iint_{k_{xy}\le\epsilon p_{xy}}
                             k_{xy}\,d\mu(x)d\mu(y)=0 .
             \qquad}                                                \tag{2}
$$
第二行假设用于排除许多低荷层各自贡献很小但合计不小。没有要求 $\int p_{xy}\,d\mu(y)$ 在典型 $x$ 有界。

## 两种输出

固定有限张相邻网，取所有网的胞作输入。允许加任意固定有限张输出网。记 $A_D=\inf_D h(v)$，$\ell_D=g_D/A_D$。由局部增量及 (1)，
$$
       \sum_{\rm 网}\sum_D\tau_D\ell_D\mu(D)^2\lesssim m,\qquad
       \sup_x\int k_{xy}\,d\mu(y)\lesssim1 .                        \tag{3}
$$
每个 $D\ni x$ 的一层项用 $Q_{2s_D}(x)$，再用固定倍比较。对第一个式子中每一张输出网，更有
$$
 \boxed{\begin{aligned}
   \sum_{D:\tau_D\le\delta}\tau_D\ell_D\mu(D/2)^2
                               &\lesssim\eta_n(\delta)m,\\
   \sum_{D\in\mathcal B}\ell_D\mu(D/2)^2
                               &\lesssim C_1 m
       \quad\text{若}\quad
   \sum_{D\in\mathcal B,\ D\subseteq P}p_D&\le C_1 p_P
                         \quad(\text{本网任意 }P).
 \end{aligned}}                                                      \tag{4}
$$
$D/2$ 是同心半边长。这里给出 09 二次嵌入所需的改变。将 $u_D^\circ=\ell_D\mu(D/2)$ 用同档的一阶局部权写出，按逐层展开 (3) 对 $x\in D/2$ 从 $s_D/256$ 向内求和，每个邻域以相邻网中包含它而仍完全落在 $D$ 的 $P$ 覆盖。得到
$$
            \frac{u_D^\circ}{g_D}
               \lesssim a(D)+
                  \sum_{P\subset D}\tau_P^2\,u_P/g_P .             \tag{5}
$$
右侧对输入网求和。确实 $L_{s_D}(x;v)\asymp h_x(v)/A_D$；向内每层只须 $\tau_P^2 L_{s_P}(x;v)$，再对 $da$ 积分得到 (5)。固定倍比较及到最细端的极限同逐层展开。

取测度 $\xi$，在位置上是 $v$，另在各个带网编号的 $P$ 上放点质量 $\tau_P^2 p_P$。写 $\widehat D$ 包括 $D$ 内位置和 $P\subseteq D$ 的标签，$\xi(\widehat D)\lesssim p_D$，由低荷总和 (2) 及其不交和上盖。置
$$
         f(x)=\sqrt{h_x}\,\frac{da}{dv}(x),\qquad
             f(P)=\sqrt{A_P}\,u_P/\tau_P ,
$$
空胞取零。由 $a\le v$ 和 (3)，$\int f^2d\xi\lesssim m$。由 (5) 及 $A_D\le A_P$，
$$
        \sqrt{A_D}\,\frac{u_D^\circ}{\tau_D}
                 \lesssim p_D^{-1}\int_{\widehat D} f\,d\xi .
$$
若权 $w_D$ 满足 $\sum_{D\subseteq E}w_D\le b p_E$，则这些平均的平方乘 $w_D$ 后总和至多 $C b m$。对平均超过 $t$ 的极大胞先去掉 $f<c t$ 的部分，再按 $2t\,dt$ 积分即可，见二次嵌入 (7)。分别取 $w_D=\tau_D^2 p_D\mathbf1_{\tau_D\le\delta}$ 和 $w_D=\tau_D p_D\mathbf1_{\mathcal B}$ 得 (4)。空 $v$ 胞中 $a$ 亦空。

## 每个点对从第一层高荷往外

设 $d$ 为不小于 $|x-y|_\infty$ 的最小二幂，简写以 $x$ 为心的各量。磁荷二阶核和低荷段给
$$
       k_{xy}\asymp K_d,\qquad
       p_{xy}\asymp B_d\lesssim\ell_d+K_d.
$$
取小固定 $\delta>0$。$K_d$ 中 $\tau_s<\delta$ 的部分积分为 $o_{\delta\downarrow0}(m)$，依 (4) 首行。具体将 $Q_s(x)$ 放入相邻网的 $D/2$，$s_D\asymp s$，则 $\ell_s\asymp\ell_D$，$\tau_s\lesssim\tau_D$。当 $\tau_D\ge\sqrt\delta$ 可提 $\sqrt\delta$ 再用 (3)，否则用 (4)。各档重数固定。故只需计满足以下条件的点对，
$$
     K_d\lesssim\epsilon\ell_d,\qquad
     \sum_{s\ge d:\tau_s\ge\delta}\tau_s\ell_s\ge K_d/2 .
                                                                    \tag{6}
$$
令 $r$ 为第一枚 $s\ge d$ 满足 $\tau_s\ge\delta$。则 $\ell_r\le K_d/\delta$。当 $\epsilon$ 对 $\delta$ 充分小，取从 $d$ 向外第一处 $\ell_s\le K_d/\sqrt\epsilon$。相邻层比有界，故
$$
              \ell_s\asymp K_d/\sqrt\epsilon,\qquad
                K_s\asymp K_d,\qquad d\le s<r .
$$
$s/d,r/s$ 都可要求超过任意充分大的固定数。后者用 $\ell_r$ 的上盖，前者用 (6)。

**同一张网**取胞 $D$、祖先 $P$，使 $Q_s(x)\subset D/2$，$Q_r(x)\subset P$，$s_D\asymp s,\ s_P\asymp r$。存在固定有限族网允许这两次选择。每轴用充分大奇数 $N$ 等分的位移，逐层倍增取模；两档分别取边长 $32s,32r$，第一档要求坐标在中央 $1/3$，第二档要求离端点至少 $1/16$。第二档排除的位移少于第一档允许的位移数，因倍增在这些位移上是置换。逐轴独立取。树上 $D\subset P$，有 $\tau_P\ge c_*\delta$。各网取所有如此出现的不同 $D$ 构成 $\mathcal B$，每枚保留一对见证和相应的 $s,r$。同一胞可支付的全部点对，$k_{xy}\lesssim\sqrt\epsilon\,\ell_D$，且都在 $(D/2)^2$。若 (4) 次行条件有只读 $\delta$ 的常数，则费用至多 $C_\delta\sqrt\epsilon\,m$。

## 选中胞的嵌套计数

每个 $D$ 交给其本网中最近的、含 $D$ 且 $\tau\ge c_*\delta$ 的祖先 $P(D)$，允许自身。因前述共同选网，
$$
                         s_D\le s_{P(D)}\lesssim r .
$$
若两枚选中胞 $D_1\supset D_2$ 交给同一祖先，则 $s_1\lesssim r_2$，两心相距至多 $C s_1$。以第二个见证为心，
$$
         K_{s_2}(x_2)\le 2K_{r_2}(x_2)
                           \lesssim K_{s_1}(x_1).
$$
第一步用 (6)，第二步逐档移至大固定倍，令每个球含到原球，用 $\ell$ 的同倍近心比较。因而 $\ell_{s_2}(x_2)\lesssim \ell_{s_1}(x_1)$。另一方面，从 $s_2$ 至 $s_1$ 前的全部档，除末端固定档数外，$\tau_u(x_2)<\delta$，由第一次达到的 $r_2$。每一低荷步在 $h_{x_2}(v_u)$ 的对数上至多增长 $C\delta^2$，用逐层展开 (3) 后的同盒估计。由 $\ell_u(x_2)\asymp g_u L_u(x_2;v)/h_{x_2}(v)$ 和滑动下幂，取 $\delta$ 足够小，得
$$
         \ell_{s_2}(x_2)\gtrsim
             (s_1/s_2)^{\alpha/2}\ell_{s_1}(x_1)
                \qquad (\alpha>1/2\text{ 为滑动下幂}).
$$
所以同一祖先名下的选中胞链长有界。对顶胞 $P_0$，那些 $D\subseteq P_0$ 而 $P(D)$ 严格大于 $P_0$ 的全交给同一处。按不交子胞和支付 $C p_{P_0}$。其余支付
$$
     C\sum_{P\subseteq P_0,\ \tau_P\ge c_*\delta} p_P
                       \lesssim_\delta p_{P_0}
$$
由预算 (2)。这就验证 (4) 的条件。先送 $\epsilon$ 再送 $\delta$ 得 (2)。只要求 $D$ 的见证有一张同时覆盖两档的网，若第二档改用无关的邻网，这里的嵌套计数未必适用。
