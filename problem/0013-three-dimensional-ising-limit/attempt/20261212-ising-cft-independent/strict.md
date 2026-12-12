# 严格的热响应和磁化凹性

取[真实温度窗](massive.md)、[带场投影](strip.md)和[有序热差](response.md)的候选输入。以下 $J=\beta_c+\kappa\lambda_R/(3R^3)$，$h=s u_R/R^3$。在 $\kappa$ 任意实紧段、$s$ 正紧段，有
$$
         \boxed{\quad
          \partial_\kappa m_X(\kappa,s)\ge c>0,\qquad
                 -\partial_s^2 m_X(\kappa,s)\ge c>0 .
                         \quad}
 \tag{1}
$$
在任意 $\kappa<0$ 的紧段上，零场磁化率满足
$$
                  \partial_\kappa\partial_s m_X(\kappa,0)\ge c>0.
 \tag{2}
$$
此外给出小距离上的能量二点双侧估计。全程不假设 D。以下 $r$ 为物理单位的小比例对应的格点步数，允许在充分大常数至 $\epsilon R$ 之内变化。

## 两键

对任意实温度紧段、$s\ge0$ 在紧段内，任意两键起点距 $r$，有
$$
             \boxed{\qquad
                 \operatorname{Cov}(A_e,A_f)\asymp p_r^2 .
                      \qquad}
 \tag{3}
$$
零场允许取正相。上盖用[键投影 (1)](strip.md)在两个互不相邻小盒。先撤去距两端至多 $C_*r$ 范围内的磁场，$C_*$ 为固定充分大数。其余非负场接到正鬼，按偶读数可把正鬼当作自由鬼。以 $e,f$ 两起点为心各取半宽 $0.49r$ 的盒，或按需要趋近 $r/2$。各取两内点，一枚在连线上靠近对方，另一枚在连线背侧，使前两点的距离为 $\delta r$，其余跨盒距离至少 $c r$。各点固定比例留在盒内，比例可依赖 $\delta$。用[内点二点](local.md#图表内二点)，靠近项不小于 $c q_{\delta r}$，其余均与 $q_r$ 可比。先取 $C_*$ 充分大，$\epsilon$ 充分小以容纳这些图表，再取固定 $\delta$ 充分小。于是两对磁点的[行列式](cell.md#行列式的来源)至少 $c q_r^2$。两枚盒先后用[热键 (1)](response.md)，每次以另一盒的磁对或键作外部导数，得到 $c' p_r^2$。由[补场 (4)](strip.md)恢复场的损失至多 $C p_r^2\omega_r$，缩小 $\epsilon$ 即得 (3)。所用常数与温度、磁场在所述范围内的选择无关。

相同构形只对一盒用热键比较时也得零场的 $\operatorname{Cov}(A_e,\sigma_x\sigma_y)\ge c p_r q_r$，其中 $x,y$ 可各在一枚小固定比例体盒内。令 $r$ 是固定小比例的 $R$。在零场升温无限态中，实际的 $\partial_\kappa\partial_s m_R$ 为
$$
          \frac{u_R^2\lambda_R}{3R^6}
                      \sum_{x,y}\operatorname{Cov}(A_e,\sigma_x\sigma_y)
                         \quad\text{再求和三个键方向}.
$$
由[升温展开 (1)](gas.md)及平移，对全表取导数可以绝对求和。GKS 使其余项非负，得 (2)。

## 一键一磁点

现在 $s>0$ 取正紧段。写 $m=\langle\sigma_0\rangle$，则 $m\asymp g_R$。下盖可在给定正场以下的一段对[小壳磁化率](massive.md#从胞均值回到点)积分，因该局部下盖在 $0<s\le s_1$ 一致。若 $s=0,\kappa$ 在降温正紧段且取正相，同一比较成立。对距键起点 $r$ 的站 $x$，
$$
                \operatorname{Cov}(\sigma_x,A_e)\asymp g_R p_r.
 \tag{4}
$$
在半宽 $(1-\delta)r$ 的盒撤场，各站磁化仍在 $[c g_R,C g_R]$。确实撤场的改变量由局部二点行和至多 $C r^3 q_r/(R^3g_R)=O(g_R (r/R)^{3-2\beta})$。在盒内取 $a$ 距 $x$ 为 $2\delta r$，$b$ 在另一侧，均在固定严格内区。未截断二点在撤场图中仍由零场更弱齐次模型给下盖，内区上界也由[正壁小盒](magnetic.md#小盒与边界费用)分别投影取得。故先取充分小 $\delta$，
$$
   G(x,a)m_b-G(x,b)m_a\ge c q_r g_R .
$$
把 $x$ 和自由鬼作为外键两端。用行列式与[热差 (1)](response.md)得撤场后的下盖。上盖可对盒内分离磁对用 GHS，
$$
       0\le \operatorname{Cov}(\sigma_a\sigma_b,\sigma_x)
                    \le m_a C_{bx}+m_b C_{ax}\le C_\delta g_R q_r .
$$
[补场 (4)](strip.md)的误差至多 $C p_r g_r\omega_r\le C p_r g_R(r/R)^{3-2\beta}$，故 (4) 成立。无限正相可在所有上述比较中由正盒耗尽。

$\partial_\kappa m_R$ 的物理系数为 $u_R\lambda_R/(3R^3)$。对固定一小壳求和，(4) 和 GKS 给 (1) 首项，由[延拓 (2)](propagate.md)在正场允许全表求导。降温零场时先积分，得 $M_X(b)-M_X(a)\ge c(b-a)$，也符合[正相磁化率 (1)](susceptibility.md)。

## 一对近腿与一枚较远的磁点

固定 $x$ 距 $i$ 为 $r$，$j$ 距 $i$ 为 $\theta r$，$\theta$ 固定充分小。允许距离在两倍范围内。则
$$
                -\langle\sigma_x;\sigma_i;\sigma_j\rangle
                                    \ge c g_R q_r .
 \tag{5}
$$
先在 $i$ 周围半径 $r/3$ 撤场。对外键 $x$ 至自由鬼，用一次 $c r$ 盒、一次 $C\theta r$ 盒的[相对热差](response.md)比较同一枚 $i$ 处的键，得
$$
      0\le\operatorname{Cov}(\sigma_i\sigma_j,\sigma_x)
              \le C (q_{\theta r}/p_{\theta r})p_r g_R
              \le C' \theta^\gamma q_r g_R.
$$
大盒内的上界正是 (4) 的上盖证明，撤场半径可改为 $r/3$。小盒使用固定内比，故常数不随 $\theta$ 变。末步用[滑动幂 (2)](input.md)。

恢复场时，上式左端的导数为 $\langle\sigma_i\sigma_j;\sigma_x;\sigma_y\rangle$，$y$ 为正在改场的站。若 $u$ 是 $y$ 至三站的最小距离截在 $[1,r]$，绝对值至多 $C_\theta g_r^2 g_u^2$。把三阶展开后在最近两点各取半径 $c_\theta u$ 的小盒，其余点用 $c_\theta r$，每一矩的绝对值都可如此在互离小盒投影，最小格距允许直接用常数。故损失至多
$$
        C_\theta q_r\,r^3 q_r/(R^3 g_R)
                       \le C_\theta' q_r g_R (r/R)^{3-2\beta}.
$$
现在从恢复后的协方差减去 $m_i C_{xj}+m_j C_{xi}$ 即为三阶累积量。两项和至少 $c g_R q_r$，由磁化下盖、零场二点下盖及 $r/R$ 充分小。先取 $\theta$ 小，再取 $\epsilon$ 小，得 (5)。选 $r$ 为固定小比例的 $R$，对两枚动点在所述壳内求和，乘 $u_R^3/R^6$ 得固定正下盖。其余项均由 GHS 同号。用[温度窗](massive.md)导数收敛得 (1) 第二项。

于是若另有 D，则[状态方程 (6)](anomaly.md)的 $F'(u)>0$ 在每个实数处成立，临界磁响应的一阶热斜率也严格为正。正场处仅凭非减、解析两性原不能排除孤立的零斜率。
