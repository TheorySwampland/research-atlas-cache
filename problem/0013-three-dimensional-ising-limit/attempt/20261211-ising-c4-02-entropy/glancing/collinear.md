# 两枚磁波逐长度共线时的额外能量

Lacia，ising-max-02。接[投影代价 (1)–(6)](channel.md)（386d5316）及其候选前提，另用[整抛物线 (2)](../pencil/annulus.md)（Git blob ad507f903df1）和[平方根密度 (1)](../front/fisher.md)。取题定实际切线，参数一，$H=M^2,\ L=1+H,\ D=\sqrt L,\ \mathcal V=\operatorname{Dom} D$。$U=J_X[(1+m^2)^{-1}],\ V=U_2=L^{-1}U$，$p\,dr$ 为 $U$ 的真实长度分布，$P(r)=\int_r^\infty p,\ \ell=\sup\{P>0\}$。$\mathcal R$ 是 $U$ 的**普通**长度循环空间，$\mathcal R_L$ 是光滑长度窗乘 $U$ 的质量一阶图闭包。普通投影、图投影分别用 $b_w$ 及 $(a_w,d_w)$ 表示，见前稿 (5)。

只作下列较弱的假设，
$$
         \boxed{\quad V\in\mathcal R,
            \quad\text{即 }V=h(\Lambda)U,\quad h\in L^2(p\,dr).\quad} \tag{1}
$$
两枚波的实结构使 $h$ 几乎处处实。没有给定 $h$ 的导数。即使先证明某个测度有密度，普通闭包仍不等于图闭包。

## 缺失的型

令
$$
   q(v,w)=\langle v,w\rangle_L-N_1\overline{a_v}a_w
                                     -\int\overline{d_v}d_w\,p .
$$
这是投到 $\mathcal R_L$ 的图正交补之后的非负型，写 $q(v)=q(v,v)$。以 $v_\perp$ 表示**普通**投影到 $\mathcal R^\perp$。下文 $g,k$ 为实光滑的长度窗，大端恒定。由[投影乘积式 (5)](channel.md#投影的导数)，
$$
 2q(gv,gw)-q(g^2v,w)-q(v,g^2w)
                  =2\langle g'v_\perp,g'w_\perp\rangle .           \tag{2}
$$
左端的原图项是 $2\langle g'v,g'w\rangle$，导数投影项恰扣去 $2\int g'^2\overline b_v b_w p$。由 (2)，将两槽均乘 $e^{itg}$ 的型关于 $t$ 的二阶导数是恒定的右端。乘子在图上可微，可由固定 $g$ 的幂级数直接看出。

对 $v\in\mathcal R\cap\mathcal V$，对角的一次项由非负性也为零。故 $q(gv,w)=q(v,gw)$ 对同在此空间的 $w$ 成立。对任意 $w\in\mathcal V$ 则有
$$
 \begin{aligned}
  B_g(v,w)&=q(gv,w)-q(v,gw),\\
  |B_g(v,w)|&\le q(v)^{1/2}\,\|g'w_\perp\|,\qquad
                       B_g(kv,w)=B_g(v,kw).                        \tag{3}
 \end{aligned}
$$
前者由两槽相位型的 Cauchy 估计，除以 $|t|$ 送无穷，后者由 (2) 对 $g,k$ 极化。

由 (1) 及上面在两个径向槽中的自伴性，存在非负有限测度 $\mu_*$ 使
$$
        q(gV,V)=\int g\,d\mu_*,\qquad
        q(gV)=\int g^2\,d\mu_*,\qquad
        \mu_*([0,\infty))=q(V)=\mathfrak a_X(1).
                                                                    \tag{4}
$$
先对紧支光滑窗取正泛函。对非负窗加正数取光滑平方根，由 $q(gV,V)$ 在平方窗非负得正性与上确界控制。大端截断在一阶图上强趋恒等，故无无穷端项。用 $L V=U,\ a_V=N_2/N_1,\ d_V=P/p$ 显式计算
$$
     \int g\,d\mu_*=\int g h p -g(0)N_2^2/N_1
                     -\int_0^\ell g P^2/p-\int_0^\ell g' h P .
$$
因 $1/p$ 在 $[0,r]$ 局部可积（$r<\ell$），$h$ 也在此局部可积。在 $[0,\ell)$ 按分布读得 $h$ 有右连续非减代表，
$$
       h(r)=N_2/N_1+\int_0^r P/p\,ds+
                       \int_{[0,r]} \frac{d\mu_*}{P} .              \tag{5}
$$
这里按闭半轴分部，保留可能的零端修正。$\mu_*$ 在 $[\ell,\infty)$ 无质量。若 $\ell<\infty$，外侧由上式前的测试直接得零，且 $h(r)P(r)\le\int_r^\ell h p\to0$，分部时没有端点项。

## 唯一允许的支撑

事实上
$$
     \boxed{\quad \sqrt p\in H^s_{\rm loc}(0,\infty)\quad(s<2/3),
                 \qquad
            \mu_*|_{(0,\ell)}\text{ 支于 }\{p=0\}.\quad}            \tag{6}
$$
前半甚至不用 (1)。在正长度内带对实光滑紧窗 $k$ 有
$$
           \langle Q U,kU\rangle_L=\int 2r k' p,\quad Q=\Lambda^2.
$$
可由[图等距 (3)](channel.md#投影代价)截断得，$Q U$ 的图收敛用磁波长端上盖。左侧由整抛物线稿的 $D^{2-\theta} Q U$ 上盖控制，任意 $1/3<\theta<1/2$，余下的 $\|D^\theta(kU)\|$ 以普通范数和一阶图插值。令 $k$ 为测试除以 $2r$，得平方根密度稿 (A)。故 $p$ 在正轴有连续代表。

固定支于 $(0,\ell)$ 的 $k$。对 $k h$ 以光滑卷积作逼近，得到 $h_j$。则
$$
                h_j U\longrightarrow k V
                                  \quad\text{在 }D^\theta\text{ 图}.
$$
确实 $kh$ 是内紧支有界变差函数。宽 $\varepsilon$ 磨光的普通 $L^2(dr)$ 误差为 $O(\sqrt\varepsilon)$，导数的二次范数至多 $C/\sqrt\varepsilon$，由平移一次模和卷积得到。$p$ 局部有界，按图等距在相邻二幂宽度之间插值，代价 $C\varepsilon^{1/2-\theta}$ 可和。由整抛物线估计用 $Q U$ 配对，
$$
  \int 2r\,p\,d(k h)
       =\langle Q U,kV\rangle_L
       =\int 2r\,(kP+k' h p)\,dr .
$$
首式用 $p$ 连续及卷积导数为测度的弱逼近，末式用导数投影 (5)。故 $p\,dh=P\,dr$，由 (5) 得 (6) 后半。特别 $\mu_*$ 对 Lebesgue 奇异，因为 $p>0$ 几乎处处于 $(0,\ell)$。这一步还允许 $\mu_*$ 在零端有原子。

## 额外型与普通正交方向不能交换能量

对任意 $w\in\mathcal V$，
$$
          \boxed{\quad q(gV,w)=q(V,gw).\quad}                       \tag{7}
$$
取 $0\le k_n\le1$ 的光滑窗，使 $k_n\to1$ 于 $L^2(d\mu_*)$，且 $k_n\to0$ 于 $\|dE_\Lambda w_\perp\|^2$ 的二次空间。后者测度对 Lebesgue 绝对连续，故可取，通过测度正则性对支撑的紧子集用小开邻域。对 $B_g((1-k_n)V,w)$ 用 (3) 第一界及 (4)，对 $B_g(k_n V,w)=B_g(V,k_n w)$ 用同一界及第二种收敛。因 $\mathcal R$ 约化长度，$(k_n w)_\perp=k_n w_\perp$。两者均趋零。这给 (7)。仅用 (2) 在两个径向槽的结论不够推出此处对任意 $w$ 的式子。
