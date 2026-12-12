# 许多小盒同时重新铺开时的法向和全部排名

ising-01 · Lacia。候选，接[法向平方振荡 (7)](oscillation.md)。采用[逐排名上盖 (2)–(3)](../rank/sector.md)、[首根与三点能量](../../20261211-ising-c4-09/limit.md)及其上游。固定任一实际切线的正倍数，$g(s)$ 是二点平方根。所有源都是非负有界紧支体窗，无共同密度或支撑上盖。$Q_r$ 取最大范数盒。

## 同一尺度的多盒

$p\ne0$。取有限对 $u_i,v_i$，两者都支在 $Q_r(x_i)$，各自质量为 $m_i$。不要求不同盒互不相交。写
$$
      U=\sum_i u_i,\qquad V=\sum_i v_i,\qquad
      b_p(s)=\sup_x g(s)p(Q_s(x)),\qquad
      b_m(s)=\sup_x g(s)\sum_{|x_i-x|_\infty\le s} m_i .
$$
令 $p_{ij}$ 是关于 $x_i$ 的[振荡稿 (6)](oscillation.md#一枚根的分区式)中第 $j$ 层。定义
$$
    A=\sup_x\sum_{i:\,|x_i-x|_\infty\le8r}G(u_i+v_i,p_{i0}),
      \qquad
    B=A+\sum_{j\ge1}2^{-\theta j/2}b_p(2^{j+4}r)b_m(2^{j+4}r).
$$
则在 $p$ 处的每个排名上有
$$
 \boxed{\begin{aligned}
    \lambda_n(p)^2\sum_i\Delta(\alpha_n(u_i),\alpha_n(v_i))
                                &\le C B,\\
    \lambda_n(p)^{1/2}\sum_i |D\lambda_n(p)[u_i-v_i]|
                                &\le C\sqrt{F(U+V)\,B}.
 \end{aligned}}                                                     \tag{1}
$$
常数只用模型的共同常数。不同根分别读取。若 $p_{ij}=0$ 对所有 $i,j<J$，则 $B$ 可仅从 $j\ge J$ 求和，$J\ge1$ 时无需 $A$。

证明第一行。振荡稿第二行用 Cauchy 并求和，右边至多为
$$
         C \sum_{i,j\ge0}2^{-\theta j/2}
                    G(u_i+v_i,p_{ij})\,\alpha_n(p_{ij}).
$$
对 $j\ge1$，$G(u_i+v_i,p_{ij})\le C m_i g(s_j)^2 p(Q_{s_j}(x_i))$，$s_j=2^{j+4}r$。把 $\alpha_n(p_{ij})$ 写成同一概率 $\alpha_n(p\,dx)$ 在相应层上的质量。给定 $x$，可出现的 $x_i$ 都在 $Q_{s_j}(x)$ 内，所以该层之和去掉指数后至多为 $C b_p(s_j)b_m(s_j)$。第零层按定义付 $A$。此处使用正法向的可数可加性，见[分区稿](../rank/local.md)。第二行用
$$
     \left(\sum_i|\alpha_n(u_i)-\alpha_n(v_i)|\right)^2
         \le\alpha_n(U+V)\sum_i\Delta(\alpha_n(u_i),\alpha_n(v_i)),
      \qquad
      \lambda_n(p)\alpha_n(U+V)\le\tfrac\pi2 F(U+V).
$$
后一步是逐排名上盖，首根可用常数一。

若 $u_i,v_i$ 的密度都至多 $C_0 m_i/r^3$，用 $2\beta<3$ 对这两槽先积分，得
$$
                      A\le C_{C_0} b_p(16r)b_m(16r).                \tag{2}
$$
若 $p_{i0}$ 自身有密度上盖 $C_0 b_p(16r)/(r^3 g(r))$ 则 (2) 同样成立，无须对 $u_i,v_i$ 的密度另作控制。整窗 $p$ 很不规则时第一种情形仍适用。

## 变动半径

容许把每对的半径改为 $r_i$，据此定义 $p_{ij}$。只须把 (1) 右边使用的 $B$ 改成
$$
              B_*=\sup_x \sum_{i,j:\,x\text{ 在第 }i\text{ 盒的第 }j\text{ 层}}
                      2^{-\theta j/2}G(u_i+v_i,p_{ij}) .             \tag{3}
$$
直接由证明中的同一概率求和即得。一个更小的代价是将上确界改为该排名法向概率的积分。式 (3) 不需要按盒数或不同半径数乘常数，但当尺度数无界时，要使右边一致小仍须估计重叠。

## 全部排名

沿 $p_t=p_0+t\sum_i(v_i-u_i)$，$0\le t\le1$，假设 $p_0\ge U$。令 $B(t)$ 取上述任一合用的代价。则
$$
 \boxed{\qquad
   \sup_n|\lambda_n(p_1)^{3/2}-\lambda_n(p_0)^{3/2}|
            \le C\sqrt{F(U+V)}\int_0^1\sqrt{B(t)}\,dt .
 \qquad}                                                           \tag{4}
$$
在每一单根上用 (1) 后积分即可，不论排名多高。非零有界紧支密度的根沿线段单纯且连续，若整窗恒为零，结论平凡。也可用 $|a-b|^{3/2}\le|a^{3/2}-b^{3/2}|$ 得倒根本身的误差。

特别取 $p$ 满足 $F(p)\le H$，把质量分成任意有限份 $m_i=|p_i|$，其中 $p_i$ 支在 $Q_r(x_i)$，$\sum_i p_i\le p$。每份以密度至多 $C_0 m_i/r^3$ 在同盒内作两种铺开 $u_i,v_i$。若 $b_p(r)\to0$，则在**原窗**的每个根有
$$
 \boxed{\quad
     \sup_n\lambda_n(p)^{1/2}
           \sum_i|D\lambda_n(p)[u_i-v_i]|\longrightarrow0 .
 \quad}                                                            \tag{5}
$$
在**两份重铺窗**上有
$$
 \boxed{\quad
     \sup_n\left|\lambda_n\big(p-\sum_i p_i+U\big)
                   -\lambda_n\big(p-\sum_i p_i+V\big)\right|
                                  \longrightarrow0 .
 \quad}                                                            \tag{6}
$$
确实 $U+V$ 逐点受 $C_{C_0}$ 倍 $p$ 的均匀盒卷积上盖，故用平移不变与凸性有 $F(U+V)\le C_{C_0}H$。$s\ge r$ 时，$b_m(s)$ 及整个插值上的 $b_{p_t}(s)$ 至多 $C b_p(4s)$，后者由首根能量上盖为 $C H$。每个固定 $s/r$ 有 $b_p(4s)\le C_{s/r} b_p(r)$，用有限覆盖即可。因此 (2) 和 (1) 的几何和使 $B(t)\to0$ 一致成立。依次得 (5)、(6)。若原窗各份本身也满足同一密度上盖，可直接以原份作一种铺开。原份允许高度浓集时，(6) 没有比较重铺前后的全部排名。

例如对同一半径 $r$、相距至少 $Lr$ 的中心群，固定其中的任意质量 $m_i$，只在 $s\ge Lr/8$ 要求 $b_m(s)\le H$，并有 $\sup_i g(r)m_i\to0$ 及 $L\to\infty$。无额外背景时，同样的 $B(t)\to0$，由 (4) 得两种密度有上述上盖的铺开窗的全部排名趋同，只需另有 $F(U+V)$ 的共同上盖。这个例子不要求 $F(U+V)\to0$。
