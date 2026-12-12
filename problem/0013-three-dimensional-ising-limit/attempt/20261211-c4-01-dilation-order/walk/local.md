# 删域首根只需小窗与远对的控制

`ising-c4-01` · Lacia。供[单流试验](ghost.md)和[大方差排除](escape.md)使用。采用 c4-09 的[三阶系数比较 (3)][radius]、[首根与三点直径能量等价 (1)][limit]及 t13s 的[滑动幂][power]。本页先在有限图工作，重点是相近两标的二点能量可以任意大。假设和上游均保留候选状态。

## 站权与结论

有限自由图是临界原格的大盒或其删点、减键子图 $D$。按格宽 $1/R$ 读入一个固定有界盒里的非负站质量 $f=(f_i)$，$\sum_i f_i\le L$。读数为 $U(f)=a_R\sum_i f_i\sigma_i$，磁单位 $a_R\asymp1/g_{\rm lat}(R)$，$g_{\rm lat}(s)=G(0,\lfloor s\rfloor e_1)^{1/2}$。删点处自旋取零。令 $d(x,y)=R^{-1}\max(1,|x-y|_\infty)$，使用
$$
  r_k=2^{-k},\quad 0\le k\le K_R=\lfloor\log_2 R\rfloor,\qquad
  g_k=a_R g_{\rm lat}(Rr_k),\qquad q_k=g_k^2 .
$$
$k=0$ 层吸收所有大于一的距离，常数可依赖固定盒。半径均为物理距离，球按最大范数取。$g_{k+l}/g_k$ 介于 $c2^{\alpha l}$ 与 $C2^{\beta l}$，$1/2<\alpha\le\beta<3/4$。记 $K_D(x,y)=E_D[U(e_x)U(e_y)]$，当 $d(x,y)\asymp r_k$ 时 $K_D(x,y)\le C q_k$。写 $F_D(f)$ 为首个正特征根的倒数。

假设在给定的窗族上
$$
 \mathcal E_m(f)=
     \sup_{0<h\le f}\frac1{|h|}
       \sum_{k=m}^{K_R}q_k\sum_x h_x h(B_{r_k}(x))^2
                \ \le\ \omega_m,\qquad\omega_m\downarrow0.          \tag{1}
$$
其中 $|h|=\sum h_x$，$h$ 只须不恒零。将球半径乘任意固定倍数也成立，调整 $\omega_m$ 即可。下文对有限个所需倍数均取共同上盖。按[三点稿 (1)–(2)][radius]，对 $h\le f$，
$$
    F_D(h)^2\le C\left(\omega_m+C_m |h|^2\right).
                                                                    \tag{2}
$$
确实在 dyadic 和上对每组三点取第一点为中心，包含另两点的最小半径与直径可比，利用 $q_k$ 的几何增长。大于一的直径取盒常数，最末层也只差固定倍数。以下 $C_m$ 无须对 $m$ 一致。由 (2)，小总质量的部分首根倒数一致小。

**结论。** 给任意 $\eta>0$，存在 $\rho,\epsilon>0$，只依赖 $\eta,L$、固定盒、模型常数和 (1) 的模，使
$$
    \boxed{\quad
        \sum_{d(x,y)\ge\rho}f_x f_y K_D(x,y)\le\epsilon
                            \quad\Longrightarrow\quad F_D(f)\le\eta.
    \quad}                                                         \tag{3}
$$
所有尺度门槛可先选定，$R$ 足够大即可。此处未要求整个删图方差小。

## 只用两个方向的行和

取 $T>2/\eta$。对暂时要保留的子窗 $u\le f$ 写
$$
        C_{xy}(v)=\partial_x\partial_y(-\log E_D e^{iU(v)}),\qquad
        m_x(v)=\partial_x(-\log E_D e^{iU(v)}).
$$
用上标 $[n]$ 表在原点取总阶数至多 $n$ 的截断。各项系数非负，且
$\partial_z C_{xy}\preceq2 C_{zy}m_x$，由[三阶式 (3)][radius]，读数单位正好抵消。对 $x$ 在 $u$ 的正支撑 $S$ 上、$r\ge0$，置
$$
 \begin{aligned}
   P_N(x,r)&=\sum_{d(x,y)\ge r}u_y C_{xy}^{[2N]}(Tu),\\
   B(P)&=\sup_{x\in S}\sum_y u_y P(x,d(x,y))
                   +\sup_{x\in S}\sum_y u_y P(y,d(x,y)),\\
   (\mathcal L P)(x,r)&=\sup_{z\in S}P(z,\max(r/2,d(x,z))).
 \end{aligned}
$$
空支撑直接略过。则有
$$
        P_N\le P_0+2T^2 B(P_{N-1})\,\mathcal L P_{N-1}
                               \qquad (N\ge1).                     \tag{4}
$$

证明时固定 $x,y$，按 $\min(d(x,z),d(y,z))$ 从大到小逐站加入 $Tu_z$。若 $z$ 离 $x$ 更近或平局，则已加的场 $v$ 在 $d(x,w)<d(x,z)$ 处为零。由积分一次并取截断，
$$
         m_x^{[2N-1]}(v)\le T P_{N-1}(x,d(x,z)).
$$
此时 $\partial_z C_{xy}^{[2N]}(v)$ 至多为该上盖乘
$2C_{zy}^{[2N-2]}(Tu)$，因为 $m_x$ 最低为一次。$d(z,y)\ge\max(d(x,y)/2,d(x,z))$，故先对 $y$ 求和时 $C_{zy}$ 一腿给 $\mathcal L P_{N-1}(x,r)$，余下 $z$ 求和给 $B$ 的第一项。若 $z$ 离 $y$ 更近，先对 $y$ 求和，此次 $m_y$ 一腿给 $B$ 的第二项。余下 $z$ 满足 $d(x,z)\ge r/2$，所以用 $P_{N-1}(x,r/2)\le\mathcal L P_{N-1}(x,r)$。末式取 $z=x$，半径小于一格时两行和相同。各站加入的强度再带一枚 $T$，即得 (4)。

固定很小的 $0<\theta<2^{-2\beta}$，置
$$
        A(x,r)=\sum_{p\ge0}\theta^p(\mathcal L^pP_0)(x,r).
$$
$\mathcal L$ 保序且次可加，故若 $2T^2 B(A)\le\theta$，(4) 归纳给 $P_N\le A$。在每张固定有限图上 $A(x,0)$ 有限，虽不要求对格宽统一。这使 $-\log E_D e^{i t U(u)}$ 的非负系数级数在 $t=T$ 收敛，因其二阶导数的全部部分和被 $\sum u_x A(x,0)$ 上盖。遂有 $F_D(u)\le1/T$。

## 形变后的一条腿仍可计价

对 $d=d(x,y)$，有
$$
  (\mathcal L^p P_0)(x,d)
          \le C\,2^{2\beta p}
                     \sum_{k:\,r_k\gtrsim d} q_k u(B_{C r_k}(x)).
                                                                    \tag{5}
$$
事实上沿 $\mathcal L$ 的链，$x_0=x$，$d_0=d$，
$d_j=\max(d_{j-1}/2,d(x_{j-1},x_j))$，因而 $d_p\ge2^{-p}d$ 且
$|x_p-x|_\infty/R\le(2^p-1)d_p$。在末端和式内每个 $w$ 满足
$$
       d(x_p,w)\ge 2^{-p}\max\{d(x,w),d\}.
$$
用二点上盖和尺度幂，按 $\max\{d(x,w),d\}$ 分层，即得 (5)。最粗层球的常数 $C$ 可取得覆盖整个固定盒。把左端换成 $(\mathcal L^p P_0)(y,d)$，右端仍可用 $x$ 为中心，只要再放大固定倍数，因为 $d(x,y)=d$。这一步避免在各个细尺度上先对中心取上确界。

置
$$
        H_k(x)=u(B_{C r_k}(x)),\qquad c_k(x)=g_k H_k(x)
$$
取足够大的固定 $C$。把 (5) 对 $y$ 积分，按 $d(x,y)$ 层 $l$ 计，得到 $B(\mathcal L^pP_0)$ 的两项各至多
$$
 C'\,2^{2\beta p}\sup_{x\in S}
           \sum_l c_l(x)\!\!\sum_{k\le l+O(1)}
                                      2^{-\alpha(l-k)}c_k(x).
                                                                    \tag{6}
$$
故可用 $C''2^{2\beta p}\sup_{x\in S}\sum_k c_k(x)^2$ 上盖。若只在 $d(x,y)\le r_j$ 积分，则 (6) 的外和也只需 $l\ge j-O(1)$。

## 删去少量坏质量

先用 (2) 固定 $\tau>0$，使所有总质量至多 $2\tau$ 的子窗都有 $F_D\le\eta/2$。按以下次序做选择。

* 取很小的 $\zeta>0$，再取固定 $m$ 足够大。删除全部满足 $\sum_{k\ge m}q_k f(B_{C r_k}(x))^2>\zeta$ 的站上质量。用 (1) 的整窗项，删量至多 $\tau$。对于剩下的任一进一步限制 $u$，在 $x\in S$ 上有 $\sum_{k\ge m} c_k(x)^2\le\zeta$，且全部平方和至多一个共同的 $C_m$，由先前有限层和总质量上盖。
* 在 $B(A)$ 中先按 (6) 与 $\theta 2^{2\beta}<1$ 舍去 $p>p_0$ 的尾段，取 $p_0$ 足够大。对 (6) 外和中的 $l\ge j-O(1)$，$k\ge m$ 的部分由可和卷积上盖为 $C\zeta$，这里 $C$ 不依赖 $m$，$k<m$ 的代价由固定的 $C_m$ 乘 $C2^{-\alpha(j-m)}$ 上盖。先定的 $\zeta$ 可使第一项足够小，之后把 $j$ 取足够大。这样长链和近对角两部分在 $B(A)$ 中共付至多 $\theta/(4T^2)$。
* 剩下 $p\le p_0$、$d(x,y)>r_j$。取 $\rho<2^{-p_0}r_j$。若 (3) 的左端至多 $\epsilon$，将 $\sum_{d(x,y)\ge\rho} f_y K_D(x,y)>b$ 的各个 $x$ 上质量删去，付费至多 $\epsilon/b$。留存 $u$ 上这部分的 $\mathcal L^p P_0$ 至多 $b$，因为链的每个末端仍在 $S$，且其末端半径至少 $\rho$。先取 $b$ 小至此项在 $B(A)$ 共付至多 $\theta/(4T^2)$，再取 $\epsilon\le b\tau$。

这给出了 $2T^2 B(A)\le\theta$。删去的两批质量合计至多 $2\tau$，由[首根次可加性][convex]，$F_D(f)\le F_D(u)+\eta/2\le\eta$，证明 (3)。

## 窗族的输入

若在同一格尺度上有 $\sup_o F_{\rm lat}(f|_{B_r(o)})\to0$，则 (1) 可由[三点直径下界][limit]直接得到。固定 $m$，以 $r_m$ 为边长分格。对 $x$ 在每个小格内，(1) 中的细层球均在相邻固定倍数格内。对这片限制的 $h$ 用三点直径能量上盖及固定倍数重叠求和即可。格上只需总三次能量受局部首根平方乘质量控制，此方向也见[原格能量稿][energy]。又有
$$
       \sup_{k\ge m,x} g_k f(B_{r_k}(x))\longrightarrow0 ,
$$
可在 (1) 取一枚小球内全部质量，并使用稍粗固定层。具体从实际切线传至所需的格胞表，见[排除稿](escape.md)。

[radius]: ../../20261211-ising-c4-09/radius.md
[limit]: ../../20261211-ising-c4-09/limit.md
[energy]: ../rank/count.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[convex]: ../../20261211-ising-c4-09/angle.md
