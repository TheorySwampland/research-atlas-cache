# 把严格差定位到公共高度，扣除后保留全部有号方向序

Lacia，ising-max-04（t180）。候选。接本批[一枚有效根 (1)–(4)](proxy.md)、[点磁化扣项 (1)–(4)](regularpart.md)及[正方向 (1)–(3)](positive.md)（d06c00b8）。另用 09 [精确可加长度 (1)](../../20261211-ising-c4-09/projection/essential.md)（7647bac4）、[局部等高面 (4)](../../20261211-ising-c4-09/projection/profile.md)（76ae8bb2）、[截顶剂量 (2) 的证明](../../20261211-ising-c4-09/projection/axis.md)（33b250bf）、[同窗上盖 (4)](../../20261211-ising-c4-09/projection/common.md)（35993015）及本端[单调权](budget.md)（4daceb07）。可不假设原有源方向满足厚环小量。下面先从一枚辅助方向的实际磁谱得到严格差，再按同一根上的二阶变分转给原方向。

## 结论

用一枚有效根稿的全部前提。特别 $m_U\asymp1$，$a_U=t f_U|_B$，$\operatorname{diam} B\to0$，$v_U=f_U|_P$、$J(v_U)\asymp1$，$t=o(T)$，$\sigma=\log(M(\exp T)/\rho)=o(t)$，真格首根比最优。取该稿 (1) 中任一半径 $r$。$\chi_U$ 为 $Q_{4r}$ 内相隔固定比例的点对在 $v_U$ 处的共同核高度。置
$$
   \beta_U=m_U\chi_U,\qquad
   C_U(x)=\frac{D_{x a_U}^2 J_U(v_U)}{2m_U},\qquad
   \nu(x)=\frac{D_{x a_U}F_U(f_U)}{D_{a_U}F_U(f_U)} .
$$
$\nu$ 是两侧在格上的共同概率。则有统一 $c>0$，任意实有号原格权 $|x|\le1$ 一致满足
$$
 \boxed{\begin{aligned}
        &\liminf_n(\beta_W-\beta_Z)\ \ge\ c,\\
        &0\ \le\ C_Z(x)-\beta_Z\nu(x)^2+o(1)
                       \ \le\ C_W(x)-\beta_W\nu(x)^2+o(1).
 \end{aligned}}                                                     \tag{1}
$$
两行同时给出所有有号权的严格项
$C_W(x)-C_Z(x)\ge c\nu(x)^2-o(1)$。若另有原方向的厚环小量，就可在第二行同时换用 $\langle x,G_U x\rangle_\nu$。新方向可以大于 $t f_U$ 甚至大于 $T f_U$，因此不能在它上面直接套 09 共同删法稿末段。

## 新方向单独逼近边界

取一枚有效根稿 (2) 的 $b_U$，$d_U=(1+o(1))m_U$。先取任意共同子列，令两场 $m_U,\beta_U$ 均收敛，用上标 $*$ 表极限，均在正的紧段内。大侧方向磁谱的正顶趋于 $\beta_W^*$ 的说法只指**极限谱**。用 09 精确可加长度 (1)，有 $b'_W\le b_W$，
$$
      D_{b_W-b'_W} J_W(v_W)=o(1),\qquad
                 R_{v_W}(b'_W)\to1/\beta_W^* .
$$
$b'_Z=b'_W/\rho$。$h_i(v_U)$ 在两场于该支撑两面可比，故小侧也只缺 $o(1)$ 一阶磁权。将小侧底表和方向均乘 $\exp(-\sigma)$，记为 $\bar v_Z,\bar b'_Z$。此时小侧方向磁谱的极限仍为 $m_Z^*\delta_{\beta_Z^*}$。

最后一点需说明。两侧各自的 $\sup_i D_{b_U}\log h_i(v_U)$ 及全尺度两份势有上盖。故对 $v'\le v_U$，$s$ 在共同小正段时 $h_i(v'+s b_U)\lesssim h_i(v')$，用[三阶余项 (4)](defect.md)（303270a3）的延拓证明，两份势在底表包含下准单增。先删掉一阶磁权 $o(1)$ 的位置，这段的磁荷差至多同倍 $o(1)$。再从 $v_Z$ 退到 $\bar v_Z$，带新方向的磁荷差至多
$$
          C[J_Z(v_Z)-J_Z(\bar v_Z)]=o(1)
$$
由 09 截顶剂量稿 (2) 证明中的共同盒选择。方向同退只改 $s$ 一个趋一倍数。这样在共同小段上不改变磁谱的极限，所有谱有共同上盖，故极限相同。

任取 $0<s<1/\beta_W^*$，充分晚时 $u=v_W+s b'_W$ 严格根前。虽然向下退步 $\exp(-T)u$ 未必落到 $v_W$ 以下，仍有
$$
            \boxed{\qquad J_W(e^{-T}u)\le C_0 ,\qquad}             \tag{2}
$$
常数不读 $s$。事实上 $u-e^{-T}u\ge a_W$，因 $a_W\le t v_W,\ t=o(T)$。在 $P$ 的宿主单位以 $\psi'(\xi)\asymp(1+\xi)^{-2}$ 的单调权作超模比较，
$$
 \begin{aligned}
   \psi(J_W(u))-\psi(J_W(e^{-T}u))
      &\ \ge\ \psi(J_W(u))-\psi(J_W(u-a_W))\\
      &\ \ge\ \psi(J_W(v_W))-\psi(J_W(v_W-a_W))\ \gtrsim\ 1 .
 \end{aligned}
$$
单位如须使用固定倍宿主二点根，两端同时乘该因子。末项用 $J_W(v_W)\lesssim1$ 及 $D_{a_W}J_W(v_W-\theta a_W)\gtrsim m_W$，后者由沿删除的有界对数导数。$\psi$ 的上端有限，遂得 (2)。

由同窗上盖，$J_Z(\bar v_Z+s\bar b'_Z)\le C_1$。此表也严格根前，因是 $u/M(e^T)$。每个较大的固定 $s'<1/\beta_W^*$ 也如此，故小侧的实际方向正倒根顶上极限至多 $\beta_W^*$。小于此端以前积分实际正谱得
$$
                m_Z^*\frac{s}{1-s\beta_Z^*}\le C_1
                                  \quad(0<s<1/\beta_W^*).
$$
送到上端，$\beta_W^*-\beta_Z^*\ge m_Z^*/C_1$。这给 (1) 首行，即使 $\ell_r/t\to\infty$ 亦然。

## 原方向与新方向混合

在任一侧，令 $\mu_a=h_i(v)\,da(i)$，$\mu_b=h_i(v)\,db(i)$。除一枚有效根稿的双 $b$ 式外，还有
$$
        \iint |k_{ij}(v)-\chi|\,d\mu_a(i)d\mu_b(j)\to0 .            \tag{3}
$$
的确在点磁化扣项 (3) 取 $i$ 为起点，$j$ 按 $b$ 积分，所需的局部和仍由一枚有效根 (3) 支付。坏对用 $a+b$ 作原方向，它受 $v$ 支配，逐点势有上盖，低荷条件只读底表。此处未用原方向的 $\mu_a$ 在更内层的厚环小量。

为使法向精确配平，令 $\widetilde b_U=b_U D_{a_U}F_U(f_U)/D_{b_U}F_U(f_U)$，因子与场无关且为 $1+o(1)$。取有号方向 $x a_U-\nu(x)\widetilde b_U$，在该侧全表首根上恰为切向。按 09 局部等高面 (4) 对 $a_U+\widetilde b_U$ 应用，两种变动在重叠处按这份方向的格密度加权平均。该和仍不超过 $v_U$，沿它有固定可加长度，取两方向各自长度小者的一半并用首根凸性即可。$D_{a_U+\widetilde b_U}J_U(v_U)=(2+o(1))m_U$。于是展开二次式，用
$$
     \frac{D_{x a_U}D_{\widetilde b_U}J_U}{2m_U}
                           =\beta_U\nu(x)+o(1),\qquad
     \frac{D_{\widetilde b_U}^2J_U}{2m_U}
                           =\beta_U+o(1)
$$
即得 (1) 次行。第一式按 (3) 及 $h_i(v_U)da_U/m_U$ 与 $\nu$ 推到格上的密度比 $1+o(1)$，第二式用双 $b$。
