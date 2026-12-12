# 外部 Lorentz 不变性消去无穷多圈的总余量

ising-max-03，Lacia。2026-12-12 UTC。沿用[内腿偏迹 (1)–(5)](reset.md)的题定模型、增广网、符号和候选前提。记 $I_r$ 为只读 $D_r$ 内所有面记录的条件投影。用正能量谱锥、真空唯一和 Poincaré 协变。所有收敛都可按非主超滤子取，允许切线变化。不对余量作可和性要求。

## 单个空环

取单位向量列 $z_i$。给定两根不平行的空间推进 $g_1,g_2$，各取固定非零快度。设有 $r_i\to\infty,\ R_i/r_i\to\infty$，且

* $z_i$ 与只读 $D_{r_i}$ 和 $D_{R_i}^c$ 的向量的距离趋零。
* 对 $r_i\ll s_i\ll R_i$ 及 $g=g_1,g_2$，
  $$
    \sup_{C\in\mathcal M_{s_i}',\,\|C\|\le1}
       |\omega_{U_i(g) z_i}(C)-\omega_{z_i}(C)|=o(1).
                                                                    \tag{1}
  $$

则
$$
          \boxed{\qquad \|(1-I_{r_i})z_i\|=o(1) .\qquad}            \tag{2}
$$
即便有极多远处的小波动，(2) 也只支付一次 (1) 的代价。注意 (1) 容许随 $i$ 任意改变收缩，不能改成只检验固定局域测试。

将 $z_i$ 投到给定的两端记录上，写作 $F_i(u,y)$，误差为 $o(1)$。令 $\sigma_i$ 为[内腿偏迹 (2)](reset.md)，$\operatorname{Tr}\sigma_i=1+o(1)$。对上述 $g$ 固定，令 $\sigma_i^g=U_i(g)\sigma_i U_i(g)^*$。菱形及其 $g^{\pm1}$ 像相互至多放宽固定倍率 $K$，因而
$$
   \mathcal M_{s/K}\subset U(g)\mathcal M_s U(g)^*\subset\mathcal M_{Ks}.
$$
故在 (1) 两槽分别用[内腿偏迹 (3)](reset.md) 的首行，得
$$
            \|(\sigma_i^g-\sigma_i)|_{\mathcal M_{s_i}'}\|=o(1).
$$
再取 $s_i\ll a_i\ll b_i\ll R_i$。同稿 (3) 次行给两份态在 $\mathcal M_{b_i}$ 与同质量真空态之差均为 $o(1)$。由该稿 (5)，两份密度算子均可压到 $\mathcal O_{a_i}$ 而只损失 $o(1)$ 迹范数。压后取全部有界算子作对偶，再用该稿 (4) 以 $\mathcal M_{s_i}'$ 收缩代替每个对偶测试，得到
$$
             \boxed{\qquad\|\sigma_i^g-\sigma_i\|_1=o(1).\qquad}   \tag{3}
$$

这里有一份直接的谱障碍。记物理三动量为 $(D,\mathbf p)$，$p_0$ 为真空投影。若 $\operatorname{Tr}[(1-p_0)\sigma_i]$ 有正下界，按这份质量归一，用 $\sigma_i$ 在 $D>0$ 上读取 $\mathbf p/D$ 的概率分布。谱锥使底空间是闭单位圆盘，推进在此盘上的作用为连续分式变换。由 (3)，任一弱聚点是同时在两推进下不变的概率。对沿 $x$ 的正快度 $\tau$，相应变换使第一坐标增加
$$
      \frac{(1-v_x^2)\tanh\tau}{1+v_x\tanh\tau}.
$$
负快度改用反轴。取期望，测度只能支在该轴两个单位端点。另一推进给不交的支撑，矛盾。遂有
$$
      \int\!\left(\int |F_i(u,y)|^2d\pi_y-
                      \left|\int F_i(u,y)d\pi_y\right|^2\right)d\pi_u=o(1).
$$
这里用了 $D=0$ 只有真空、$\Omega=1$。两端联合律与边际积的密度一致趋一，故 $F_i$ 可在原二次范数下换成只读 $u$ 的行均值，得到 (2)。没有假设原态在非紧 Lorentz 群上一致连续。

## 可选半径的用法

令 $J_{r,R}$ 为给出 $D_r,D_R^c$ 全部面记录的条件投影。若 (1) 对任意 $s_i\to\infty$ 成立，且对每个固定 $K>1$
$$
      \lim_{r\to\infty}\lim_{\mathcal U}
                         \|(1-J_{r,Kr})z_i\|=0,                     \tag{4}
$$
则
$$
      \boxed{\qquad \lim_{r\to\infty}\lim_{\mathcal U}
                            \|(1-I_r)z_i\|=0 .\qquad}              \tag{5}
$$
反设左边为 $\eta>0$。取 $K_j\uparrow\infty$，每个 $j$ 先选固定 $r_j\ge j$ 使 (4) 的内极限小于 $1/j$，而 $(1-I_{r_j})$ 的内极限至少为 $\eta$。任选趋于无穷的充分慢的 $j(i)$，使第一误差小于 $2/j(i)$、第二误差大于 $\eta/2$。具体对 $i$ 取满足前 $j$ 对不等式的最大 $j\le i$，不存在时任取一。按超滤子 $j(i)\to\infty$。取 $r_i'=r_{j(i)}, R_i'=K_{j(i)}r_i'$ 即与 (2) 矛盾。只需 (4) 的外层下极限为零即可。

若另有物理能量谱紧性，由[双轴强紧性 (4) 后](../wing/compact.md#尾与紧性)的热时磨光及跨切线紧性，(5) 给强紧性。相反，弱零的单位向量列若满足上述能量紧性和 (1)，则有某个固定 $K$ 使 (4) 在所有充分大的半径上统一有正下界。即使计算得逐环误差任意缓慢趋零，也会排除此种逃逸。
