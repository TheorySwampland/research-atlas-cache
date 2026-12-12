# 固定一枚格点自旋的平移 Ward 公式

Lacia，`ising-trace`。调用[原格平移 (1)–(4)](translation.md)、[幂精度守恒 (3)](force.md)、[外壳 (1)–(4)](shell.md)、[接触常数 (1)–(4)](coefficient.md)和 [t16v 磁偶极 (2)][dipole]（`8ae28ad0`）、[磁荷 (2)][rank]（`176765b9`）。后两项分别控制一阶和零阶。这里要把光滑窗公式加强到一个原格格点，且允许任意远读数，包括概率极小的外部图样。没有在带外场的平移非不变态中直接使用平移微分。

## 命题

令 $v$ 为支在开单位立方内的光滑三维速度，$p$ 为 $\|p\|_\infty\le2R$ 的一枚原格点。令 $G$ 仅读半径 $6R$ 开盒外的自旋，可积。取充分小的固定 $\delta>0$，$d=\lfloor R^{1-\delta}\rfloor$，$\ell=2^m$ 为 $[d/200,d/100)$ 内的二幂。$T^{[m]}$ 为[接触常数 (1)](coefficient.md)中的 $T^\circ$ 换 $S^{[m]}$ 的截断。写
$$
       U_R(v)=\sum_z Dv(z/R):T^{[m]}(z),\qquad
         \nabla_{\rm c}\sigma_p=
               ((\sigma_{p+e_i}-\sigma_{p-e_i})/2)_{1\le i\le 3}.
$$
对某 $\epsilon>0$，有
$$
 \boxed{\begin{aligned}
       |E[U_R(v)G]|&\le C_v R^{-\epsilon}E|G|,\\
  |E[(U_R(v)\sigma_p-
       R v(p/R)\cdot\nabla_{\rm c}\sigma_p)G]|
                     &\le C_v R^{-\epsilon} g_R E|G| .
 \end{aligned}}                                                     \tag{1}
$$
$C_v$ 只用有限阶光滑范数。第二式的 $g_R$ 是单枚原格自旋的外磁单位。两式用**同一截断**，任意外图样均可用。将自旋换为平滑的 $X_R(f)$ 后，还可把 $T^{[m]}$ 换为 $T^\circ$，见末节。没有对未截断且与外图样重叠的原格乘积声称逐点第二式。

## 无磁标的局部公式

在尺度 $d\le q\le C R$，取固定小比例盒内的光滑紧支速度，在其固定倍盒外取任意可积测试。用 $q$ 作母尺度、同一 $\ell$ 截断，第一式成立，误差为
$$
                  C_v(q^{-\tau}+q^3\ell^{-3-\tau})E|G| .             \tag{2}
$$
事实上，先用[守恒 (3)–(4)](force.md)作用于 $B+I A_q(I)/3$，固定倍放一层可由邻接面与相对密度上盖把二次界改成外预测上确界。再由[外壳 (3)](shell.md)逐站换为 $S$，对任意外测试系数代价 $O(q^{-3-\tau})$，$V$ 不配分离读数。外壳截断付后一项。允许 $q$ 改动固定倍数。$\tau$ 可取充分小且不依赖 $\delta$。取 $\delta$ 小保证 $R^3\ell^{-3-\tau}$ 有负幂。即得第一式。

取径向 $\chi$，单位球内为一、半径二外为零。将物理速度 $R v(z/R)$ 分为乘 $\chi((z-p)/d)$ 的近段和余下的远段。用到 $p$ 的距离 $q\asymp d,\ldots,R$ 作二幂分割，在每带细分到固定个半径 $c q$ 的片。分割的是速度，求导后合并。每片速度在自己的单位下只需 $C_v R/q$ 倍费用。$c$ 固定足够小，四倍缓冲不碰 $p$ 及远图样。可先将 $\sigma_p$ 代为半径 $c' q$ 盒外的磁预测，费用 $C g_q$。这里取第一式的截断比例要小于所留余量，必要时将 $100,200$ 同乘固定倍数。于是远段配 $\sigma_p G$ 的费用至多
$$
     C_v E|G|\sum_q(R/q)g_q(q^{-\tau}+q^3\ell^{-3-\tau})
                                    \le C'_v R^{-\epsilon}g_R E|G|.
$$
末步用 $g_q/g_R\lesssim (R/q)^\gamma$，$\delta>0$ 足够小。

## 常速度的偶极

近段对 $v$ 作一阶 Taylor 展开。取常速度项为 $e_i$。剥出 $R/d$ 因子，其应变权在 $d\le|z-p|\le2d$。乘 $\sigma_p$ 后，分别将自旋和应力移到各自半径 $d/10$ 的小壳，外配对不变。每项的两端上盖至多 $C g_d$ 和 $C d^{-3}$，后者由[外壳 (3)](shell.md)、固定模板外预测和 $\ell\asymp d$。代换后求和的局部奇读数范数至多 $C g_d$，关于过 $p$ 的第 $i$ 镜为奇。由[偶极 (2)][dipole]，恢复 $R/d$ 后，所得配对是
$$
            a_R' R\, E[\delta_i\sigma_p\,G]
                      +O((d/R)^\zeta g_R E|G|),                    \tag{3}
$$
其中 $|a_R'|\le C$，$\zeta>0$，$\delta_i$ 为中心差。系数与 $p,G$ 无关，立方对称使三轴相同。这里的 $a_R'$ 只是一个待定系数。

## 紧邻磁标时先对齐中心

线性速度的应变在半径 $2d$ 内有一致上盖，Taylor 余项的应变上盖为 $C_v d/R$。对 $T^{[m]}$ 进行分层。用[外壳 (1)–(2)](shell.md)的 $k_j$ 和 $\Pi a_m$，$V$ 用固定尺度；$B$ 写成从固定小半径到 $\ell$ 的逐倍预测差及 $Q_\ell B$。这样每个尺度 $r\le C d$ 的一个分量 $U$ 满足
$$
       \operatorname{supp}U\subset Q_{C r},\quad
       \|U\|_\infty\le C r^{-3},\qquad Q_{C' r}U=0
$$
（末壳不要求最后一项）。故在配 $\sigma_p G$ 时只需 $|z-p|\le C''r$；末壳 $r=\ell\asymp d$ 时此项由速度截断给出。对任意 $|w|\le1$ 的这种权，把 $p$ 移到零，有
$$
    \sum_{|a|\le C''r} w(a) E[(\tau_a U)\sigma_0 G]
              =\sum_a w(a)E[\tau_a(U\sigma_{-a})G] .                \tag{4}
$$
直接对每枚 $\sigma_{-a}$ 分别计一次范数会损失 $1/g_r$。右侧先作原格平移 Taylor 展开，再合并所有磁腿。

给出细节。由[原格平移 (3)](translation.md)的递推，对任意支在半径 $C r$ 内的翻号奇读数 $W$，$r\le C d$，任意固定 $k$ 阶单位差分均满足
$$
    \left|E[\tau_b\Delta^\alpha W\,G]\right|
      \le C_{k,\delta} R^{-k}(g_R/g_r) E|W|\,E|G|
                                 \quad(|b|\le C'''r,\ |\alpha|=k). \tag{5}
$$
在该稿 (3) 中末项将差分移给格窗后，逐个平移的读数均翻号奇，尺度 $u$ 的分离外预测上盖可由[普通混合 (3)][base]改为 $C(g_u/g_r)E|W|$。取收缩常数足够小，支付从 $u$ 到 $R$ 的 $(R/u)^\gamma$，初值的任意高幂余量也可由 $r\le C R^{1-\delta}$ 吸收。

对每个固定 $a$，在零位移对 $b\mapsto E[\tau_b(U\sigma_{-a})G]$ 作到 $k-1$ 阶的 Newton 展开，取 $b=a$。对负整数位移，可用同一零点前差分多项式与余项向负方向递推，误差至多 $C_k(1+|a|)^k$ 乘邻域内 $k$ 阶混合差分上盖。多维可逐轴展开并截总阶。由 (5)，余项总费用
$$
                 C_k(r/R)^k (g_R/g_r)E|G|.
$$
取 $k\delta>2$，该项即使在 $O(\log R)$ 档求和也是 $g_R$ 乘严格负幂。每个阶数 $l<k$ 的系数已在 (4) 中合并成 $U$ 乘权重上盖 $C_k r^l$ 的局部磁和，故一次范数至多 $C_k r^l g_r$。对 $l\ge1$ 再用 (5) 即得 $C_k(r/R)^l g_R E|G|$。对 $l=0$ 用[有号投影 (2)][rank]，只剩一个有界系数乘 $E[\sigma_p G]$，误差 $C(r/R)^\zeta g_R E|G|$。

因此一次速度项的主系数对 $Dv(p/R)$ 线性且立方不变，只能是 $b_R'\operatorname{div}v(p/R)$，$|b_R'|\le C(1+\log R)$。二次及以上 Taylor 余项按相同上盖，额外因子 $d/R$ 已够。合并 (3)，得到 (1) 第二行把右侧待减主项换成
$$
      a_R' R v(p/R)\cdot\nabla_{\rm c}\sigma_p
                       + b_R'(\operatorname{div}v)(p/R)\,\sigma_p.    \tag{6}
$$


## 两个无关的定标测试

取非负光滑窗 $f$ 在原点附近，$g$ 在 $8 e_1$ 附近，均有正积分。以 $a_R=R^{-3}/g_R$ 将 (6) 乘 $a_R f(p/R)$ 求和，取 $G=X_R(g)$。第一项按中心差分部给 $a_R' E[X_R(-\operatorname{div}(v f))G]+O(R^{-2})$。同一左边可用[接触常数 (2)](coefficient.md)，截断只付 $C R^3\ell^{-3-\tau}$，而远窗一项为零。故
$$
  (a_R'-1) E[X_R(-\operatorname{div}(v f))G]
             +b_R' E[X_R(f\operatorname{div}v)G]=O(R^{-\epsilon}).
$$
先取 $v=e_1$ 于 $f$ 附近。第二项为零，第一项乘数有统一正下界。在任一实际切线它是朝另一窗方向的二点导数的正权平均；径向二点严格递减且凸（正时间转移及远处衰减），故导数严格负，取支撑足够小，紧性给下界。再取 $v(x)=x/3$ 于 $f$ 附近，$E[X_R(f)G]$ 有统一正下界。得到 $|a_R'-1|+|b_R'|\le C R^{-\epsilon}$。用[偶极上盖 (2)][dipole]和普通磁混合代回即证 (1)。

对支在半径二开盒的光滑 $f$，(1) 的同一求和还给
$$
  \left|
      E\left[\left(\sum_z Dv(z/R):T^\circ(z)\right) X_R(f)\,G\right]
           -E[X_R(-\operatorname{div}(v f))G]\right|
                            \le C_{v,f} R^{-\epsilon} E|G| .        \tag{7}
$$
将截断换回原函数的代价由上确界尾乘 $E|X_R(f)G|\le C_f E|G|$ 支付。中心差余项也由同样的分离上盖支付。$f$ 在速度区外的部分可再乘任意固定截断，只要保留缓冲。对给定数目的互离格点，可在各点分别作常速度和接触处理，别的点先换为其小盒外预测。本页没有要求 $G$ 先收敛到某个连续读数。

[dipole]: ../20261211-tangent-uniqueness/defect/mirror-rank.md
[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[base]: ../20261211-conformal-locality/field/base.md
