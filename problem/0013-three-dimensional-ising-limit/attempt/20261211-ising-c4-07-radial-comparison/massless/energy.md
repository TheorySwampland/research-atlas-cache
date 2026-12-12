# 不区分翻号的局域实向量低能界

本页用 c4-08 [实空间投影 (1) 的纤维对换][screen] 的思路，将目标指数降为严格大于 $1/2$。这样只需 t13s 的[任意共同实场赔率][odds]、[严格磁上幂][power]、[片迹条件资料][piece]，以及 t13v [楔对偶和局域代数][wedge]。不需要界面臂的额外指数或偶融合。固定一枚实际切线。对 $z\in V(Q_r)$ 且 $\langle\Omega,z\rangle=0$，有
$$
     \|e^{-tD}z\|\le C(1+\log(t/r))(r/t)^\alpha\|z\|
                      \quad(t\ge2r),\qquad\alpha>1/2 .             \tag{1}
$$
$V(Q_r)$ 是零时面圆盘代数自伴元作用于真空的实闭包。与[推进稿](boost.md)接合时可取任意 $1/2<p'<\alpha$ 将右边改为 $C_{p'}(r/t)^{p'}\|z\|$。

## 内片与外部的对换

以 $u$ 为零时面半宽 $2r$ 的方片，$m_s$ 为从其边界到同心半宽 $s$ 方片的方环，$v_s$ 是剩下的外部。这里 $s\ge4r$。$P_A$ 是给定记录 $A$ 的面条件期望，$u^c=(m_s,v_s)$。有
$$
      \|(P_{u^c}-P_{m_s})z\|
                 \le C(r/s)^\alpha\|z\| .                          \tag{2}
$$
给定 $m_s$ 后，以 $\nu,\rho$ 为 $u,v_s$ 的条件边际，$\theta_v(u)^2$ 为联合律对其积的密度。按[片迹条件赔率][piece]，$\|\theta_v-1\|_\infty\le C(r/s)^\alpha=\delta$。这只用了格上固定任意记录时近端 $u$ 与远端 $v_s$ 的有号场比较，随后给片迹条件。乘以 $\theta_v$ 后局域自伴元作用为 $J\otimes1$，可依赖 $m_s$，理由同[跨纤维稿 (2)](transfer.md)。先取 $z$ 在此表示为 $J\theta_v$，则 $P_{u^c}z$ 由
$$
                 F(v)=\langle\theta_v,J\theta_v\rangle_\nu
$$
给出。令 $\bar\theta=\int\theta_v d\rho(v)$。与常数 $\langle\bar\theta,J\bar\theta\rangle$ 的差至多
$$
       2\delta\,(\|J\theta_v\|_\nu+\|J\bar\theta\|_\nu).
$$
这里使用自伴性将 $J$ 从小差转到整向量上。对 $\rho$ 取二次范数并用 Jensen，再平方对 $m_s$ 积分得 (2)。最后取实闭包。没有使用 $J$ 的算子范数。

## 与高面测试配对

设 $G$ 为高度 $t$ 的整面记录，$b$ 是该面任意二次可积测试。按锐面分隔写 $w=e^{-tD}b=E[b(G)\mid u,u^c]$。对于 $t\ge8r$，有
$$
       \|(1-P_{u^c})w\|
            \le C(r/t)^\alpha\|b\| .                               \tag{3}
$$
给定 $u^c$ 后，$u$ 与 $G$ 的联合律对条件边际积的相对误差至多 $C(r/t)^\alpha$，仍由[片迹条件赔率][piece]，给定的记录只在零时面，$G$ 可由远处开域中的体资料恢复。故两种条件均值之差至多 $C(r/t)^\alpha E[|b(G)|\mid u^c]$，即得 (3)。

以 $s=4r,8r,\ldots,S$（$t/2<S\le t$）将 $P_{u^c}z$ 展开成首项 $P_{m_{4r}}z$、差项 $P_{m_{2s}}z-P_{m_s}z$ 和末项 $P_{u^c}z-P_{m_S}z$。差项由 (2) 的上盖是 $C(r/s)^\alpha\|z\|$，末项是 $C(r/t)^\alpha\|z\|$。每个首项和差项均中心化，只读半宽至多 $2s$ 的零时面片，与 $b(G)$ 配对时由无条件赔率比较再多一个 $C(s/t)^\alpha$，首项取 $s=4r$。因此
$$
   |\langle P_{u^c} z,w\rangle|
        \le C(1+\log(t/r))(r/t)^\alpha\|z\|\|b\| .
$$
余下 $\langle z,(1-P_{u^c})w\rangle$ 由 (3) 支付。对 $b$ 取对偶、固定倍率范围用收缩性即得 (1)。

## 同时排除两个翻号扇区

现在[壳稿](shell.md)与[单纤维稿](fiber.md)中可将 $P_0$ 一律换成完整的 $E>0,M=0$ 投影。源向量允许任意实中心化面柱函数，选可数余弦、正弦减均值即可。若另限翻号奇，则取正弦。壳稿 (6) 的低能界用 (1) 及谱投影估计
$$
   \|\mathbf1_{[0,\delta]}(D)z\|
               \le e\|e^{-D/\delta}z\| .
$$
[原函数稿](primitive.md)末节也只需 (1)，因为标量零质量波的范数增长恰为 $s^{-1/2}$。其余步骤没有使用翻号。故在原列候选前提中，用本页低能界代替严格偶低能界后，每一枚实际切线的完整非真空物理空间均无 $M=0$ 谱投影。

[screen]: ../../20261211-ising-c4-08-even-spectrum/screen.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
