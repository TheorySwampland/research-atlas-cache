# 给定任意外底面时的两项壁上估计

Lacia，ising-07。固定三维最近邻临界零场无限自由态。$\pi$ 为真实原格底面 $\xi=(\sigma_{i,0})_{i\in\mathbb Z^2}$ 的律。使用 [05 实际底面的二阶矩 (4)–(6)、(9)](../../20261211-ising-c4-05/second.md)、[严格壁臂](../../20261211-conformal-locality/surface/arm.md)、[共同实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)和[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的候选输入。$g_n^2=E[\sigma_0\sigma_{(n,0,0)}]$，取 $1/2<\alpha<1$ 使 $g_t/g_d\le C(d/t)^\alpha$，$1\le d\le t$。格距按最大范数。$\nabla_i$ 表将 $i$ 站由负改正的**全差**。底面条件律上的各单站概率有共同正下盖，故全差平方和与单站条件方差和等价。

固定任一组底面自旋后，使用剩余格图上的 Gibbs 核。任意共同钉扎及实场的无限域版本可由有限域耗尽。任意边界的差至多同一删图零场正负边界差，再用 GKS 补回全格，原模型临界无自发磁化给唯一性，见[整面热浴稿的整面段](../../20261211-ising-c4-05/layer.md#给定底面的统一方差界)。故后文条件律可在每个外底面图样下用相同版本。所有比较均在钉扎后余图上作。

## 局部振幅与平方和

令 $a_i(d)$ 为 [05 的 $a_i^*$](../../20261211-ising-c4-05/second.md) 在半宽 $\lfloor d/32\rfloor$ 的上半盒侧顶振幅。取 $d$ 小于一固定门槛时直接置一。它只读 $i$ 附近 $d/8$ 以内的底面。对 $i$ 本身改成任一值，振幅仅改变固定倍数，因只有根站实场改变，其均值变换的导数有双向界。下半盒给相同振幅。对任一边长至多 $C_0d$ 的面格块 $B$，
$$
             \boxed{\qquad
               \left\|\sum_{i\in B} a_i(d)^2\right\|_{L^2(\pi)}
                                \le C_{C_0}/d .
             \qquad}                                                \tag{1}
$$
证明用[随机能量稿 (4)–(5)](../../20261211-ising-c4-05/energy/measure.md)的近端剥离，此处给出格站版。设 $1<p<3/2$ 为严格壁臂幂。两站距离 $l$ 写成 $s=(1+l)\wedge d$。由[两段比较 (5)、(9)](../../20261211-ising-c4-05/second.md)和严格壁臂，
$$
         a_i(d)\le C a_i(c s)(s/d)^p,\qquad
           E_\pi[a_i(c s)^2]\le C s^{-3},
$$
$c$ 取足够小的固定数，参数向下取整并保留小档约定。第一式在固定倍率由 Harnack 与单调性，在大倍率时将振幅换为距根 $d$ 的清洁磁点协方差除 $g_d$，经 $c s$ 侧顶中转，第二段由贴壁幂上盖。也可直接用随机能量稿 (4) 的 $h=1$ 格单位版本，根与最小尺度低窗用有界格路比较。$i\ne j$ 时两个 $a(c s)$ 只读相隔正比例的两小片，共同实场赔率给乘积期望上盖。$i=j$ 时 $s=1$，直接用小档界。故
$$
      E_\pi[a_i(d)^2 a_j(d)^2]\le C d^{-4p}s^{4p-6}.
$$
固定 $i$ 求和，$j$ 的一环有 $O(s^2)$ 站，$4p-4>0$，因此总和 $O(d^{-4})$。再对 $i$ 求和即证 (1)。若所读底面在某更大给定区域内，与额外钉扎相隔固定比例的 $d$，则同式对该条件律也成立，直接比较相对密度。

## 远资料的条件概率比

取底面已知组 $E$，$i\in E$，$d\le\operatorname{dist}(i,E^c)$，$d\ge1$。另可已知任意共同钉扎资料，取在底面上。对离 $i$ 至少 $t\ge d$ 的一组尚未给出的底面记录 $C_t$，令 $p_\pm$ 为在 $E\setminus\{i\}$ 图样及 $\xi_i=\pm1$ 下的 $C_t$ 条件律。则逐图样有
$$
       \boxed{\qquad
             \left|\frac{d p_+}{d p_-}-1\right|
                         \le C a_i(d)(d/t)^\alpha .
          \qquad}                                                   \tag{2}
$$
在 $d$ 有界时这是[共同实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)及单站有限能。一般 $d$ 时 $i$ 的水平邻居固定。给出 $C_t$ 前后比较 $i$ 的对数赔率，只须比较去掉 $i$ 后两枚竖直邻居在实场插值下的磁化，沿 $[-\beta_c,\beta_c]$ 积分各一次。上邻居给出半宽 $\lfloor d/32\rfloor$ 的上半盒侧顶后，与 $C_t$ 独立，其条件均值的振幅由 FKG 至多 $C a_i(d)$。而侧顶边际在给出 $C_t$ 前后的密度相差至多 $C(d/t)^\alpha$，由分离赔率比较。下侧同理。故对数赔率差有同阶上盖，Bayes 与有限能得 (2)。该证明也控制任意两份远记录使单站对数赔率发生的变化。

## 高度测试与磁窗的比较

令 $\Lambda$ 为边长 $R$ 的底面方片，取其中心为原点，允许半格取整。取一枚固定光滑非负体概率窗，支在 $(0,0,1)$ 的充分小邻域。$H_R$ 表以此窗按长度 $R$ 放大后的磁平均，除以 $g_R$，即各格站权为 $R^{-3}g_R^{-1}$ 乘缩放后的窗值。$h_R=E[H_R\mid \xi]$。记内方片 $U\subset I\subset\Lambda$，$\operatorname{dist}(U,I^c)\ge\delta R$，$0<\delta<1$ 固定。取 $m\ge\epsilon R$，$0<\epsilon<1$ 亦固定。

对两份 $U$ 外完整底面图样 $\eta,\tilde\eta$，假定它们在 $I\setminus U$ 一致。令 $p,\tilde p$ 为给定它们后的 $U$ 内律，记 $r=p/\tilde p$。取高度 $m$ 整面上的任一有界函数 $Z$，记 $z(u)=E[Z\mid u,\eta]$，$\tilde h(u)=h_R(u,\tilde\eta)$。对于 $U$ 上任何实递增 $F$，
$$
      \boxed{\qquad
         |\operatorname{Cov}_p(F,z)|
              \le C_{\delta,\epsilon}\|Z\|_\infty
                              \operatorname{Cov}_{\tilde p}(F,\tilde h).
           \qquad}                                                  \tag{3}
$$
常数不依赖图样。这里 $Z$ 可依赖已固定的外部参数。

确实 $r$ 有双向界，由 $U$ 与 $I^c$ 在给定中间记录后的赔率比较。取 $d=c_{\delta,\epsilon}R$ 充分小固定倍，$i\in U$。上一节单站对数赔率的两份背景版本给 $|\nabla_i r|\le C_\delta a_i(d)$。此处在改动 $i$ 时将 $I$ 内其余站固定，且 $a_i(d)$ 在两份背景完全相同。给定整面时，翻动 $i$ 对上面的影响只经过上邻居的实场变化。仍用半盒侧顶，$\big|\nabla_i z\big|\le C\|Z\|_\infty a_i(d)$。而[05 贴壁根 (4)–(5)](../../20261211-ising-c4-05/second.md)及固定比例 Harnack 在磁窗的每个站给
$$
                           \nabla_i\tilde h\ge c_{\delta,\epsilon}\, a_i(d).
$$
窗口权求和时正消去一份 $g_R$。因而 $C_{\delta,\epsilon}\|Z\|_\infty\tilde h\pm r(z-E_p z)$ 均递增。对 $\tilde p$ 用条件 FKG，且 $E_{\tilde p}r(z-E_p z)=0$，得 (3)。若 $Z$ 起初只在几乎处处有界，可选取该条件律下的有界版本；有限底面变量各图样均有正条件概率。
