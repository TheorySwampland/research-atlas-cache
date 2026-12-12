# 任意固定倍率的规则稀疏表

采用[单路径标量递推](flow.md)及其全部候选前提，另用 t16v 的[规则点复制 (2)–(4)](../../20261211-tangent-uniqueness/transport/skeleton/score.md)、[规则阵列的联合极限](../../20261211-tangent-uniqueness/transport/skeleton/fisher.md#同一规则表上的历史分解)、[相对平滑](../../20261211-tangent-uniqueness/transport/tree.md)。以下把标量递推放回三维最近邻、单位耦合、精确临界、零场、无限自由态的两份原格。尚未排除式 (5) 的增长。

## 一张表

记 $b_R$ 为 t16v [格胞规范](../../20261211-tangent-uniqueness/transport/mesh.md)的真实高斯窗标准差，$\mu_R$ 为按它归一的格胞场律。取固定整数 $k\ge2$，沿无界整数半径列 $\mathcal R$ 有
$$
  (\mu_R,\mu_{kR})\longrightarrow(\mu,\nu),\qquad
        b_{kR}/b_R\longrightarrow\lambda\in(0,\infty).
$$
固定一个 $x_0+LD$，$D=(0,1)^3$。取终深参数 $n$，$q=1+n^{-1/2}$。从单站表 $E_{-1}=\{0\}$ 开始。每次在更大的半径 $R\in\mathcal R$ 上，以 $D$ 等分后 $N=m^3$ 个小立方中心 $x_s$ 为位置，取 $i_s=\lfloor R(x_0+Lx_s)\rfloor$。用 $N$ 份相离的旧表组成
$$
        E'=\bigcup_s(i_s+E),\qquad N b_R^2\longrightarrow q b_{\rm old}^2.
                                                                    \tag{1}
$$
$b_{\rm old}$ 为上一次的 $b_R$，首步取一。$m$ 按规则点稿允许的二幂因数取整。旧表固定后，本次 $R\to\infty$，各中心间距趋于无穷，因为 $m=O_{\rm old}(R^{2\beta/3})$，$\beta<3/4$ 是磁上指数。每次在真实坐标 $i\leftrightarrow ki$ 读两份独立零场自旋。总共一次起步和 $n$ 步主更新。每个 $n$ 都允许重选全部半径。

初始标记为 $W_{\rm in}=\lambda\sigma_0+\tau_0$。固定 $\lambda$ 后这等于读取一枚实数表 $z_i=\lambda\sigma_i+\tau_{ki}$ 的一个坐标。$T_i$ 表同步平移两层 $i,ki$。对旧表的输出 $W$ 定义
$$
 \begin{gathered}
  S_g=N^{-1}\sum_s g(x_s)T_{i_s}W,\qquad
  \gamma=\|S_1\|_2,\qquad
  c=\left(N^{-1}\sum_s f(x_s)\right)E\cos(\eta S_f/\gamma),\\
  \boxed{\quad W'=(1-\epsilon c)S_1+
                    \epsilon\,\gamma\,\sin(\eta S_f/\gamma)/\eta .\quad}
                                                                    \tag{2}
 \end{gathered}
$$
$\gamma,c$ 用原表零场律计算后固定。起步允许取 $\epsilon=0$，或按标量稿取固定非负光滑紧支窗 $f$ 及充分小的固定 $\eta_0,\epsilon_0$。主段一律用固定非负光滑紧支概率窗 $w$、固定 $\eta>0$ 及 $\epsilon=A/\sqrt n$。先取 $A$ 固定、$n$ 充分大，任一步对各子读数的偏导处处属于 $[1/2,3/2]/N$，主段实际为 $(1+O_w(A/\sqrt n))/N$。$\gamma>0$ 因读数奇且严格递增，有限表全支撑。无需在任何一层求磁荷比才能选门。

## 逐次极限

$\ell_1,\ell_2$ 表分别在原格两层平均掉另一层后取单层[远端磁系数](../../20261211-tangent-uniqueness/transport/charge.md)，一枚站自旋的磁系数是一。置
$$
    a=\ell_1(W),\qquad b=\lambda\ell_2(W),\qquad
    V=\frac{E W^2}{b_{\rm old}^2(a+b)^2}.
$$
则 $a=b=\lambda$ 起步，$V_{\rm in}=(1+\lambda^2)/(4\lambda^2)$。用 $X,Y$ 表 $\mu,\nu$ 在所取立方上的独立拉回。对固定的旧表，按规则阵列的联合极限，
$$
 \boxed{\qquad
       \frac{S_g}{b_R(a+b)}
       \ \Longrightarrow\
         \frac{a X(g)+bY(g)}{a+b}
                      +\sqrt{V/q}\,G(g),\qquad g=1,f.
            \qquad}                                                \tag{3}
$$
$G$ 为独立标准白噪声，两个窗用同一噪声。二阶矩同时收敛。与有限次远窗先取联合极限，再将远窗移向无穷，式 (3) 中任一至多线性增长的连续读数都可将 $b_R\ell_1$ 换成 $\mathcal L_X$、$b_{kR}\ell_2$ 换成 $\mathcal L_Y$，误差由该读数的有界一次范数控制。这里上游原式允许一般有限表读数，$W$ 只需在本步选择半径前固定。$1$ 的立方窗按二点可积性逼近，$f$ 是光滑紧支，规则点版允许另留固定远窗。故 $\gamma/(b_R(a+b))\to\sqrt B$ 且 $c$ 趋于标量稿 (3) 的值。可先用 Lipschitz 界和二阶矩把收敛的确定系数替换成极限，远端泛函误差同样消失。

于是 (2) 后的 $a',b',V'$ 恰趋于标量稿 (4)–(5) 的三项。特别是 $\lambda\ell_2$ 除以 $a+b$ 后，因 $\lambda b_R/b_{kR}\to1$，**没有**留下另一份倍率因子。起始两磁荷同时除以 $\lambda$ 不改 $u,V$ 与全部比值。乘数严格正，递推对输入参数连续。故对任何固定 $A,n$，
$$
      L_{n,A}:=\lim_{R_0\to\infty}\cdots\lim_{R_n\to\infty}
                  \log\frac{\ell_1(W_n)}{\lambda\ell_2(W_n)}
              =\ell_n ,                                           \tag{4}
$$
右端是相同初值下标量稿的末值。$R_0$ 作起步，极限从最外层 $R_n$ 开始取，所有半径在 $\mathcal R$ 中。若不想预先拿到 $\lambda$，可在 $W_{\rm in}$ 中及比值中改用 $b_{kR_0}/b_{R_0}$。在首步 (3) 同时保留单站的两个坐标，最后取 $R_0$ 极限时再作连续替换即可。

## 全称判据

对每个固定倍率及每个 $\mathcal R$ 均有两种情形。

* $\mu=\nu$ 时每个定义好的 $L_{n,A}=0$，因为标量极限在两层交换下完全对称。这仅对逐次极限断言。
* $\mu\ne\nu$ 时存在一个立方和一次起步，使
  $$
   \boxed{\qquad
          \lim_{A\to\infty}\lim_{n\to\infty}\frac{|L_{n,A}|}{A}
           \ \ge\ c_\eta c_w>0 .
        \qquad}                                                     \tag{5}
  $$
  这是[标量稿 (6)、(9)](flow.md)。$w,\eta$ 可在所有试验以前固定。常数与 $k$、两条场律的距离及第一个可见奇次都无关。

故只对 $k=2,3$，在每个 $\mathcal R$、每个立方及每种起步上排除 (5)，即使只有一个绝对值比例严格小于 $c_\eta c_w$ 的下极限，也足以让每条实际切线各有尺度律。证明沿任一半径列取上述子列，按全正格距换元得 $\nu$ 为 $\mu$ 的 $k$ 倍归一伸缩。若 (5) 被排除，紧性使每一条都在这两个倍率下不变。连续性与 $\log2/\log3$ 无理给全部实倍率，再由连续乘法性给同一切线的幂指数。由整数到全实格距的换元、矩收敛与任意单位的量词沿用[原格输入](../../20261211-tangent-uniqueness/transport/mesh.md)。由每条切线各有尺度律到 C **还需** [07 端局部长度与首次退出](../hinge/exit.md)等候选输入。反向由 C 直接得第一种情形。

## 同一表的其它预算

取 $A>0$ 固定。记 $M_i=|E_i|$，$M_{-1}=1$。末端 $M_n b_{R_n}^2$ 可任意接近 $q^{n+1}$，其对数为 $\sqrt n+O(1)$。同表两层的单点以外二点行和均为 $\asymp_{L,k} \sqrt n q^{n+1}$，按中心距离分档，参见[行和稿 (2) 后的原格传回](../../20261211-tangent-uniqueness/transport/skeleton/fisher.md)。因而 (5) 不反驳固定小行和的[全部上集比较](../../20261211-tangent-uniqueness/defect/decimation/tree.md)。每个 $n$ 固定时，任意预给的发散函数 $\omega(r)\ge1$ 和正数 $\eta'$，反而可同时令所有行的 $\sum_{j\ne i}G(i,j)/\omega(|i-j|)$ 都小于 $\eta'$。只需在每次取新半径时将跨副本的最小距离取得足够大，支付该档普通行和上盖乘 $\omega$ 尾部下确界的倒数。

更强地，在 t16v [真实站微分费用 (1)、(3)](../../20261211-tangent-uniqueness/transport/skeleton/infinitesimal.md)及[行和亏损 (1)–(10)](../../20261211-tangent-uniqueness/transport/skeleton/fisher.md)的另加候选输入下，可以在同一终表上要求
$$
                 \mathcal J_*(E_n)\ge c_{L,k}>0 .                  \tag{6}
$$
该量不含 $\lambda$，只看真实配对自旋沿原格远端磁荷微分保序计划的最大同翻率。这里用的是微分稿 (3)，**不用**其中要求 $j\delta^2\to\infty$ 的 (4)。写 $\delta=n^{-1/2}$，
$$
        T_i=q^i,\quad L_i=\sum_{h=0}^i T_h,\qquad
        \alpha_i=T_i/L_i\le\delta+1/(i+1),\qquad
        \sum_{i=1}^{n+1}\alpha_i^2=O(1).
$$
对这一三角阵直接用行和稿 (7)–(8) 的小剂量上盖。先统一切掉 $i<i_0$ 的有限前段，$i_0$ 充分大后其余 $\alpha_i$ 一致小，故 $t_0$ 可独立于大 $n$。在 $t\le t_0$，$h_i(t)\le C tT_i/(1+tL_i)$，$w_{i-1}(t)\le C(1+tL_i)^{-\gamma_0}$，$E_0(h_i)\le C h_i^2$。于是
$$
 \int_0^{t_0}w_{i-1}(t) E_0(h_i(t))\,\frac{dt}{t}
     \le C\alpha_i^2\int_0^\infty \frac{s\,ds}{(1+s)^{2+\gamma_0}}
     \le C'\alpha_i^2 .
$$
终步余项在 $[c_*/L_{n+1},t_0]$ 的对数积分有界，首步与 $[t_0,1]$ 段亦有界。因此两层平移信息对数积分有一致上界。逐次极限后选表并代入微分稿 (3)，即有 (6)。所有积分与 (4) 以及[梯度分布](gradient.md)的任意固定有限组要求均可同时实现至任意给定误差。各自只要求在同一步已固定的旧表后取足够大半径。

(6) 自身不排除 (5)。这里用的是单个递增函数，其归一后的导数没有逐表的一致上盖，且 $z_i$ 中两层权重可以不同。即使 $A$ 固定、[普通梯度有全部固定阶矩](gradient.md)，也不能把 (6) 用于一对未付逐表预算的函数。实际缺口是 (5) 的反向上盖。
