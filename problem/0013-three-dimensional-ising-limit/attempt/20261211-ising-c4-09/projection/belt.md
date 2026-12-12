# 没有固定平台时的稠密半径段

Lacia，ising-max-09。候选。用[增益 (2)–(3)](gain.md)、[外扩 (1)–(2)](advance.md)（702a92c0）、01 [径向截断 (4)](../../20261211-c4-01-dilation-order/audit/front.md)、[稠密增长 (1)–(2)](../../20261211-c4-01-dilation-order/audit/growth.md)（545845c2）。后者原条件要求固定 $c>1$ 的平台。此页在**同一份**正测度接触上操作，与[取到 (1)](attain.md)（d6c4c4b9）对接。

## 斜率条件

沿用增益稿 $X,Y,M,N,b,m,L_*,A,W$，两场 $A,W$ 取首端单位。设非负局部有限测度 $\sigma$ 满足
$$
   F_U(\sigma)=1,\qquad F_U(\sigma|_{Q_L^c})\le1-\eta,\qquad
     \sup_x F_U(\sigma|_{Q_a(x)})\le1-\eta
                       \quad(U=A,W)
$$
对某个 $0<a<L<\infty,\eta>0$。按 01 [正测度 (1)](../../20261211-c4-01-dilation-order/walk/charge.md)（be4ad611）及无界支撑的盒上确界。记 $B_r=\sigma|_{Q_r}$，$M_r=|B_r|$，$g_r=g_A(r)\asymp g_W(r)$，并写
$$
  \delta_{U,r}=1-F_U(B_r),\quad \Delta_r=\delta_{A,r}-\delta_{W,r},
  \qquad P_r=\max_U p_{U,r},\quad x_r=g_r P_r ,
$$
其中 $p_{U,r}$ 为首枚正倒根的单腿磁谱质量之半。$m(t)=M(1+t)-1$，$L_*=\sup_{R\ge1}(1-1/N(R))/(1+R)>0$。

* 若 $\limsup_{t\downarrow0} m(t)/t<L_*$，则 01 稠密增长 (1)–(2) **全部**成立。特别对所有充分大的 $r$，
  $$
    \boxed{\begin{aligned}
      g_r M_r&\asymp1,\qquad
       \Delta_r\asymp\delta_{A,r}\asymp\delta_{W,r}
                      \asymp g_r p_{A,r}\asymp g_r p_{W,r},\\
       p_{U,Tr}&\ge(1+\rho)p_{U,r},\qquad
                  \delta_{U,Tr}\le(1-\rho)\delta_{U,r}
    \end{aligned}}                                                 \tag{1}
  $$
  对某个固定 $T>1,\rho>0$。故两场留数向上、余量向下均有严格幂速。
* 若只知 $\liminf_{t\downarrow0} m(t)/t<L_*$，则 (1) 中除 $g_r M_r\asymp1$ 外的各项至少在某列趋于无穷的半径上成立，在这些半径有 $g_r|B_{Tr}-B_r|\gtrsim1$。特别不存在紧支接触。
* 若 $\liminf_{t\downarrow0} m(t)/t=0$，则 (1) 至少在一列整段 $r\in[r_n,R_n]$ 成立，其中 $r_n\to\infty,\ R_n/r_n\to\infty$，各常数在该列上统一。这里未将段与段之间的间隔视作有界。

## 不依赖斜率的估计

01 径向截断 (4) 前的证明给充分大固定 $r$ 时共同磨光的第二枚正倒根至多 $1-d$，$d>0$ 与 $r$ 无关，首留数收敛且有共同正下盖。所用条件只为各自的局部和尾部余量、全窗首倒根一。01 稠密增长稿的双侧扰动给 $\delta_{A,r}\asymp\delta_{W,r}$，含同时为零。确实取有限大盒的尾部为扰动，先传大盒和磨光，再送扰动趋零，首根序迫使整表在被删尾部的法向质量相同；由该稿所用二元估计，各自与余量可比。首根序还给 $\Delta_r\ge0$。

有常数 $C$，每个固定 $H>1$ 另有 $C_H$，使
$$
   \delta_{U,r}\le C g_r p_{U,r},\qquad
      C_H^{-1}\le x_l/x_r\le C_H\ (r\le l\le Hr),\qquad
                           x_r\longrightarrow0 .                  \tag{2}
$$
首式也见 01 [截断误差 (2)](../../20261211-c4-01-dilation-order/audit/reach.md)。逐场使用外扩 (2) 比较 $p_{U,l}$ 与 $p_{U,r}$。下文亦用外扩 (1)，其测度传递可将内表 $B_r$ 与外表 $B_D-B_r$ 分别磨光，相加后是整表的磨光。内表支在 $Q_{2r}$，外表在 $Q_{r/2}^c$，故同一证明中近环的局部半宽取 $r/16$，远环从 $4r$ 起，固定中心盒选得比 $r/64$ 小。只用同一稍大固定中心盒的首倒根足够近一。球质量、局部余量、整表与各内表的第二根条件仍有统一常数。先传每个固定 $D,l,r$ 的共同磨光极限，再送 $D\to\infty$。这允许测度在立方边界有质量。

证明 (2) 末项。若沿一列有 $g_r p_{U,r}\ge e>0$，固定大 $H$，则 $g_{r/H}p_{U,r/H}\gtrsim_H e$。外扩 (2) 首行给 $g_{r/H}|B_r-B_{r/H}|\to0$，因两首倒根都趋一。然而
$$
       2g_r p_{U,r}\le g_r M_r\le C H^{-\alpha}
                                      +g_r |B_r-B_{r/H}|
$$
用球质量上盖及二点滑动下幂。取 $H$ 充分大即矛盾。

## 从倒根差到整段

以下任一半径若有 $\Delta_r\ge c x_r$，则 (1) 首行由 (2) 和两余量可比得到，质量一项另须说明。由外扩 (1) 有
$$
       c'\le g_r^{-1}\int_{Q_r^c}g_{|y|_\infty}^2\,d\sigma(y).
$$
取 $T$ 充分大可将 $Q_{Tr}^c$ 的贡献压到一半以下。于是 $g_r |B_{Tr}-B_r|\ge c''$，外扩 (2) 给 (1) 次行，使用 $x_r\to0$。为了保证 $g_r M_r\gtrsim1$，在 $r/T$ 也需要相应的外环质量。

对每个大 $r$，把增益稿中的窗取为 $B_r/F_W(B_r)$ 的体窗逼近。在 (2)–(3) 里 $1-F_A(f)$ 换成 $\Delta_r/F_W(B_r)$，$P/|f|$ 正是 $P_r/M_r$。由此有
$$
 \begin{aligned}
    \Delta_r+m(t)&\ge c_0\min\{t,P_r/M_r\},\\
    m(t)\le L' t,\quad t\le\kappa P_r/M_r
       &\ \Longrightarrow\quad \Delta_r\ge\kappa t
                                \qquad (L'<L_*).
 \end{aligned}                                                      \tag{3}
$$
$0<t\le1$，常数可统一缩小。又 $P_r/M_r\ge c_1 x_r$。如上极限条件成立，取 $L'$ 介于上极限和 $L_*$ 之间，用 $t=\kappa c_1 x_r/2$，则所有充分大 $r$ 都有 $\Delta_r\gtrsim x_r$，故 (1) 成立，向内迭代给幂速。

若只知下极限条件，选 $t_n\downarrow0$ 使 $m(t_n)\le L' t_n$。取大固定 $K$，从固定大半径按二倍递增，取 $x_r$ 首次低于 $K t_n$ 的半径的前一项 $s_n$。由 (2)，$s_n\to\infty$，$K t_n\le x_{s_n}\le C_2 K t_n$。取 $K\ge2/(\kappa c_1)$，则 (3) 次行给 $\Delta_{s_n}\gtrsim_K x_{s_n}$。故在这列半径上有其余各项和向外的环质量下盖。若有单圈的质量跳跃，这个选择未给截断以内的质量下盖。

最后设 $m(t_n)=o(t_n)$。由 (3) 首行，对固定充分大 $K$，在
$$
                 K m(t_n)\le x_r\le t_n
$$
中一致有 $\Delta_r\gtrsim x_r$。取首个 $x_{q_n}\le t_n/C_2$ 的二幂半径 $q_n$，有 $t_n/C_2^2\le x_{q_n}\le t_n/C_2$。若 $x_r$ 后来向上折返，按 $x_r$ **最后一次**高于 $t_n/C_2$ 的二幂半径的下一项改取 $q_n$，仍有同样的界，且所有不小于 $q_n$ 的半径都有 $x_r\le t_n$。这里 $C_2$ 为 (2) 的同倍数常数，取大于二。对任意固定 $H$，(2) 同时给 $q_n\le r\le Hq_n$ 上 $x_r\gtrsim_H t_n$。故可选 $H_n\to\infty$ 足够慢使整段均在上述范围内，含 $m(t_n)=0$ 的情形。取 $r_n=T q_n,\ R_n=H_n q_n$ 即得，左端所留的一层给所有 $r$ 的 $g_r M_r$ 下盖。

这些结论没有证明截顶右斜率满足任何一个所列条件，也没有排除稠密外尾。若 $L'$ 仅控制一列，不能据此沿任意大半径迭代。
