# 全标记空间中环带和的端点项

用[逐动量半群与零动量投影 (1)–(5)](fiber.md)、[序列估计 (4)–(6)](series.md)、[环带对偶](dual.md)、05 [二次势 (1)–(4)](../../20261211-ising-c4-05/energy/potential.md)及[零动量谱式 (1)–(4)](../../20261211-ising-c4-05/energy/band.md)。以下均为这些同题工作稿的条件推导。取 $\chi$ 为光滑环带分割，$\sum_s\chi(d/s)=1$，$s$ 遍历全部二幂，$d>0$。可用 $[1/2,2]$ 支撑，各前稿容许这一固定倍改动。$q(z)=|z|^2\chi(|z|)$。单点标记空间是 $\mathscr H$，$S_t(p)=e^{-tK_p}$，$UU^*$ 是[平移和投影](fiber.md#平移和空间的真实投影)。$Q_t$ 对应完整二次权 $|z|^2/2$，$\mathcal P_s$ 对应环带权 $s^2 q(z/s)$ 在零高度的极限。

## 结论

对正二幂 $h$ 定义
$$
              E_h=2Q_h-\sum_{s>h}\mathcal P_s .
$$
右边的和在 $\mathscr H$ 中绝对收敛。对每个 $v\in\mathscr H$、每个 $p\in\mathbb R^2$ 有
$$
 \boxed{\qquad
             \sum_h |\langle v,E_h\rangle|^2
                   \le C\mathfrak j_p(v)
                   \le C\|K_p^{1/2}v\|^2 .
 \qquad}                                                          \tag{1}
$$
因此在每个动量取逆半次幂，有限环带和同二次权的两高度差只相差有界的端点项。特别对 $0<h<R$ 为二幂，令 $W_{h,R}=\sum_{h<s\le R}\mathcal P_s$，则
$$
 \boxed{\begin{aligned}
    \sup_p\|K_p^{-1/2}[ W_{h,R}-2(Q_h-Q_R)]\|&\le C,\\
    \|K_0^{-1/2}(1-UU^*) W_{h,R}\|&\le C,\\
    \|K_0^{-1/2} W_{h,R}\|^2
                      &=\frac\pi3\int_h^R r^5 b_X(r)\,dr+O(1).
 \end{aligned}}                                                    \tag{2}
$$
第三行对**整个标记空间**成立。闭梯度以外的部分不提供对数增长。更准确地，该行所用投影只包括翻号偶真面读数的平移和梯度。

此外对任一 $t>0$ 有
$$
    \lim_{h\downarrow0,\,R\uparrow\infty} S_t(0)W_{h,R}
                          =2Q_t\qquad\text{弱收敛于 }\mathscr H .
                                                                    \tag{3}
$$
投影后的极限在[逐动量稿 (5)](fiber.md)是强极限。此处 (3) 的上下端点各走二幂，不要求同步变化。

## 宽度与高度不同时的投影界

写 $\mathcal P_{s,h}$ 为环带 $s$ 在正高度 $h$ 的单点标记向量。令 $N_\ell^0(F)$ 为[序列稿 (6)](series.md)的 $N_\ell$ 用一块 $\ell$ 片计算并除以 $\ell$，输入是单点向量 $F\in\mathscr H$ 在 $p$ 处的协变实现 $b_y e^{ip\cdot y} F(\tau_y\xi)$。也就是把平方按面积归一。以下所有界对 $p$ 一致。取
$$
        m_\eta(a)=
              \begin{cases}
                  a^{-1/4},&0<a\le1,\\
                  a^{-1/2-\eta},&a>1 .
              \end{cases}
$$
对某些统一 $\eta,\delta>0$，有
$$
 \begin{aligned}
 N_\ell^0(\mathcal P_{s,h}-\mathcal P_s)
       &\le C (h/s)^\delta s^{-1/2}m_\eta(\ell/s)
                                              &&(h<s),\\
 N_\ell^0(\mathcal P_{s,h})
       &\le C(s/h)^4 h^{-1/2}m_\eta(\ell/h)
                                              &&(s\le h).
 \end{aligned}                                                      \tag{4}
$$

首行先取 $s=1$。环带对偶及序列估计给不含 $h^\delta$ 的上盖，大半径处幂为 $1/2+\eta_0$，$\eta_0>0$。另一方面该差的 $\mathscr H$ 范数至多 $C h^\kappa$。单点测度 $\nu$ 中的 $2+\sigma$ 次范数有共同上盖，某个 $\sigma>0$。确实每一正高度 $a$ 的相对梯度有 $C a^{-3}$ 逐面上盖，见[环带对偶的局部矩](dual.md#局部标记矩)，而各相邻高度差的二次范数至多 $C a^\kappa$。插值再求和即可。故在一个稍小的仍严格大于二的指数下，该差至少有某个 $C h^{\delta_0}$ 的上盖。

对 $\ell\ge1$，以 $\ell$ 片上输入本身的二次积分代替投影积分，再对每个单位片 $B$ 换到本片的参考。记 $\rho$ 为该差以平移协变参考表示的一枚单点函数，$\rho_y$ 为其换为片心参考的相对坐标，$M^B$ 为片心参考测度。按联合测度 Hölder，
$$
 \begin{split}
 E\int_B |\rho_y|^2\left(1+\frac1{\ell m_{\widehat D}}\right)dM^B
 \le {}&\left(E\int_B |\rho_y|^{2a}\,dM^B\right)^{1/a}\\
  &\cdot\left(E\left[M^B(B)
             (1+(\ell m_{\widehat D})^{-1})^{a'}\right]\right)^{1/a'} .
 \end{split}
$$
其中 $D$ 是 $\ell$ 片，$\widehat D$ 是母片。取 $a>1$ 足够接近一，第一因子至多 $C h^{2\delta_0}$，因为单位片内两份正参考的比有确定上下界。第二因子由两种质量的正负矩一致有界。各片求和后除以面积得 $N_\ell^0\le C h^{\delta_0}$。$\ell<1$ 时同一证明需在一个单位片内取所有小片的逆母片质量的最大值，按[序列稿 (6)](series.md)证明末段的全部负矩，损失可取 $\ell^{-1/4}$。这里对 $\ell<1$ 在整单位片求和再按面积归一，同只在一小片计算的值相同，由平移协变。两个上盖插值，取 $\eta<\eta_0$，再换回 $s$ 的单位即可。

次行以 $h=1$ 为单位。上端是有界翻号偶读数，支撑在固定正高度紧片，上确界 $C s^4$，由清洁壳替换后对面积 $O(s^2)$ 和权幅 $O(s^2)$ 相乘得到。环带对偶的证明对任意这种随标记位置平移的上端读数同样适用，无须它离该标记点有水平间隔。具体地，与 $A_l^y$ 的条件响应由 $C s^4 B_y(l,c)$ 上盖，$c>0$ 固定小。其投到底面半径 $R$ 片的二次误差至多 $C s^4 l^{3/2} R^{-p_*}$，$p_*>1$ 为严格壁臂幂。把小窗先投至半宽 $c$ 的侧顶壁再减常数，更改远底面时该投影和振幅上盖不动，其余近端联合律的相对变化至多 $C R^{-p_*}$，由 [05 通量响应 (1)](../../20261211-ising-c4-05/energy/profile.md)同一补全步骤。正高度支撑允许对上端直接用 $C s^4$ 上盖，故[局部矩 (3)](dual.md)无需高度分解。[两端回差 (2)](residue.md)仅要求相对响应翻号奇及其分片的二次界。由此该稿及环带对偶 (4)–(6) 全部适用，保留一次 $s^4$；小于单位片的档仍按[序列稿 (6)](series.md)办理。得 (4) 次行。

## 只剩两个端点

对固定 $h>0$，$\mathcal P_{s,h}$ 的 $\mathscr H$ 范数在 $s\le h$ 时至多 $C(s/h)^4h^{-1/2}$，在 $s>h$ 时至多 $C s^{-1/2}$。由二次势的定义
$$
      E_h=\sum_{s\le h}\mathcal P_{s,h}
                   +\sum_{s>h}(\mathcal P_{s,h}-\mathcal P_s).
$$
按[逐动量稿 (2)](fiber.md)的投影望远镜，在 $v$ 的每档用按面积归一的 $J_{2\ell}^0(v)$。由 (4)，
$$
 |\langle v,E_h\rangle|
 \le C\sum_\ell J_{2\ell}^0(v)
       \left[\psi(\ell/h)+\sum_{s>h}(h/s)^\delta\psi(\ell/s)\right],
             \qquad \psi(a)=\sqrt a\,m_\eta(a).
$$
对数二幂指标中的两个核都绝对可和。按[序列稿 (4)](series.md)，$(J_\ell^0(v))_\ell$ 的平方和至多 $C\mathfrak j_p(v)$，故得 (1)。

$W_{h,R}-2(Q_h-Q_R)=E_R-E_h$，故 (2) 首式由 (1) 对偶得到。$Q_h,Q_R$ 都属于 $U$ 的像，且 $UU^*$ 与 $K_0$ 对易，所以第二式成立。第三式在投影后按[逐动量稿 (4)](fiber.md)是
$$
           \left\|\sum_{h<s\le R}\Lambda^{-1} C_s\right\|_0^2 .
$$
按 05 零动量谱式 (2)，与所示积分相差 $O(1)$，略去或加入一档可直接改用 $2h$ 为该稿下端点，因 $b_X(r)\lesssim r^{-6}$。正交余项的平方有界，得完整第三式。

最后对 $v\in\mathscr H$，按 (1) 对 $S_t(0)v$ 使用，$\langle v,S_t(0)E_h\rangle$ 在全部二幂 $h$ 处成平方可和列。两端故均趋零。由 $S_t(0)Q_h=Q_{t+h}$ 和 $\|Q_R\|\lesssim R^{-1/2}$ 得 (3)。这一步还给 $S_t(0)E_h$ 按任意离散长区间作算术平均后二次强趋零，费用为 $O_t(N^{-1/2})$，其中 $N$ 是端点个数。

以上把平移和之外的端点损失独立控制住。所示主项仍可能随对数长度增长，本页未得到排除 $\int_h^R r^5 b_X(r)\,dr$ 的新符号。
