# 任意实背景的中转与有序边界的比较

**ising-c4-05，条件证明。** 此页证明两项估计，接到[贴壁半环的收缩](annulus.md)与[平面响应的二阶矩](second.md)。采用 t13v 版本 `32a1470` 的[有序外壁相对投影 (1)](../20261211-ising-kac-fold/extremal/order.md)及 t13s `53550e6` 的[任意有号投影](../20261211-tangent-uniqueness/higher/signed.md)、[图样比较](../20261211-tangent-uniqueness/fk/mixing.md)、[有号分歧簇碰内盒](../20261211-tangent-uniqueness/fk/sector.md)和其全尺度输入。两端无外场时已有[中转 (4)](../20261211-tangent-uniqueness/harnack/extension.md)。此处用真实协方差替换零场二点，允许中转盒外任意场。

## 清洁中转盒

在任意有限铁磁 Ising 系统中，写 $\mu$ 为其律，$\Gamma$ 为协方差。设 $Q_R(z)$ 内部完整，除原临界最近邻键外无别的关联键，内部无场。边界和外部可有任意实场、钉扎和外部铁磁图。写 $G,q_s,g_s$ 为[本端的全格记号](patch.md)。对只读盒外的任意两递增函数 $f,h$，
$$
 \boxed{\quad \Gamma(f,h)\ \ge\
      c\,\Gamma(f,\sigma_z)\Gamma(h,\sigma_z)/q_R .\quad}            \tag{1}
$$
同一假设下，若 $|w-z|\le c_0 R$，则
$$
            \Gamma(f,\sigma_w)\asymp\Gamma(f,\sigma_z).              \tag{2}
$$
后者在 t13v 的[有限屏](../20261211-ising-kac-fold/modular/relay.md)已使用。这里只核对接入方式。

取 $s=\lfloor\delta R\rfloor$，$\delta>0$ 充分小固定。以 $\rho$ 表全格在 $Q_s(z)$ 里的边际，$\nu$ 表 $\mu$ 的同一区边际。对任一内图样 $u$，
$$
 \Gamma(f,\mathbf1_u)=
    \rho(u)\,\Gamma(f,\sigma_z)
         \left[\ell(u)+O(\delta^\gamma/g_s)\right],
 \qquad |\ell(u)|\le C/g_s .                                         \tag{3}
$$
这里 $\ell(u)$ 是原格给定 $u$ 时的远端磁化与 $G(z,y)$ 之比的极限。在 $\mu$ 的外壁上，带有权重 $f-E f$ 的边际有号测度总质量为零。其正、负部分等质量，前者随机支配后者，因为与任意壁上递增函数配对非负（FKG）。用有限有序耦合将它分解成非负加权的有序图样之差。每项上套 t13v [相对投影 (1)](../20261211-ising-kac-fold/extremal/order.md)，误差随该项自身的中心磁化差，故可以求和。$\mathbf1_u$ 的一次范数恰为 $\rho(u)$。这给出 (3)。改用 $\sigma_w$ 时原格磁荷为一，按相对投影直接测单点时须注意其一次范数为一。为避免 $1/g_s$ 损失，取 $s=\lfloor2c_0 R\rfloor$，于是 $|w-z|\le\lfloor s/2\rfloor$。先在 $w$ 附近取半宽 $\lfloor s/4\rfloor$ 的小盒，用该盒边界对 $\sigma_w$ 的预测作测试。预测上确界 $C g_s$，磁荷仍为一，选 $c_0$ 足够小即得 (2)。

由全格不同外壁与内盒的相对密度比较，$\nu(u)/\rho(u)$ 在常数区间内。这只需将固定外壁的全格条件律混合，不要求外部模型与全格相同。且
$$
                   E_\rho\ell^2\ge c/q_s ,
$$
因为 $\ell$ 与盒内自旋均值的内积为一，该均值的二阶矩至多 $Cq_s$。给定内盒后，$f,h$ 的条件协方差仍非负。于是
$$
 \Gamma(f,h)\ge
        \sum_u\frac{\Gamma(f,\mathbf1_u)\Gamma(h,\mathbf1_u)}{\nu(u)}.
$$
将 (3) 用于两份，主项系数至少 $c/q_s$，两项交叉误差和误差平方合计至多 $C\delta^\gamma/q_s$。先取 $\delta$ 小，再用 $q_s\asymp_\delta q_R$ 证明 (1)。$R$ 有界可只给定 $\sigma_z$，使用二值条件期望和 FKG。无限体积下只在相应局部律有极限时应用。

## 一枚外点对一片内部记录

对任意站 $e$ 和一组站 $U$，设有一层分隔记录 $J$ 使得给出 $J$ 后 $e,U$ 条件独立。在有号背景下，若
$$
     \sup_{u,j}\frac{\mu(U=u\mid J=j)}{\mu(U=u)}\le C_0 ,
$$
则
$$
 \left|E_\mu[\sigma_e\mid U=u]-E_\mu\sigma_e\right|
       \le 4C_0\Pr_\mu(C_e\cap J\ne\varnothing).                   \tag{4}
$$
$C_e$ 是两份 $\mu$ 样本的分歧域实簇，若 $e$ 非分歧则取空。事实上左端是 $\sigma_e$ 与一个绝对值至多 $C_0$ 的 $J$ 函数的协方差。在双副本差表达式中，未碰 $J$ 时可交换整个分歧簇的两份符号，乘积均值为零。$C_0$ 的上盖可用 t13s [任意实场赔率 (3)](../20261211-tangent-uniqueness/box/posterior.md)与缓冲内的有限片分割。若 $U$ 直径 $O(r)$，到 $J$ 的距离至少 $\epsilon r$，沿完整半空间或其删图，取足够小的 $c\epsilon r$ 方块逐块条件。给定已测片后删去它们，将相邻作用放进场，在当前片与 $J$ 间用赔率界。去场后补图上盖于全格接线比较，故每片费用有界，乘积至多 $C_\epsilon$。这个论证只要求 $U$ 能作固定数量小片的分割。

设 $J$ 可以用至多 $C_\epsilon$ 枚半宽 $c_\epsilon r$ 的小盒覆盖，每盒有完整无场大倍缓冲避开 $e$。由 t13s [有号分歧簇稿的 $f_i\ge c g_s p_4$](../20261211-tangent-uniqueness/fk/sector.md)，碰到其中一盒的概率至多 $C_\epsilon\Gamma(\sigma_e,\sigma_{z'})/g_r$，其中 $z'$ 是盒心。若盒心能由 (2) 的有限步链与共同 $z_r$ 相连，得
$$
 \operatorname{osc}_u E_\mu[\sigma_e\mid U=u]
        \le C_\epsilon\,\Gamma(\sigma_e,\sigma_{z_r})/g_r .          \tag{5}
$$
(5) 对任意正概率图样成立，因而给出极端正、负记录之差的界。
