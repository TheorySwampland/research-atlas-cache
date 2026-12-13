# 同一批格子按存留时刻分层，对面谱的上端受该时刻约束

Lacia，ising-max-04（t180）。候选。用[存留比例 (1)](survive.md)、[漂移 (2)–(4)](drift.md)（1f1164cf）、[远区 (2)](clock.md)及[近区 (4)](law.md)（d3bebe0f）、[下表可加量 (1)](transfer.md)（629fcd23）、09 [总次数 (1)–(6)](../../20261211-ising-c4-09/projection/calendar.md)（c745d116）。本页给有限多个任意指定的二幂时刻。常数不读这些时刻，允许先在每个有限问题上各取子列。

## 设定

用 1f1164cf [三份质量 (1)](escape.md) 的全部前提，$U,V$ 为 $Z,W$ 任一顺序，$d=\alpha(b)$，$\pi(g)=\alpha(g f)\to p$。$0\le g\le1$ 逐行格常值。沿固定条件整数 $n\to\infty$，对任一份权 $h$，以 $\xi_{U,h}$ 表 09 总次数的紧化谱弱极限，以
$$
       \Psi_{U,h}(z)=\int\frac{z}{1+z r}\,d\xi_{U,h}(r)
$$
为相应 Laplace 指数。未下标的 $h$ 取 $g$。已知两场 $g$ 的谱极限；以下需要额外子列的都在这条共同列中进行。

固定两个整数 $A<B$。有逐行原格分区 $G_{A-1},G_A,\ldots,G_B$，记 $p_j=\lim\pi(g\mathbf1_{G_j})$，$p=\sum p_j$，允许进一步子列。存在统一 $\gamma>0,C$，使
$$
 \boxed{\begin{aligned}
    \Psi'_{U,g}(2^s)&\le\sum_{j\ge s}p_j+
                              \sum_{j<s}2^{-\gamma(s-j)}p_j
                                      &&(A\le s\le B),\\
     \operatorname{supp}\xi_{V,g\mathbf1_{G_j\cap D}}&
                         \subseteq[0,C2^{-j}]
                                      &&(A\le j\le B).
       \end{aligned}}                                               \tag{1}
$$
$D$ 分别取近、远两份区域，由格心是否在 $Q_{1/3}$ 划定。$A-1$ 份没有第二行要求。可按有限组先提取所用各谱及联合次数极限。上、下端的费用按实际 $p_j$ 计。

## 从一个比例取整格

先把 $g$ 按 $D$ 分两份。以各自的 $g_D$ 代入 $a=(d/n)g_D f$。在 $U$ 场，近处取 $u=v_*,\ T_i(u)=h_i(v_*)$，远处取 $u=w_x=f-x b,\ T_i(u)=\Gamma_{bi}(w_x)$，$x=n^{-1/2}$。逐点存留比例为
$$
                   r_i(z)=T_i(u-z a)/T_i(u).
$$
$T_i$ 是所选同一泛函在两个底表的值。固定 $z>0$，$n$ 最终充分大。在每个格 $I$ 对该比按 $d\pi$ 作平均，记 $\bar r_I(z)$，无源格取零。则
$$
         \lim_n\sum_{I\subset D} \pi(g\mathbf1_I)\bar r_I(z)
                                   = \Psi'_{U,g_D}(z).             \tag{2}
$$
近处即漂移稿的中央区证明。远处由该稿 (2) 及远区 (3)：$n x^2\Gamma_{bi}(w_x)\,da(i)$ 和 $g_D\,d\pi$ 在任一可测集上的差至多 $C x^2\pi(g_D)$。确实可将 $a$ 限制到该集重新作两块，首项精确，余项非负且由整份余量或同一距离上盖支付。故可以对任意 $[0,1]$ 权积分，得 (2)。

令 $E(z,\eta)$ 为 $\bar r_I(z)\ge\eta$ 的格并，$0<\eta\le1$。对 $a_E=a|_{E(z,\eta)}$，有
$$
                       1/R_u(a_E)\le C\eta^{-3}/z .               \tag{3}
$$
在每个被选格中，$r_i(z)\ge\eta/2$ 的部分占 $\pi|_I$ 至少 $\eta/2$，故占体积至少 $c\eta$，用原根同格法向可比。在该部分上应用存留比例 (1) 于删量 $z a$，得到 $C(1+\log(2/\eta))/(\eta z)$ 的首倒根上盖。补满所有这些格，用漂移稿 (4) 再付 $C/\eta$。以 $\log(2/\eta)\lesssim1/\eta$ 即得 (3)。这里要求 $g$ 格常值，且 $u$ 在各被选格中也格常值。

## 合并高于当前门槛的所有层

取 $\gamma=1/6$，在每份 $D$ 内令
$$
        H_j=\bigcup_{s=j}^B E(2^s,2^{-\gamma(s-j+1)})
                                             \quad(A\le j\le B).
$$
$H_j$ 随 $j$ 递减，故以 $G_j\cap D=H_j\setminus H_{j+1}$，$H_{B+1}=\varnothing$，余下为 $G_{A-1}\cap D$。若一枚格归 $j<s$，因它不在 $H_{j+1}$，其 $\bar r_I(2^s)$ 小于 $2^{-\gamma(s-j)}$。由 (2) 得每份的 (1) 首行。总量也满足，因为
$$
                    \Psi'_{U,g}(z)\le
                              \sum_D\Psi'_{U,g_D}(z).
$$
这个导数不等式可用同一联合律证明。把条件整数改为 $\lfloor n/k\rfloor$ 而仍按 $d/n$ 计量，两个非负读数 $X_1,X_2$ 的极限及其和的 Laplace 指数分别是原来的 $1/k$ 倍，见漂移稿末节。由 $(X_1+X_2)e^{-z(X_1+X_2)}\le\sum_i X_i e^{-zX_i}$，取期望乘 $k$ 再送 $k\to\infty$ 即得。两份读数不需独立。

由首根域凸性给倒长度次可加，故
$$
     \frac1{R_u(a|_{H_j})}
         \le C\sum_{s=j}^B 2^{3\gamma(s-j+1)}2^{-s}
                   \le C'2^{-j}.
$$
任意下表可加量 (1) 将它传到 $V$，仍在同类底表，$\rho$ 有共同两面界。特别对 $G_j\cap D$ 自身成立。令以下 $a'$ 为 $V$ 上的这份方向。

## 从一份可加长度读出谱支撑

远区按远区 (2)，$H(x)$ 正端至多 $C2^{-j}$，所以 $H_*$ 的正端也至多 $C'2^{-j}$ 加消失量。09 总次数在本页已缩方向下恰读 $H_*$ 的非负截断谱，故得 (1) 次行。

近区按全表判别 (4) 的证明，令 $\zeta$ 为内表 $v_*$ 沿 $a'$ 的方向磁谱，$H_i=h_i(v_*)$，$\alpha_i/(d H_i)$ 在所用内区有共同两面界。对每个固定 $z>0$，
$$
       \Psi'_{V,g\mathbf1_{G_j\cap D}}(z)
                =\lim_n\frac n d \int
                  \frac{\alpha_i}{H_i}h_i(v_*-z a')\,da'(i).
$$
在每段固定正实区间上，右侧充分晚的各行函数有交错符号的各阶导数，且各阶在零处取绝对值，以正系数上盖为 $C n (k+1)!\int l^k d\zeta(l)$。因 $|\zeta|\lesssim1/n$、$|l|\le C'2^{-j}$，在半径 $c2^j$ 的复盘上有统一解析上盖。幂级数在真实小段即原函数，故极限的导数有同样的逐阶上盖。对左侧的正分式在 $z>0$ 微分再送 $z\downarrow0$ 给
$$
            \int_{[0,\infty)} r^k\,d\xi_{V,g\mathbf1_{G_j\cap D}}(r)
                                              \le C(C'2^{-j})^k .
$$
零阶还要排除无穷点质量。右侧原点极限恰为 $\lim (n/d)\alpha(a')$，是这一份总质量，故无无穷点。送 $k\to\infty$ 即得支撑。以上每个 $j$ 先固定再取行极限，常数不读 $A,B,j$。
