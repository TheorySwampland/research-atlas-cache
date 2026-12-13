# 共形条件下的球面柱与热窗

暂采用[热初级场](primary.md)的额外 E 前提，原磁切线及临界输入保持不变。另用 t16v [锐面分隔](../20261211-tangent-uniqueness/fk/sharp.md)、[开壳分隔](../20261211-tangent-uniqueness/box/markov.md)与 t16w [径向 Hilbert 空间](../20261211-conformal-locality/radial/space.md)。在 $v\in\mathbb R$、$n\in S^2$，$z=e^v n$ 记
$$
    \sigma_\circ(v,n)=e^{s v}\sigma(z),\qquad
    \epsilon_\circ(v,n)=e^{e v}\epsilon(z),
         \qquad s=\Delta_\sigma,\quad e=\Delta_\epsilon .
$$
$s$ 在本页是维数。$\epsilon_\circ$ 先按分离插入读取。$S^2$ 用单位球面积元 $dn$，$P(1)=p$。则两枚热插入的核为
$$
      K_\circ(v,n;w,m)
          =p^2[2\cosh(v-w)-2n\cdot m]^{-e}.
 \tag{1}
$$
经同一换元，有限柱段上的有界剖面 $b(v,n)$ 对应真实体积热表 $b_{\rm flat}(e^v n)=e^{(e-3)v}b(v,n)$。按此换元的[体整函数](volume.md)记为 $\mathcal D_\circ$。完整扣除使用 (1)。它对时间平移和反射不变，参数表和其余读数一同搬移。未假设真实格点在一张球上已经有周期时间或精确反演。

## 球面单层

时间零上的球面磁迹由共形变换从平面磁迹得到。具体地，单位球除一极点外用反演和刚性变换化为平面。每个避开极点的紧片上可按磁变换律用平面迹积分。不同选择所得定义相同，因为都可由单侧薄带逼近，二点奇性为距离的 $-2s$ 次幂，在二维面积上可积。用有限覆盖或按二阶矩略去极点，再用 Wick 给各阶逼近。球面律记 $\pi_\circ$。平面两侧的条件独立及公共资料恰为该面迹，搬移后得到
$$
        \mathcal F_{\rm in}\perp\!\!\!\perp\mathcal F_{\rm out}
             \mid \sigma_0^\circ,\qquad
        \mathcal F_{\rm in}\cap\mathcal F_{\rm out}=\sigma(\sigma_0^\circ),
        \qquad \sigma_v^\circ=\sigma_\circ(v,\cdot).
 \tag{2}
$$
删去一枚体点或球面点不会改变这些开集生成的资料，因任意光滑窗可按二次均方去掉其小邻域。平面与球面的共形映射在两开侧及其紧片上给概率代数同构，由磁矩的协变和矩决定性。因此 (2) 强化了仅用整个球面 germ 的描述。伸缩和反演给 $\sigma_v^\circ$ 一个平稳可逆 Markov 过程，$L^2(\pi_\circ)$ 正是原径向空间，记其转移为 $S_t=e^{-tD}$。这里 $D$ 是径向能量，非平移能量 $H$。

临界转移核 $k_t$ 对 $\pi_\circ$ 有
$$
             e^{-C_t}\le k_t\le e^{C_t},\qquad
        C_t\le C\max(1,t^{-2}),\quad t>0 .
 \tag{3}
$$
$t\le1$ 时两面距离可比于 $t$，把小球面切为 $O(t^{-2})$ 份直径 $\epsilon t$ 的片。逐片对另一面用[任意实背景赔率](../20261211-tangent-uniqueness/harnack/transfer.md#任意实场的端面赔率)和临界接线，再传到两个窄带及其迹。$t\ge1$ 用半群。故 $S_t$ 对正时间均为迹类。正时间轨道的体磁窗由各层面磁迹沿时间积分恢复。反向用单侧逼近。因而 Markov 过程的时间区间资料与相应体域一致。

## 球面上的有界热标签

在单位球绕 $n$ 的半径 $\rho$ 片内取非负平滑概率窗，按 $\rho$ 固定形状，可用依测地距的径向窗。以其磁迹平均构造[原磁平方截顶 (1)](cutoff.md)，期望及热荷取原临界空间上的真实球面读数。记归一结果为 $W^\circ_\rho(0,n)$。其热荷为一，取值至多 $C\rho^{-e}$。证明同该页 (2)，使用[初级系数 (3)](primary.md)或两点热荷的面迹传递。热荷对任何缩小球内的读数有 $C\rho^e$ 乘绝对一阶矩的上盖，截顶位置只需固定充分大一次。将此函数用柱时间平移到任意 $v$ 得 $W_\rho^\circ(v,n)$。也即只在 $\sigma_v^\circ$ 上应用同一有界函数。

对直径小于固定常数的柱面球，测距取时间差与球面测地距的最大值，$0<\rho\le r/C$。
$$
   \begin{aligned}
     \|E[W_\rho^\circ\mid{\rm out}_r]\|_\infty&\le C r^{-e},\\
     \|E[W_\rho^\circ-W_{\rho'}^\circ\mid{\rm out}_r]\|_\infty
               &\le C r^{-e}\big[(\rho/r)^\zeta+(\rho'/r)^\zeta\big].
   \end{aligned}
 \tag{4}
$$
第二行两半径均满足限制。可将中心先移回第零面，然后柱面的局部距离与平直距离有固定比较。由[热荷及热秩一](input.md)，两项都与中心热插入比较，余项按 (4)。单个投影的几何边界可用平直坐标内接的立方壳。测试条件资料时先用有界远端柱函数，再用一次范数连续性。每次投影还可将其替换为只读隔开内外的开壳的有界代表，由[开壳分隔](../20261211-tangent-uniqueness/box/markov.md)。因此多个互不接触的小盒里可逐个作局部替换。乘积减去无条件期望再对更大壳投影的上盖按[周期稿](periodic.md#允许的标签与标量)，此处 $d'=e$。证法仍为两点各投影一次，再作偶混合。邻近两半径相减的插值圆 $|w|\le\rho^{-\eta}$ 可用 $d'=e+2\eta<2$，由[放大插值](norm.md#允许把两标签之差放大)。特别两处时刻即使相同而空间分离，各自仍可用不同局部壳。

## 径向能量点型

由 (4) 在两端球面态之间配对，和[平直点型 (2)](operator.md)一样有
$$
      \|S_t\epsilon_\circ(0,n)S_t\|\le C t^{-e},
      \qquad
      \|S_t(\epsilon_\circ(0,n)-W_\rho^\circ(0,n))S_t\|
                                  \le C t^{-e}(\rho/t)^\zeta
 \tag{5}
$$
于 $0<\rho\le c t,\ 0<t\le1$。相容的带内矩阵元由此确定。严格时间序下逐枚插入与分离核一致。这里没有把 $\epsilon_\circ(0,n)$ 本身当作球面磁迹空间中的乘法算子。
