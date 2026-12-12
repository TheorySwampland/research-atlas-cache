# 有孔平面上的法向速度

本页条件性采用 t13s 的[整面与切面极限][sharp]、[平面局部极限 (2)][sub]、[区域间密度界][mix]和 t13t 的[局部平移 (2)][translate]、[真面通量 (1)–(8)][flux]。记 $X$ 为任一实际磁切线，$P=\{t=0\}$，$\xi=X_P$，$\pi$ 为其律，$u_F=E[F\mid\xi]$，$A$ 为向上平移的正生成元。$F,G$ 先取离 $P$ 正距、紧支在 $t>0$ 的有界连续磁柱函数。递增指可以选取非负窗，且对每个读数坐标非减。

**候选结论。** 定义

$$
  J_{F,G}(f)=-\langle u_G,\mathcal R_3(f)u_F\rangle_{L^2(\pi)}
      \qquad (f\in C_c^\infty(P)).
$$

这是已扣除真面条件均值的法向通量。若 $F,G$ 均递增，则

$$
 \boxed{\quad J_{F,G}=J_{G,F}\ge0,\qquad
          J_{F,G}(P)=\langle u_G,A u_F\rangle.\quad}                \tag{1}
$$

左侧为有限正 Borel 测度。下文对每端也允许有界递增格读数的强极限，只需端点支持落在上述固定几何且 [sub] 的强条件极限成立。尚未证明任意有号 $F$ 都有 $J_{F,F}\ge0$。

## 一片的平移

设 $S=\bigcup_{j=1}^m S_j$ 为同一平面内相互有正距的闭矩形并，$H$ 是这些片迹的有界函数。令 $H_{j,b}$ 保持函数规则，把第 $j$ 片替换为平移到 $b$ 高度的同一片迹。由固定几何下的[双向相对密度][mix]，在 $|b|$ 充分小时，各片的联合律相对于边际乘积有统一上下界。可以逐片剥离，每片再分成有限个距其它片充分远的小块，按[带任意已知资料的密度界][sub]处理。因此 $H_{j,b}$ 不依赖零测集上的版本。

取光滑紧支 $f$，在 $S_j$ 的邻域恒等于 $c_j$。有

$$
    -\langle H,\mathcal R_3(f)u_F\rangle
       =\sum_j c_j\left.\frac{d}{db}E[F H_{j,b}]\right|_{b=0}.     \tag{2}
$$

验证符号。令 $\theta$ 为关于 $P$ 的反射，$T_{33}(z,t)$ 用[点壳代表][point]。$t>0$ 充分小时，利用真实平面的条件独立和反射，

$$
 E[H\operatorname{Cov}(T_{33}(z,t),F\mid\xi)]
  =\langle F H T_{33}(z,t)\rangle-\langle F H T_{33}(z,-t)\rangle .
$$

取速度 $v(z,t)=e_3 f(z)\chi(t/\varepsilon)$，$\chi$ 为光滑偶截断，在零附近恒一，正侧单调降至零。对移动第 $j$ 片的平移导数用[局部平移][translate]。过渡区与读数有正距即可，所用矩形可由略大的开集保护。对任意 $H$，先作有限个片函数的乘积和逼近，以片间密度比较和固定过渡层有界代表通过极限。于是导数和为 $T(e(v))$ 的配对。含 $\nabla f$ 的项与所有读数隔开固定正距，体积为 $O(\varepsilon)$，极限为零。含 $\chi'$ 的项为上式右边的负加权平均，权 $-\varepsilon^{-1}\chi'(t/\varepsilon)$ 在正侧积分为一。代入[通量强极限][flux]即得 (2)。

## 给底面后比较上下两次采样

现在取 $H=E[G\mid X_S]$。此时每片都有

$$
              E[F H_{j,b}]\ge E[F H_{j,-b}]\qquad (b>0) .           \tag{3}
$$

只需充分小的 $b$。在原格取 $G_R$ 的相应读数与 $S$ 的所有自旋，置 $H_R=E[G_R\mid\sigma_{S_R}]$。铁磁性保证 $H_R$ 是每个已知自旋的递增函数。在原格平面上下各取距离相同、物理距离趋于 $b$ 的两片。给定整个零平面，其余片记录固定。上片和 $F_R$ 受同一上半空间条件律支配，故条件协方差非负。下片与 $F_R$ 条件独立，且上、下片有相同条件边际。这就证明格版 (3)。

为把格版的函数规则也传到移动后的片上，先用[局部极限][sub]在未动的 $S$ 上将 $H_R$ 按二次范数逼近为固定有限个片迹的有界连续函数。未动、上移、下移三套资料对各片边际乘积的密度都双向一致有界，比较常数只依此时固定的片几何。各单片边际在竖直平移后不变，故同一逼近也控制两套移动后的 $H_R$。固定逼近由迹联合收敛通过，最后让逼近误差消失。这样没有假定给有限个面磁窗时仍有坐标单调性。由 (2) 的可微性，(3) 给出每个导数非负。

## 固定孔宽比例恢复全平面

在边长 $r$ 的正方网格中，每个格子保留同心边长 $r/2$ 的闭片。在渐大的有界方框内取这些片的并 $S(r)$，方框半径趋于无穷。则

$$
                E[G\mid X_{S(r)}]\longrightarrow u_G
                         \quad\text{于 }L^2.                      \tag{4}
$$

确实，对任何固定光滑紧支面窗 $q$，$4\mathbf1_{S(r)}q\rightharpoonup q$ 于普通 $L^2$。固定紧集上平面二点核给出的积分算子紧，因近对角半径 $l$ 内的行和为 $O(l^{2-2\gamma})$，$\gamma<3/4$，其余部分为 Hilbert–Schmidt 核。因此 $X_P(4\mathbf1_{S(r)}q)\to X_P(q)$ 于概率二次范数。先逼近有界连续柱函数，再用柱函数稠密性和正交投影的最佳逼近性，得到 (4)。这里不用片集嵌套。

给定 $f\ge0$ 光滑紧支，将其在每片附近改成该片格心的常数值，以固定缩放的光滑掩膜在格子内部插值，得 $f_r\ge0$。其支撑在固定紧集内，$\|f_r-f\|_\infty=O(r)$，$\operatorname{Lip}(f_r)\le C_f$。由[通量 (1)][flux]，有

$$
        \mathcal R_3(f_r)u_F\longrightarrow\mathcal R_3(f)u_F
                  \quad\text{于 }L^2 .
$$

先在任一充分小的固定正高度 $t$ 用有界点壳代表和一致收敛，替换成极限通量的两项误差合计至多 $C_F C_f t^\kappa$。先送 $r$ 再送 $t$。以 $H=E[G\mid X_{S(r)}]$、$f_r$ 应用 (2)–(3)，再用 (4)，即得正性。关键是始终保持插值的 Lipschitz 常数有界，没有将各个片的误差按片数累加。

## 总量

光滑紧支函数上的正泛函为正 Radon 测度。取从下趋向一的光滑圆盘截断。在[通量 (1)][flux] 的任一固定小正高度，水平尾部可积，截断误差趋零。高度趋零的误差由共同的 Lipschitz 上界控制。因此测度总量为 $-\langle u_G,\mathcal R_3(1)u_F\rangle=\langle u_G,A u_F\rangle$。对称性由同稿 (7) 得到。这就证明 (1)。

对固定片扫过支撑的推导，也给出任意有号 $F,G$ 时的等式 (2)、(4)，但此时不能使用 (3) 的符号。

[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[sub]: ../../20261211-tangent-uniqueness/fk/subplane.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[translate]: ../../20261211-conformal-locality/local/translation.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[point]: ../../20261211-conformal-locality/local/point.md
