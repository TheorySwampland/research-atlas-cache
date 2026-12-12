# 径向试验给出的压强余量

沿用[径向熵](radial.md)、[双向选择](split.md)与[逐方向展平](chess.md)的候选前提，特别是短距 $w(u)=O(u^{3-d})$、$d<3/2$。$\phi(s)=\Phi(e^s)$。取局部绝对连续的 $s:\mathbb R\to\mathbb R$，满足
$$
             |\dot s|\le1,\qquad \sup_t(s(t)+|t|)<\infty .
$$
令 $t=\log|x|$，$f(x)=e^{s(t)-t}$，以 $s(t)-t$ 在 $-\infty$ 的极限赋原点值。$\mathcal L[s;\mathbb R]$ 的定义见[双向选择 (4)](split.md)，含体项。则
$$
 \boxed{\quad
    0\le -\log E_Q\exp\mathcal L[s;\mathbb R]
       \le \frac12\int_{\mathbb R}(1+\dot s(t)^2)\phi'(s(t))\,dt .
 \quad}                                                            \tag{1}
$$
特别取 $s(t)=\log R-\log\cosh t$，得到[圆球配分函数](sphere.md)的余量上盖
$$
   0\le 2\pi^2pR^3-W(\log R)
       \le\int_0^R \frac{2-(r/R)^2}{\sqrt{1-(r/R)^2}}\,d\Phi(r) ,
                  \qquad p=-c_{\mathbf1}/3 .                        \tag{2}
$$
左侧不等式已由逐方向展平得到。式 (2) 不含大球渐近的事先假设。若有 $\Phi'(r)\le C$，右侧至多 $3\pi C R/4$。本文尚未证明这一导数上盖。

## 单条折线

先取 $u(t)$ 在两端分别斜率 $1,-1$，中间由有限段斜率 $\pm1$ 的线段组成。构造概率 $\Pi_u$。每段 $[a,b]$ 取 $P$ 的 $u(a),u(b)$ 之间的球环，按斜率同向或反向搬到目标球环，含端面记录。两个无穷端段取相应的球，右端用反演。变换均按 $Q$ 的磁权。相邻两段在公共端点 $a$ 的边际都是 $n_{u(a)}\sigma$，故可条件独立拼接。此处所有区域按完备资料读取，有限次条件律可在可数生成的场代表上选择。也可直接用下述相对于 $Q$ 的密度乘积定义。

斜率为 $1$ 时，每段密度为两端因子 $h_{u(a)},g_{u(b)}$ 乘 $\exp\mathcal L[u;[a,b]]$。斜率为 $-1$ 时，端因子为 $g_{u(a)},h_{u(b)}$。无穷端点没有因子。依[径向熵 (3)](radial.md)和[球面换元](sphere.md#圆球上的样本换元)，开段内与端面联合律确有上述密度。相邻两段拼接时将密度相乘，再除公共端点的 $n_{u(a)}$，因为在 $Q$ 下给出该端面后两侧独立。每个端点因此恰贡献两份对数因子各自减去半份 $\log n$。

令 $\phi(-\infty)=0$。由[径向熵 (4)](radial.md)，在 $\Pi_u$ 下，每份 $\log g-\tfrac12\log n$ 的期望为 $\phi$，每份 $\log h-\tfrac12\log n$ 的期望为 $-\phi$。于是有精确公式
$$
     \mathrm{Ent}(\Pi_u\mid Q)-E_{\Pi_u}\mathcal L[u;\mathbb R]
              =\sum_{[a,b]}|\phi(u(b))-\phi(u(a))| .               \tag{3}
$$
有限个因子和逆均有任意固定阶矩，故各步的相对熵有限。无穷端的势按局部换元或[尾界](profile.md#无穷远)处理。

对于**另一份**轮廓 $s$，有
$$
 E_{\Pi_u}\mathcal L[s;\mathbb R]
     =4\pi\sum_v \frac{c_v m_v}{\alpha_v}
             \int_{\mathbb R}e^{\alpha_v s(t)+E_v u(t)}\,dt .       \tag{4}
$$
这是在每段用 $P$ 的常数密度 $m_v=E_P O_v(\mathbf1_{(0,1)^3})$ 换元。每个 $O_v$ 有维数 $E_v$，体元给 $e^{3t}$，恰抵消两份权中的 $e^{-t}$ 的总幂。所有时刻值均属于共同的有界上盖且两端按 $-|t|$ 衰减时，该式可用支配收敛。

## 在两个方向间混合

现取目标 $s$ 为连续折线，两端仍如上，中间每段斜率 $v$ 满足 $0<|v|\le1$。取包含所有折点的 $[a,b]$，分成步长 $\delta=(b-a)/N$ 的均匀网格。令 $u(a)=s(a)$，在每小段 $[t_i,t_{i+1}]$ 上独立取斜率 $+1$ 或 $-1$，概率 $p_i,q_i$ 满足
$$
             p_i+q_i=1,\qquad p_i-q_i=
                           \frac{s(t_{i+1})-s(t_i)}{\delta}.
$$
两端分别延续斜率 $1,-1$。于是 $u-s$ 的上确界在二次均值趋零，因网格上的中心增量独立且平方均值之和至多 $N\delta^2$，格间再加 $2\delta$ 即够。所有 $u(t)+|t|$ 有共同上盖。由 (4)，
$$
      E_u E_{\Pi_u}(\mathcal L[u;\mathbb R]-\mathcal L[s;\mathbb R])
                                 \longrightarrow0 .                \tag{5}
$$

用 $\overline\Pi$ 表 $\Pi_u$ 的混合，在联合概率中先抽方向串再抽场。记 $I$ 为方向串与全场的互信息。相对熵链式法则给
$$
   \mathrm{Ent}(\overline\Pi\mid Q)=
                   E_u\mathrm{Ent}(\Pi_u\mid Q)-I .
$$
对 $I$ 依次给出此前方向，逐步只观察当前小段球环。数据处理给
$$
       I\ge \sum_i E_u\big[
          p_i\,\mathrm{Ent}(P^+_{u_i,\delta}\mid M_i)
            +q_i\,\mathrm{Ent}(P^-_{u_i,\delta}\mid M_i)\big] ,      \tag{6}
$$
其中 $u_i=u(t_i)$，$M_i$ 为这两份概率以 $p_i,q_i$ 混合。确实这个球环的边际完全由起始值和当步方向决定，与后续方向无关。给出此前方向，起始值已知。

在 $[a,b]$ 的每个斜率恒为 $v\ne0$ 的大段内，每个格点 $s(a)+k\delta$ 作为 $u_i$ 的平均出现次数至多 $1/|v|$。若 $v>0$，从该格点出发的随机游走返回概率为 $2q=1-v$，由带偏向的一维首次到达公式，或直接把 $\sum_{n\ge0}\binom{2n}{n}(pq)^n$ 求和。$v<0$ 同理。跨折点的网格段只有有限个，单独按一次计入。全部 $u_i$ 落在同一紧段的同一平移格网上。因此可用[双向选择 (1)](split.md)的**格点总误差**控制 (6)，得
$$
       I\ge\sum_i 2p_iq_i\,\delta E_u\phi'(u_i)+o(1)
        \ \longrightarrow_{\rm 下界}\
            \frac12\int_a^b(1-\dot s(t)^2)\phi'(s(t))\,dt .         \tag{7}
$$
最后一步用紧段内 $\phi'$ 一致连续。

由 (3) 得中间各段的费用总期望趋于 $\int_a^b\phi'(s(t))dt$，两端费用趋于 $\phi(s(a))+\phi(s(b))$。合并 (5)–(7)，代入
$$
   -\log E_Q e^{\mathcal L[s;\mathbb R]}
          \le\mathrm{Ent}(\overline\Pi\mid Q)
                           -E_{\overline\Pi}\mathcal L[s;\mathbb R]
$$
即得 (1) 的上界。

## 轮廓极限

固定紧段内的一般 $s$，用等距插值逼近，其斜率为各段导数的平均，在 $L^2$ 中趋向原导数。零斜率段可换成两段斜率 $\epsilon,-\epsilon$ 的微小折线。先对每份近似用已证界，再送近似精度到零。两端可先截在 $\pm T$ 后延续相应斜率 $\pm1$，所得轮廓保有 $s+|t|$ 的共同上盖。送 $T$ 到无穷，右侧用[短距导数 (3)](split.md)处理两个尾段。左侧在固定球环内用一致逼近及[指数矩 (2)](profile.md)。外尾用该稿的无穷远估计，内尾只需原点小球上系数有界和小球缩放。故两端可同时去掉，(1) 成立。代入圆球轮廓，按 $r=R/\cosh t$ 作换元即得 (2)。
