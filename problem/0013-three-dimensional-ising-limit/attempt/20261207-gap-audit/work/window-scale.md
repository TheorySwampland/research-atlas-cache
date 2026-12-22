# 在磁化率低谷附近选取四个原磁端的尺度

在三维最近邻、零场、精确临界的无限自由态，记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，$q(r)=G(0,re_1)$，$\chi_R=\sum_{Q_R}G$，$B_R=\sum_{Q_R}G^2$，并置
\[
 H_R=\chi_R/R^{3/2},\qquad P_R=H_R B_R^{1/4},\qquad
 \Pi_R=\max(1,P_R),\qquad S=R/\sqrt{B_R},\qquad
 J=\sum_{r=1}^Rr q(r),\quad t_0=\chi_R/J,\quad \Theta_R=J^3/(\chi_R B_R).
\]

**定理。** 对每个整数 $R\ge1$，仅用截至 $R$ 的轴向两点、$\chi_R,B_R$，可选一个整数 $s$，使
\[
 \max(1,cS/\Pi_R^4)\le s\le\min(R,1+CS\Pi_R^2),\qquad
 \frac{s^3q(s)^2}{B_s}\ \ge\ c\,\Theta_R\frac{B_R}{B_s}\ \ge\ c' P_R^{-4}\frac{B_R}{B_s}.                 \tag{1}
\]
在每个足够大的所选尺度 $s$，任意四个格点 $x_i\in u+Q_{s/64}$（$u$ 为任意平移）均满足
\[
 -U_4(x_1,x_2,x_3,x_4)\ \ge\ c\,q(s)^2 \Theta_R\frac{B_R}{B_s}.        \tag{2}
\]
对两两距离至少 $\epsilon s$ 的四端，三项 Wick 配对之和与 $q(s)^2$ 一致可比，常数可依固定的 $\epsilon>0$。对四个预先固定形状、各自总格权为一、位于上述几何中的宏观分离正窗积分，(2) 除以原宽窗方差的平方也给出 $c_f\Theta_R B_R/B_s$。所有尺度采用相同的窗形。这里的宽窗是任一预定、光滑非负、在某一立方上有正下界的非零体窗，同样取总格权一。

**截去两端。** 以下略写 $H=H_R,B=B_R$。正整数的轴和 $J$ 与含零项的 $\sum_{r=0}^R(1+r)q(r)$ 一致可比，因为 $q(1)>0$。Duminil-Copin–Panis 点态界 (1.13) 和 MMS 给 $\chi_RJ\ge cR^2$，故 $\Theta_R\ge cP_R^{-4}$。MMS 的 $G(x)\ge q(|x|_1)$ 与三维 $\ell^1$ 球壳计数给
\[
 \sum_{r\le R}r^2q(r)^2\le CB,\qquad \sum_{r\le R}r^2q(r)\le C\chi_R .
\]
预先固定充分小的 $c_0>0$ 和充分大的 $C_0$，取
\[
 l=\max(1,\lceil c_0J^2/B\rceil),\qquad m=\min(R,\lceil C_0\chi_R/J\rceil).
\]
对 $r<l$ 的贡献由 Cauchy–Schwarz 上盖为 $C\sqrt{(l-1)B}$。对 $r>m$ 的贡献至多 $C\chi_R/m$，当 $m=R$ 时这部分为零。两端各至多为 $J/4$。故 $l\le m$ 且中间区间保留至少 $J/2$。

令 $W(r)=r^{3/2}q(r)$，在 $[l,m]$ 取 $W$ 的最大值 $M=W(k)$。对任意实数 $v>0$，
\[
 \sum_{l\le r\le m} r q(r)\le M\sum_{1\le r\le v}r^{-1/2}+C\chi_R/v
 \le 2M\sqrt v+C\chi_R/v.
\]
取 $v=(\chi_R/M)^{2/3}$，比较上下界即得 $M^2\ge cJ^3/\chi_R=c\Theta_R B$。另有 $W(r)\le C\sqrt B$，只需在 $\ell^1$ 半径 $r$ 的球内求 $G^2$。特别地 $\Theta_R\le C$、$P_R\ge c$。

**选取窗的真实尺度。** 在 $1\le j\le k$ 中最大化 $W(j)j/k$，以最小的取等点为 $s$。于是
\[
 W(s)\ge M,\qquad s/k\ge M/(C\sqrt B)\ge c\sqrt{\Theta_R}\ge c'P_R^{-2},\qquad
 q(j)\le (s/j)^{5/2}q(s)\quad(1\le j\le s).
\]
由 $J^2/B=t_0\Theta_R$ 和 $k\in[l,m]$ 得 $c t_0\Theta_R^{3/2}\le s\le\min(R,1+Ct_0)$。用 $J\ge c\sqrt R/H$ 即得 (1) 写出的定位，其数值下界来自 $W(s)^2\ge c\Theta_R B$。MMS 的另一侧 $G(x)\le q(|x|_\infty)$ 与 $5/2<3$ 给 $\chi_s\le1+Cs^{5/2}q(s)\sum_{j\le s}j^{-1/2}\le Cs^3q(s)$，这里 $s^{5/2}q(s)\ge q(1)$ 已支付原点。反向比较来自内接的 $\ell^1$ 球。因此 $\chi_s/s^3\asymp q(s)$，任意上述固定宽窗的归一平均自旋方差亦与 $q(s)$ 可比。更一般的最大化权 $(j/k)^\delta$，$0<\delta<3/2$，把 (1) 的下端改为 $c_\delta S/\Pi_R^{2+2/\delta}$。

**交付给四个原端。** 平移后设 $u=0$，在 $s e_1/4$ 附近取半宽 $s/64$ 的辅助盒 $D$（格点取整）。每个 $y\in D$ 到各 $x_i$ 的距离都介于固定比例的 $s$ 和 $\ell^1$ 距离 $s$ 之间。由上面的锥形比较及 MMS，各磁腿与 $q(s)$ 一致可比。将 $1_D$ 代入固定四端的首碰不等式 (2)：一访分子 $T\ge c s^3q(s)^4$；任一配对的二访量 $D_\pi\le C s^3 B_s q(s)^4$，因为辅助盒内平方核的行和至多为 $B_s$。从而 $-U_4\ge c s^3 q(s)^4/B_s$。代入 (1) 即为 (2)。若窗间距至少 $\epsilon s$，同一锥形比较给出窗间二点积的上界和下界。宽窗方差的比较给出另一种归一。若只读标量宽窗，则原反泡图式 $d_s\ge c_f\chi_s^2/(s^3B_s)$ 已足够。

**完全由两点指定的常数四点判据。** 若沿 $R\to\infty$ 有 $\Theta_R\ge\theta>0$，可直接在 $t=\max(1,\lfloor\min(R,t_0)\rfloor)$ 上选依 $\theta$ 固定的四窗几何。MMS 给 $\chi_R\le C R J$，所以 $t\asymp t_0$；由 $J\le C_M+C\chi_R/M$ 对每个固定 $M$ 成立以及 $\chi_R\to\infty$，有 $t\to\infty$。此时 $l\asymp_\theta t$、$m\asymp t$，中段至少 $J/2$，故 $q(l)\ge cJ/t^2\ge c_\theta\sqrt{B_R}\,t^{-3/2}$。在相距固定小比例 $t$、且所有磁腿的 $\ell^1$ 长度均小于 $l$ 的几何中，用 $u^3q(u)^2\le C B_R$ 上盖这些腿以及窗间二点。四端式即给常数阶 Wick 比。宽窗方差平方的上界由 $\chi_t\le C t^{3/2}\sqrt{B_R}$ 给出。因而若原场全部标度聚点高斯，就必须有 $\Theta_R\to0$。一般 $\Theta_R\ge cP_R^{-4}$ 可为严格的量级差异。

在剩余的 $p_*=3/2$ 分支，$q(r)=r^{-3/2+o(1)}$（上界是 $\liminf$ 的含义，下界由同一点态不等式和轴和上界得到），故 $B_R=R^{o(1)}$、$P_R=R^{o(1)}$。因此所选 $s=R^{1+o(1)}\to\infty$，在每个截止尺度都能使用相同的四个宏观测试。若在一列截止尺度 $P_R$ 有界，先前稿在指定的 $\lfloor S\rfloor$ 上已给常数阶四点；本结论增加的是允许 $P_R$ 增长时的原四窗定量传递。前缀峰谷约束 MD5 自身已蕴含某个早期尺度的**标量**下界 $cP_R^{-4}$；这里新增有下端的尺度区间、固定四端统一量词及原宽窗单位。旧稿的 $cP_R^{-8}$ 仍有一次公式直接给出取样半径的优点。本选择也不能单凭 $p_*=3/2$ 排除全部高斯。对 $q(r)\asymp r^{-3/2}(\log r)^a$、$a>0$，$P_R^{-4}\asymp(\log R)^{-6a-1}$，保留轴和则 $\Theta_R\asymp1/\log R$，恢复该规则包络下的直接反泡图量级。在严格幂 $q(r)\asymp r^{-p}$、$1\le p<3/2$ 下则 $\Theta_R\asymp1$ 而 $P_R\to\infty$；这一分支原已证明非高斯。

对不同的大尺度只问是否存在一次常数证书时，$\limsup\Theta_R>0$ 与旧的固定倍径泡图跃升等价。若 $B_{2r}-B_r\ge\eta B_r$，MMS 给 $r^3q(r)^2\ge c\eta B_r$，再由 $J_r\ge c r^2q(r)$、$\chi_r\le C r^{3/2}\sqrt{B_r}$ 得 $\Theta_r\ge c\eta^{3/2}$。反过来，$\Theta_R\ge\theta$ 所给的 $q(l)$ 下界使固定倍径壳 $Q_{l/4}\setminus Q_{l/32}$ 承载 $c_\theta B_R$，其组成的固定个二幂壳中必有一次相对增量。新增的是每个截止半径的定量选尺与四窗输出。

[点态下界 (1.13)](https://arxiv.org/html/2404.05700v2#S1.SS1) · [原峰谷约束 MD5–MD6](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/mass-record-density.md) · [逐四端首碰式 (2) 与固定几何](https://github.com/TheorySwampland/research-atlas-cache/blob/2586a7960ddeb5f989a16a0364097eb75f8e5614/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md) · [指定半径及宽窗 −8](https://github.com/TheorySwampland/research-atlas-cache/blob/2586a7960ddeb5f989a16a0364097eb75f8e5614/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/bubble-scale.md)
