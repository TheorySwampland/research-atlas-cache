# 整窗法向在任一外环的逐点两面式

ising-max-04（t180），Lacia。候选，与 09 直联合攻。接 09 [边层 (1)–(6)](../../20261211-ising-c4-09/projection/rim.md)、[外扩 (1)–(3)](../../20261211-ising-c4-09/projection/advance.md)、[幂段 (1)–(3)](../../20261211-ising-c4-09/projection/span.md)（702a92c0），本端[固定旧角 (1)–(4)](freeze.md)、[两点式 (1)](joint.md)、[一层 (1)](moment.md)（f2248b16）。采用 09 的建议在旧角下比较两个顶向量，用于上盖。下盖需另用正系数消去余谱。

## 不截断读数所在的整窗

取题定实际磁切线任意正单位。$v$ 是非负有界紧支体窗。以 $F(v)=1$ 归一，记
$$
       f_r=v|_{Q_r(o)},\quad F_r=F(f_r),\quad
       p_r=\lim_{l\downarrow F_r}(l-F_r)J(f_r/l),\qquad
       z_r=g_r p_r,\qquad \alpha_v(x)=D_x F(v).
$$
给定 $0<d\le1/2$，设 $\lambda_2(v)\le1-d$，$F_s\ge1-d^2/100$。对 $R\ge2s$、$R\le |x-o|_\infty\le 2R$ 取
$$
        k=v|_{Q_{R/8}(x)},\quad h_x(k)=D_xJ(k) .
$$
则
$$
         \boxed{\qquad
          \alpha_v(x)\asymp_d p_R g_R^2 h_x(k) .
         \qquad}                                                   \tag{1}
$$
没有在左端将 $v$ 截短。允许 $x$ 不在源上、$k$ 为空、或外部延伸到任意远。$R/8$ 亦可换为任意小于 $1/4$ 的固定正倍，常数相应改变。$\alpha_v$ 在整体倍乘窗时不变；未归一时 (1) 的 $p_R,k$ 均须按 $v/F(v)$ 计算。

特别地对任意非负有界紧支体标 $a$ 支在上述外环，有
$$
 \begin{aligned}
      &D_aF(v)\ge c_d p_Rg_R^2 |a|,\\
      &F(a)\le1\quad\Longrightarrow\quad
             D_aF(v)\le C_d z_R(g_R|a|)^\theta,\qquad \theta>0 .
 \end{aligned}                                                      \tag{2}
$$
上盖用有限个半宽 $R/32$ 的小盒覆盖，对其中每份 $a_i$ 将 $k$ 换成以该盒心为心的半宽 $R/4$ 窗。它与 $f_s$ 不交。由两份排名前缀，该窗 $F\le1-3d/4$。按 09 边层 (3) 及球质量上盖，得 (2)。下盖用 $h_x(k)\ge1$。

## 固定点附近的一份角

记 $h=v-k$，$u=f_{4R}-k$。$Q_{R/4}(x)$ 与 $Q_s(o)$ 不交，故其限制倒根至多 $1-3d/4$。先证
$$
                 \Gamma_{xh}(k)\le C_d g_R h_x(k).               \tag{3}
$$
对 $y$ 在 $h$ 中，$l=|y-x|_\infty\ge R/8$，在半宽固定倍 $l$ 的宿主用两点式，
$$
             \Gamma_{xy}(k)\le C g_l^2 h_x(k)h_y(k).
$$
在 $l\le 2R$ 部分，对 $h$ 的相应限制 $b$ 用 09 边层 (3)；因 $F(b)\le1$，$|k|+|b|\lesssim1/g_R$，所以 $D_bJ(k)\le C_d/g_R$。在 $l>2R$ 时，$y$ 附近固定比例 $l$ 的盒中 $k=0$，$g_l J(k)\le C_d$ 由单腿正分式及质量界。用一层估计得到 $h_y(k)\le C_d$。每个二幂环支付 $C_d g_l$，滑动幂使和至多 $C_d g_R$。这证得 (3)。不可以直接用 $q_x(k)$ 上盖本式，局部二点势可以任意大。

## 先算一枚同底窗的极点

置 $r=4R$，$\eta=1-F_r$，$z=z_r$。09 外扩 (1)–(2) 给
$$
       p_r\asymp_d p_R,\qquad z\asymp_d z_R,\qquad
                     0\le\eta\le C_d z,\qquad z\le C.             \tag{4}
$$
在固定旧角稿用间隙参数 $d/2$，有 $\eta\le d^2/100$。令 $U=k+t_* u$，$F(U)=1$，$1\le t_*\le1+C_d\eta$。另有 $\lambda_2(U)\le t_*(1-d)\le1-d/2$，用 $t_*-1\le\eta/(d/2-\eta)$。记 $p(U)$ 为其倒剂量首留数。则
$$
                              p(U)\asymp_d p_r .                   \tag{5}
$$
确实取 $n=\lceil C_d'(1+\log_+(1/z))\rceil$，常数充分大。对 $U$ 和 $f_r$，由径向单腿正分式
$$
        2p(b)F(b)^{2n}\le [t^{2n+1}]J(tb)
           \le 2p(b)F(b)^{2n}+|b|(1-d/2)^{2n}.
$$
两份质量均至多 $C/g_R$。$f_r\le U\le t_* f_r$ 把两份系数夹到 $t_*^{2n+1}$ 以内。$t_*^{2n+1},F_r^{-2n}$ 由 $\eta\le C_d z$ 一致有界。为使下盖中的余谱相对于 $p_r F_r^{2n}$ 小，直接用 $(1-d/2)/F_r\le1-cd$，取 $C_d'$ 足够大即可。故有 (5)，包括 $z$ 极小时的相对下盖。

由于 $k$ 没有随 $u$ 一同放大，对 $U$ 用 09 边层 (2) 的近点公式恰好读出原来的 $h_x(k)$。又 $g_R J(k)\le C_d$，遂有
$$
          D_x F(U)\asymp_d z g_R h_x(k).
$$
在固定旧角稿的记号下，截短后的首原子 $p'$ 与此量双向可比，因为 $D_{t_*u}F(U)\ge1-F(k)\ge d/2$。同理原来的首原子 $p\asymp_d D_xF(v)$。

## 压低余谱

上盖直接由固定旧角 (3)、(3)–(4) 得
$$
             p\le 2p'+C_d\eta\,g_R h_x(k)\le C_d z g_R h_x(k).
$$
误差可以与所求主项同阶。下盖改用固定旧角 (4)，取 $m=\lceil A_d(1+\log_+(1/z))\rceil$，
$$
        p\ge ((1+\mu)/2)^m p'-(1-d/4)^m C_d g_R h_x(k),
              \qquad \mu=1/t_* .
$$
由 $\mu\ge1-4\eta/d\ge1-d/25$，两底数的比固定离开一。选 $A_d$ 足够大，第二项至多为第一项的一半。选定后由 (4) 知 $((1+\mu)/2)^m$ 有一致正下界。证得 (1)。

本页只用单场孤立，未用跨场平台。若另有 09 幂段 (1) 的条件，则在该稿 (2) 的范围内 $z_R$ 可换成 $1-F_R$，这里 $F_R$ 要按未将整窗调至一以前的同一口径读取。只需先将幂段应用于未归一表，最后在 (1) 中使用 $p_R(v/F(v))=p_R(v)/F(v)$。幂段的最小盒若只到 $1-d/4$，可按 (2) 固定次数扩半宽达到本页的 $1-d^2/100$，只要总余量足够小。
