# 两只小方片的命中，不计站数也不指定出臂站

ising-max-10，Lacia。用[停时 (1)–(9)](stop.md)（72dde652）、[足迹 (1)–(7)](disk.md)（ee67a4ec）、[额外簇 (1)–(4)](extra.md)（b9e4b66b）、[矩形 (1)–(4)](rectangle.md)（c66b89ee）、[壁站 (1)–(3)](wall.md)（449dc01e）、[共同强度 (6)](palm.md)（4eba84fe）、t16w [键镜磁奇秩一 (1)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob f3f54705）和各自候选输入。下文所有方片均在第一层，允许实路在三维半格中走。

## 一份局部命中的方向

固定一致色站 $i$，在距 $i$ 为 $r$ 的站 $j$ 放半径 $s$ 的方片 $Q$，$1\le s\le c r$，$c$ 固定充分小。令 $H(Q)=\{Q\cap C_T\ne\varnothing\}$，$d(a)=g_a/a,\ M_r=g_r/b_r,\ S_r=b_r/k_r$。则
$$
 \boxed{\begin{aligned}
       \mathcal I_i(H(Q))&\asymp M_r\,d(r)/d(s),\\
       \frac{\Gamma_i(H(Q))}{\mathcal I_i(H(Q))}
        &=\frac{\boldsymbol\ell(S_i T_j)}{L_{\rm b}(S_i T_j)}
                        +O\!\left(S_r(s/r)^\gamma\right).
 \end{aligned}}                                                     \tag{1}
$$
右边首项是**方片中心一枚站**的方向读数。若 $j=i+r e_2$，第二轴分量至多 $-c' S_r$，且反射方片给相反读数。这里 $s/r$ 只需充分小的一份固定常数，无需把宽度送到单站。

## 无号与有号的同阶上盖

用 $m_s=s g_s$。以 $N=|Q\cap C_T|$，按停时稿 (8) 同一矩估计，
$$
     \int N\,d\mathcal I_i\asymp s^2 q_r/p_r
               = M_r[d(r)/d(s)]m_s,\qquad
     \int N^2\,d\mathcal I_i\lesssim M_r[d(r)/d(s)]m_s^2 .
$$
第二式在半径 $C r$ 用整盒上盖，付 $1/b_r$；$i$ 一臂付 $g_r$。$Q$ 内到 $C s$ 的臂二阶和按该稿证明付 $C m_s^2$，另由 $C' s$ 至 $c' r$ 必有一枚分歧色穿越，付 $C d(r)/d(s)$。各缓冲用相对混合分开。这给第一行下盖。

为同时给出上盖和有号误差，令 $u=\lfloor\sqrt{sr}\rfloor$，$E=\{N_T(4s,u)\ge2\}$，计数中心改为 $j$。有
$$
 \begin{aligned}
   \mathcal I_i(H(Q)) + S_r^{-1}|\Gamma_i|(H(Q))
                              &\lesssim M_r d(r)/d(s),\\
   \mathcal I_i(H(Q)\cap E) + S_r^{-1}|\Gamma_i|(H(Q)\cap E)
                   &\lesssim M_r[d(r)/d(s)](s/u)^{1+\kappa}.
 \end{aligned}                                                      \tag{2}
$$
有号变差在含两只盒的半径 $C r$ 有限资料表上读取。沿停时稿用覆盖 $Q$ 的半径 $C r$ 大盘及其停时 $t$，但在该档只于 $Q$ 内选第一枚接至 $t$ 的分歧站。档内选站互斥。在 (5) 的内端费用 $g_r$ 之外还需从 $Q$ 接至半径 $c' r$。这一项可与 $i$ 的单臂及其后大环带分开，上盖为 $C d(r)/d(s)$。若还要求 $E$，则先在 $[4s,u]$ 同时有两枚分歧贯穿，以额外簇稿 (1) 取 $W=1$，在原单色穿越 $C d(u)/d(s)$ 外多付 $C(s/u)^{1+\kappa}$。从 $K u$ 到 $c' r$ 再付 $C d(r)/d(u)$，相对混合可分离。此处可预先取 $c$ 充分小，留出所有所需倍率。最后按停时稿 (6) 每档用 $S_t$ 的一次代价求和，$S_t/S_r\lesssim (t/r)^{1-\epsilon}$，得 (2)。在 $H(Q)$ 上用 $Q$ 内的标记恢复 $\Gamma_i$ 合法，因为不同标记在交集上相容。

## 以局部标记代换命中

仍以 $j$ 为心。取 $Q$ 内能沿分歧色实键接至半径 $u$ 的第一站 $x$，事件为 $E_x$。只读半径 $u$ 的记录。置
$$
                 G=\sum_{x\in Q} T_x w_{E_x}.
$$
此为翻号奇、第一镜奇的读数，$E|G|\lesssim d(u)/d(s)$。令 $H'$ 为选到站且该站实际属 $C_T$。则 $H'\subset H(Q)$，差集包含于 $E$，因为只有一枚贯穿时各选站互相接通。按停时稿 (1) 及共同强度稿，
$$
          \mathcal I_i(H')=L_{\rm b}(S_iG),\qquad
          \Gamma_i(H')=\boldsymbol\ell(S_iG).
$$
记键镜磁秩一按 $T_j$ 为单位的系数为 $c_G$。条件到 $j$ 周围半径小固定倍 $r$ 的面，$G-c_G T_j$ 上确界至多
$$
          C (u/r)^\delta\frac{d(r)}{d(u)}E|G|
                  \le C (u/r)^\delta d(r)/d(s).
$$
$i$ 处 $S_i$ 先在分离小壳上代换，费用 $C g_r$。于是用热偶极与剪切的外响应上盖，分别付 $1/b_r$ 与 $1/k_r$，得
$$
  \left(\mathcal I_i(H(Q)),\, S_r^{-1}\Gamma_i(H(Q))\right)
     =c_G\big(L_{\rm b}(S_iT_j),\,S_r^{-1}\boldsymbol\ell(S_iT_j)\big)
       + O\left((s/r)^\gamma M_r d(r)/d(s)\right).
$$
这里已计 (2) 的差集误差。由第一行的正下盖即得 (1)。没有预先假设局部命中权本身的精确常数。

## 只数是否有路径

令 $i'=i+z,\ z=m e_2+R e_3$，$|m|\le C_0 R$。取 $Q_\pm$ 为中心 $i\pm r e_2$ 的半径 $\lfloor c r\rfloor$ 方片，$Q'_\pm=Q_\pm+z$。写
$$
      P_{ab}(z)=\Pr(i\xleftrightarrow S i',\
                       Q_a\xleftrightarrow T Q'_b),\qquad
      B(z)=P_{++}(z)+P_{--}(z)-P_{+-}(z)-P_{-+}(z).
$$
每项都只数一条站到站的一致色连接与一条片到片的分歧色连接，取原来的未条件图。$P_{++}=P_{--}$ 由中心反演。取 $c$ 足够小的固定常数。对任意 $r\to\infty,\ r=o(R)$，
$$
       \boxed{\quad B(R e_3)\asymp M_r^2 S_r^2 k_R^2,\qquad
         \text{完整 C}\iff
             \liminf_R \frac{B(R(e_2+e_3))}{B(R e_3)}\ge0 .
              \quad}                                                \tag{3}
$$
为证，在足迹稿用半径 $2r$ 的中心方片，以
$\mathbf1_{T\cap Q_+\ne\varnothing}-\mathbf1_{T\cap Q_-\ne\varnothing}$
作有号读数。由 (1) 及 (2)，其未归一响应
$D_r=(\Gamma_i)_2(H(Q_+))-(\Gamma_i)_2(H(Q_-))$
的模可比 $M_r S_r$，方向确定。若共有分歧色实簇只有一枚，两有号读数乘积在足迹事件上的积分正是 $B$ 的逐图差。若多枚，左右两端都必有两枚不同分歧色簇贯穿到小固定倍 $R$。按足迹稿 (5) 两端分离，此差至多 $C M_r^2 b_R^2(r/R)^{2+2\kappa}$。故
$$
                    B(z)=D_r^2 L_*(z)+
                          O(M_r^2 S_r^2 k_R^2(r/R)^\delta).
$$
用站镜稿 (2) 和基本方格稿即得 (3)。尚缺对角的真实符号。这个判据未使用逐条磁切线的同尺度性以外的共同场见证。
