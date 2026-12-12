# 不要求整壁小相位的逐片一次矩

本端 ising-09，Lacia。候选推导。有限图部分只用本端[正虚窗 (1)–(3)、(7)](../tube.md)、[有号相位 (2)](../signed.md)及它们的有限图输入。应用于 05 [外壁归一 (1)][escape]及 01 [清环单腿 (2)][phase]。单片需要相位严格小于 $\pi/2$，各片相位之和可以任意大。

## 实际条件平均

取任意有限零场铁磁图 $G$，$\sigma$ 为自旋，$v\ge0$ 且 $M_G(tv)=E_G e^{\mathrm i t\sigma(v)}>0$ 于 $0\le t\le1$。对一组站 $P$，记
$$
    \Phi_P(v)=\arg E_G[e^{\mathrm i\sigma(v)}\mid\sigma_P=+],
    \qquad
    A_P(\xi)=\frac{E_G[e^{\mathrm i\sigma(v)}\mid\sigma_P=\xi]}{M_G(v)} .
$$
辐角从零虚角连续提升，全正相位非负。$P$ 可碰虚源。用任意有限片 $P_1,\dots,P_l$ 覆盖 $P$，允许相交和伸出 $P$。如果各片 $B_j=\Phi_{P_j}(v)<\pi/2$，则
$$
  \boxed{\qquad
     1\le \frac{M_{G-P}(v)}{M_G(v)}
       \le \min_\xi |A_P(\xi)|
       \le E_G|A_P|\le \prod_{j=1}^l\sec B_j .
       \qquad}                                                      \tag{1}
$$
左边的 $G-P$ 删除所钉站及其上的源。更一般地，在任意实背景 $h$ 下，将虚角换成 $|w|\le v$，用相应的无条件实背景特征函数作分母，按该实背景的条件概率读消息，最后一个上盖仍成立。也可在实键绝对值受 $G$ 上盖的有号图中用这个末项。

证明先把每片改为 $P$ 内的未揭部分。全正相位只减，因为沿非负实场增加其导数是虚磁化，按正虚窗 (2) 非负。固定任意一份已揭历史，将已经指定的自旋先用大的正负实场逼近。再揭当前一片的不同图样，就是在未固定各站上再加大实场，符号按图样选取。任意两张图样对应的增量各取强度 $a>0$，把两份总实场写为 $H\pm B$，则 $|B|\le a\mathbf1_{P_j}$。故[有号相位 (2)](../signed.md)给二者相位之差的绝对值至多
$$
       2\arg Z_G(a\mathbf1_{P_j}+\mathrm i v)\le 2 B_j .
$$
这里用的是提升后的差，取钉扎极限时所有实背景归一特征函数的模都由正虚窗定理下盖到 $M_G(v)>0$，故连续。对任意两种可能的下一图样同样成立。

设 $Z_j$ 是给定前 $j$ 片后的未正规化条件特征函数。给定前 $j-1$ 片时，$Z_j$ 的所有可能取值都在某个张角至多 $2B_j$ 的扇形中。把扇形中线转到正实轴，取条件实部，得
$$
       \cos B_j\ E[|Z_j|\mid\text{历史}]\le
           |E[Z_j\mid\text{历史}]|=|Z_{j-1}| .                    \tag{2}
$$
旋转可依赖历史。用扇形中线正好得到 $\cos B_j$，无需把旧相位作为中线。逐次期望即可。对无场正图，给定 $P$ 的任一图样后，在余图上的作用是实场和一个模为一的因子，正虚窗 (1) 给 $|Z_l|\ge M_{G-P}(v)$。删图序给首项。这证明 (1)。

也允许有限的自适应揭示树。只要每一条可能路径上所用 $\sum_j\log\sec B_j\le L$，就有相同的 $e^L$ 上盖。把 $|Z_j|$ 乘以该路径至今的 $\prod\cos B_i$，按 (2) 是非负超鞅。尤其当 $B_j\le b<\pi/2$ 时，总费用可按 $C_b\sum B_j^2$ 计。一般有号图只使用实际条件概率作实平均，不对有号键断言 (1) 左边的删图序。

## 传到外壁

在题定三维最近邻临界原格上取有限非负源，在首根前。取其外的一张分隔壁 $P$ 和更远一张壁 $\Sigma$，二者在固定盒单位有固定正距，且各自离源有固定正距。由最近邻条件独立和[图样相对混合 (4)][mix]，有
$$
       \boxed{\qquad
          \|A_\Sigma\|_\infty\le C\exp\bigg(\sum_j\log\sec B_j\bigg).
              \qquad}                                             \tag{3}
$$
只须给 $P$ 图样的条件概率上盖于无条件概率的固定倍数。若所留空带不够大，可把内区域分为有限块，用[任意实场赔率][odds]逐块处理。常数可依赖距离比例。取原格自由耗尽，或在实现任一实际磁切线的原格列使用。因为在每个固定输入上先取格极限，格上的 $P$ 可以变化。无需在极限随机场上先定义逐点图样。

对所有 $u\le v$ 同一界成立，因 $\Phi_{P_j}(u)$ 随虚窗单调，见 01 [实场与虚场的单调 (5)–(6)][ghost]。因此当某一内壁可如此覆盖时，(1) 同时控制该壁之前自由截断的配分比与传至外壁的消息。反过来，若 $\|A_\Sigma\|_\infty\to\infty$，则任一有固定几何余量的内壁上，任意此种覆盖的总费用必趋于无穷。即使内壁整面已经越过半周阈值，也没有必要立即放弃这一检验。

## 由单点虚磁化控制整壁

原格任一站 $z$ 的虚磁化记 $q_z=E[\sigma_z\sin\sigma(v)]/M_G(v)$，$\Phi_{\{z\}}=\arctan q_z$。对一张完整格壁直接用单站，
$$
   \log E|A_P|\le\frac12\sum_{z\in P}\log(1+q_z^2).
$$
这本身在连续极限可能发散。下面利用无源小盒上的实中转，改用不同尺寸的片。取原格 $R\ge1$，源在 $Q_{R/8}$，令 $\Omega=Q_{3R}\setminus Q_{R/2}$，$g_s$ 为格二点根，$C,\alpha>0$ 满足 $g_R/g_s\le C(s/R)^\alpha$ 于 $1\le s\le R$。取 $p>2/\alpha$，特别题定模型的 $\alpha>1/2$ 允许 $p=4$。置
$$
             \mathcal E=R^{-3}\sum_{z\in\Omega}(q_z/g_R)^p .
$$
则有一枚 $R\le l\le 2R$ 使
$$
       \boxed{\qquad
       \log E|A_{\partial Q_l}|
                 \le C_p(1+\mathcal E^{\,2/(\alpha p)}).
       \qquad}                                                      \tag{4}
$$
这里只用本行的虚磁化，不对首根距离或 $J(v)$ 另加约束。$R$ 有界时用单站式及 $\log(1+x^2)\lesssim_\alpha 1+x^{2/\alpha}$。

### 小量引理

以下半径取整数。若 $Q_{4s}(x)$ 内完整、无源，则对某个固定小 $b>0$ 和 $\epsilon>0$，
$$
 \boxed{\quad
       \sum_{Q_{4s}(x)}q_z^p\le\epsilon s^3g_s^p
             \quad\Longrightarrow\quad \Phi_{Q_s(x)}(v)\le b .
       \quad}                                                       \tag{5}
$$
若无源盒周围仍有源，允许在全部方向。这里不用 $v$ 在盒的某一侧。常数 $b$ 取在 05 [复鞅差 (1)–(2)][mart]和[正钉覆盖 (1)][cover]的小相位区间中。

先记一条小相位下的局部估计。若 $Q_d(y)$ 不碰源，$\Phi_{Q_d(y)}\le b$，则对 $P\subset Q_{\sigma d}(y)$ 有
$$
      \Phi_P\le
           \frac{C}{d^3g_d}\sum_{z\in Q_{\sigma d}(y)}q_z,           \tag{6}
$$
其中 $\sigma>0$ 固定充分小，$d$ 充分大。确实 $U=\Im A_{Q_d(y)}$ 居中递增，按最近邻性只读该盒内壁。对每个 $z\in Q_{\sigma d}(y)$ 有 $E[U\sigma_z]=q_z$。内区全正事件所给的 $E[U\mid P+]$ 至多为 $C q_z/g_d$，这是 05 [实中转 (3)][relay]，取 $z$ 作中心，用相应小盒的全部图样求和，或见 01 [局部反测 (2) 的证明][phase]。这里 $U$ 仅读外部，实零场无任何倾斜。$\Re A_{Q_d(y)}\ge1/2$ 给 $\Phi_P\le 2 E[U\mid P+]$，用相位单调排除别的整圈。最后对 $z$ 平均。小的 $d$ 在归纳的起步中单独处理。

固定小 $\theta>0$，令 $d=\lfloor\theta s\rfloor$。对 (5) 作强归纳。先指定 $\theta$，再取 $\epsilon$ 足够小，使 $s\le C_*/\theta$ 时由单站相位、正钉覆盖直接成立。$C_*$ 可取足够大使其余情形的 $d$ 均适用 (6)。在半径 $2s$ 至 $3s$ 的球面中可放置至少 $c/\theta$ 张，相邻半径至少 $10d$。每张面分成 $O_\sigma(\theta^{-2})$ 片，每片含于一个 $Q_{\sigma d}(y)$，$y$ 在该面。若该面有一片满足
$$
                   \sum_{Q_{4d}(y)}q_z^p>\epsilon d^3g_d^p ,
$$
则称它不合格。不同面对应的 $Q_{4d}$ 不交且含于 $Q_{4s}(x)$。在 (5) 左侧条件下，不合格面数至多
$$
           \frac{s^3g_s^p}{d^3g_d^p}
                         \le C_p\theta^{\alpha p-3}.
$$
由 $\alpha p>2$，预取 $\theta$ 小便能留一张合格面。对它每片的 $Q_d(y)$ 按归纳有小相位。再用 (6) 和母盒的预算，逐片得到相位至多 $C_\theta\epsilon^{1/p}$。片数已固定，故缩小 $\epsilon$ 后相位和至多 $b$，按正钉覆盖知此整面相位至多 $b$。把该面全正后，再钉住 $Q_s(x)$ 不改变外部源的条件期望，沿 $tv$ 也一样。由相位对正钉集合单调，$Q_s(x)$ 单独钉正的相位至多 $b$。这完成归纳。取 $\alpha p=2$ 时计数不能保证存在合格面。

### 分片与求和

取各整数半径 $R\le l\le2R$ 的格面。六张面分别从边长约 $R/100$ 的方片起步，二分两边到单站。任选固定的棱角归属，取整时保持边长可比。每片尺寸为 $s$，以片中一点 $y$ 为心，收入半径 $2s$ 的立方。所需 $Q_{8s}(y)$ 全含于 $\Omega$，微小 $R$ 已排除。若 (5) 的预算合格就停，否则细分，最后每个单站直接用 $\log\sec\Phi_{\{z\}}=\tfrac12\log(1+q_z^2)$，不要求它小。

在 $s\asymp R2^{-j}$ 的一档，不合格片数对 $l$ 的平均至多
$$
       C_p\min\{(R/s)^2,\ \mathcal E (R/s)^{2-\alpha p}\}.
$$
第一项只数几何个数。第二项对固定面用扩大盒有界重叠，每个站最多被 $O(s)$ 张面的扩大盒覆盖。总费用 $\sum q_z^p$ 除以 $R$ 再乘 $C s/(\epsilon s^3g_s^p)$ 即得。每次细分增加的片数有固定上盖，故除单站外的停止片数平均至多
$$
     C_p\left(1+\sum_{j\ge0}
                     \min(2^{2j},\mathcal E\,2^{(2-\alpha p)j})\right)
           \le C'_p(1+\mathcal E^{2/(\alpha p)}).
$$
实际到达单站的数目也由父片计数支付。对每个这样的站以 $C_\alpha(1+q_z^{2/\alpha})$ 上盖单站费。仅对非常数项把整张面的全部站都算入，由 Hölder 和 $g_R\lesssim R^{-\alpha}$，该项的平均至多
$$
         C R^{-1}\sum_{z\in\Omega} q_z^{2/\alpha}
             \le C R^2g_R^{2/\alpha}\mathcal E^{2/(\alpha p)}
             \le C'\mathcal E^{2/(\alpha p)} .
$$
选一张费用至多平均值的面，应用 (1) 即得 (4)。

[escape]: ../../20261211-ising-c4-05/zero/escape.md
[phase]: ../../20261211-c4-01-dilation-order/terminal/phase-test.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[odds]: ../../20261211-tangent-uniqueness/harnack/transfer.md
[ghost]: ../../20261211-c4-01-dilation-order/covariance/ghost.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[mart]: ../../20261211-ising-c4-05/zero/martingale.md
[relay]: ../../20261211-ising-c4-05/relay.md
