# 在任意可见层重取尺度，零计数方向必须整片抵消

Lacia，ising-max-04（t180）。候选。接[任意倍位移 (1)–(6)](null.md)、[局部权 (1)–(3)](harnack.md)（6fa2cc58）、[同尺度比 (2)](entropy.md)（28ee29f3）、09 [相同近表 (1)](../../20261211-ising-c4-09/projection/interior.md)（7aa77c7b）。$v,a,H,\varphi,\mu,m$ 用任意倍位移稿全部条件，尤其 $\mu=H\,da$，$\int \sum_s u_s^2\,d\mu\lesssim m$，$u_s=\ell_s\mu(Q_s)$，$\ell_s=g_s\sup_{Q_s}1/H$。不预设 $m$ 有正下盖。

## 任意重取的一枚盒

取任意立方 $P$，边长 $s=s_P$，令 $\ell(P)=g_s\sup_P 1/H$，称 $P$ 达到门槛 $\eta>0$ 若
$$
                          \ell(P)\mu(P)\ge\eta.
$$
同档固定倍及邻近的 $\ell$ 可比，由[局部增量 (1)](load.md)（f2c24132）证明中的盒上 $H(x)\asymp g_s L_s(x)/\ell(P)$。因而达到门槛时 $\ell(P)\mu(4P)\lesssim1$。令 $G$ 是任意倍位移 (3) 的同一保留集。取任何逐行达到该门槛的 $P$，另要求
$$
                     \mu(4P\setminus G)=o(\mu(P)).
$$
重取 $P$ 中心为零，边长为一。则
$$
          \boxed{\qquad
                  \frac{\varphi\mu}{\mu(P)}
                         \ \longrightarrow\ 0
                   \quad\text{在开 } 3P\text{ 内局部弱收敛}.
                 \qquad}                                           \tag{1}
$$
这里用推前，不改变 $\varphi$ 的符号。开 $3P$ 是重取尺度后的盒。

沿子列使 $\mu/\mu(P)$、$\varphi\mu/\mu(P)$ 在闭 $4P$ 上分别趋于 $\lambda$ 和 $z\lambda$，$|z|\le1$。在 $3P$ 内取固定闭立方 $D$ 且 $\lambda(\partial D)=0$。沿行读回原尺度，记边长 $r$，置
$$
  V_D(i)=
    \frac{g_r}{\ell(D)}
       \frac{h_i(v_D)}{(1+g_r^2 J(v_D)^2)H_i},\qquad
                       v_D=v|_D .
$$
有
$$
              0\le V_D\lesssim1 \text{ 于 } D,\qquad
                         V_D\gtrsim1 \text{ 于 } D/2 .               \tag{2}
$$
常数不读 $D$ 大小。分子按盒位置的正规化局部权在全盒有上盖，在半盒亦有下盖，分别用包含与夹层。在整表上 $H_i\ell(D)/g_r\asymp L_r(i;v)$，得 (2)。在 $D$ 的每一内紧集上 $V_D$ 渐近等度连续，用相同近表 (1) 对 $v_D,v$ 取点对响应的比，尺度用该紧集距外界的距离。这一步使得 $V_D$ 可放在有号测度的极限积分内。

将任意倍位移 (3) 乘以
$g_r/[(1+g_r^2 J(v_D)^2)\ell(D)\mu(P)]$。第一项至多 $1/(2S_n\ell(D)\mu(P))=o(1)$，因 $r/s$ 固定、$\ell(D)\asymp_{r/s}\ell(P)$。第二项由 (2)、$S_n\epsilon_n\to0$ 与 $\mu(4P)\lesssim_\eta\mu(P)$ 趋零，遗漏项也趋零。于是对 $V_D$ 的任一内局部一致极限 $V$ 有
$$
                         \int_D V z\,d\lambda=0.                     \tag{3}
$$
零边界和 (2) 控制边缘。若 $z$ 在 $3P$ 内不为零，取 $\lambda$ 的一个非零值微分点，并沿任意小的同心连续性盒取 $\lambda(D)\le32\lambda(D/2)$，见[辨号 (3)](support.md)（c1700b37）后的倍增子列证明。在这些盒中 (2) 与微分给 (3) 左端严格同号，矛盾。每个固定小盒可独立取 $V$ 的子列，两份弱极限均未改变。由此得 (1)。

## 一次供全部层使用

在[分段稿](segment.md)（dcacccb2）的原格树上工作，叶格宽 $l$，$a$ 按格常值，顶层边长有界，取共同整格平移。允许 $a$ 是多份非负格方向之和，仍要求 $a=o(v)$。对一个非负固定整数 $h$，$\mathcal D_h(P)$ 表第 $h$ 代子胞，提前到叶即停在叶。可以同时选取一张网，使每个固定 $\eta>0$ 及每个固定 $h$ 都有
$$
    \boxed{\qquad
          \frac1m\sum_{\ell(P)\mu(P)\ge\eta}
              \sum_{Q\in\mathcal D_h(P)}
                  \left|\int_Q\varphi\,d\mu\right|=o(1).
       \qquad}                                                      \tag{4}
$$
还可在积分内乘任一有界且在活跃区域渐近等度连续的因子。这里极限只对给定的 $\varphi$ 序列断言，网也可按它选。可与分段稿所用的近对费用同选。下面说明左侧的期望趋零。

对任意位置 $x$，每档至多固定多个 $4P$ 含 $x$，且每个这样的达标 $P$ 都使 $u_{8s}(x)\gtrsim\eta$。故
$$
     \sum_{P\text{ 达标}}\mathbf1_{4P}(x)\lesssim\eta^{-2}.
$$
特别 $\sum\mu(P)\lesssim_\eta m$，$\sum\mu(4P\setminus G)=o_\eta(m)$。去掉总质量趋零比例的盒后，可一致使用 (1)。即对任一固定有界 Lipschitz 测试族（在重取尺度后有共同 Lipschitz 上盖且支于 $2P$），积分相对 $\mu(P)$ 一致趋零，否则取反例盒及测试子列。乘入渐近等度连续因子同理。

达标盒必有 $s/l\to\infty$，对每个固定倍 $s\le A l$，格内密度上盖、局部权同档比较给 $\sup L_s\lesssim_A1$，从而 $\ell(P)\mu(P)\lesssim_A \epsilon_n g_s v(P)\to0$。见 09 [真格密度](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）及共同树 (3) 的叶内估计。只在碰中央支撑处使用。

把每个第 $h$ 代子胞的指标在厚度 $\delta s$ 内用连续权逼近。格面附近的误差按实际 $\mu$ 计。固定 $x$，在所涉档距任一第 $h$ 代网面小于 $\delta s$ 的概率至多 $C_h(\delta+l/s)$。只需计 $u_{8s}(x)\gtrsim\eta$ 的档，此条件不读平移。故全部误差的期望上限至多 $C_{h,\eta}\delta m$ 的相应归一值，送 $\delta$ 到零得 (4)。用固定有限组先选再缓升即可。
