# 字典序磁荷的位移上尾

承接[磁荷梯度表示](path.md)，在原格上得到一组特殊的 $\lambda_i$。这里 $g_r^2=G(r e_3)$，$p=1+\kappa>1$ 为[贴壁臂][arm]的指数。所有水平距离使用最大范数。下文依赖[有号分歧臂][sector]、[真实平均贴壁臂][folded]和[接线比较][mix]的候选输入。

**结论。** 可在 [path.md (1)](path.md) 中选一组平移协变的 $\lambda_i$，同时对所有整数 $1\le n\le R$ 有
$$
 \boxed{\qquad
          \sum_{|i|\ge R} J_n(i)\le C n/R,\qquad
          J_n(i)=\int D_i T^n\sigma_0\,d\lambda_i .
       \qquad}                                                     \tag{1}
$$
这组 $\lambda_i$ 尚未证明可取为原正梯度核的左不变族。对这组表示仍有 $\sum_i J_n(i)=1$ 与 [path.md (2)](path.md)。本页给出的量级是环带上盖，尚无相应下盖。

## 从远源分歧簇造表示

独立取两份原格 $\sigma,\tau$。在分歧域 $D=\{v:\sigma_v\ne\tau_v\}$ 作双倍键 FK 实簇。给定分域、实簇、一致域自旋后，各 $D$ 簇在 $\sigma$ 中的符号独立公平。可先在有限自由盒作此操作并取极限。固定点所在的 $D$ 簇在全格几乎必定有限，由[分歧臂][sector]的单站上盖可知。

取 $z=(0,0,-N)$，$C_z$ 为其分歧簇，不在 $D$ 时为空。给定 $z\in D$，将 $C_z$ 在 $\sigma$ 中的符号分别设为正、负，其余符号保持原样，得到 $\sigma^\pm$。它们的边际各是条件于 $\sigma_z=\pm$ 的原格律，因为另一副本在 $z$ 处的反号条件与该份独立。沿水平方向第一坐标、再第二坐标的字典序，把 $\sigma^-$ 逐站换为 $\sigma^+$，只需换平面上属于 $C_z$ 的站。记换 $i$ 时其余站记录为 $\eta_i$。选择
$$
     \int f\,d\lambda_i^{(N)}
        =g_N^{-2} E[{\bf1}_{i\in C_z}f(\eta_i)\mid z\in D].
$$
故按 [path.md](path.md) 第一节抽列、平移平均，得到平移协变的磁荷梯度表示。

## 经过一小片时读另一小片

设 $I$ 是平面上半宽 $s\ge1$ 的方片，$\psi\ge0$ 只读另一个平面方片 $K$ 内的有限站。要求 $I,K$ 的第一坐标投影严格分开，片心距离 $d\ge 20s$，且 $K$ 半宽至多 $d/20$。若 $H$ 是**任意**有界递增的连续底面函数，则
$$
       \sum_{i\in I}\int \psi D_i H\,d\lambda_i
                       \le C g_s^{-1}\|H\|_\infty E_\pi\psi .        \tag{2}
$$
这里 $K$ 可以远大于 $I$。沿字典序换 $I$ 的站时，$\psi$ 恒等于 $\psi(\sigma^+)$ 或恒等于 $\psi(\sigma^-)$。$H$ 递增，故各个被计入的半差之和至多 $\|H\|_\infty$，仅 $C_z$ 命中 $I$ 才有贡献。两种 $\psi$ 相加并对 $C_z$ 的符号平均，即可用 $2\psi(\sigma)$。因 $\Pr(z\in D)=1/2$，只需证
$$
  E[{\bf1}_{C_z\cap I\ne\varnothing}\psi(\sigma)]
                         \le C \frac{g_N^2}{g_s} E_\pi\psi           \tag{3}
$$
对每对固定片及充分大 $N$ 成立，常数统一。

取包含两片及其缓冲的三维球 $B$，半径 $4d$，中心在 $I$ 的片心。给定 $B$ 内两份完整自旋和内内实键，从 $z$ 到 $B$ 的分歧实路概率至多 $C g_N^2/g_d$。确实，按[极端符号法][sector]，正号实路概率对第一份边界自旋递增、第二份递减，可把 $B$ 两组自旋各改为相反极端。取从外部首次入 $B$ 的路即可，故不受内内键影响。$z$ 也可先给定两个符号，选择有利的极端。此时有路率至多零场下 $B$ 接线与 $z$ 二点的四倍。负号路径同理。[两盒接线][mix]给所需上盖。

命中 $I$ 还需 $I$ 附近半宽 $\lfloor d/3\rfloor$ 的三维盒有分歧实臂，从 $I$ 走到该盒外壁。此事件连同 $\psi$ 只读 $B$ 内部。在前一步上盖后，再给出这枚小盒外的全部自旋和外外键，$\psi$ 已固定。按[有号分歧臂][sector]，内臂概率至多 $C g_d/g_s$。两步相乘得到 (3)。先对每对固定平移后的片取 $N\to\infty$，常数不变，故后续平移平均保留估计。

令 $\alpha_i(s)$ 是 [path.md (7)](path.md) 的距壁一层极端振幅。若 $I$ 的半宽改成至多 $s/16$，其余分离要求保留，则
$$
       \sum_{i\in I}\int \psi\,\alpha_i(s)\,d\lambda_i
                              \le C g_s^{-1} E_\pi\psi .             \tag{4}
$$
在 [path.md (8)–(10)](path.md) 取 $2r$ 为不超过 $s$ 的最大偶数，主项由 (2) 用 $\|H_U\|_\infty\le C_\epsilon$。余项为
$$
       C\epsilon^{p-1}
           \sum_{i\in I}\int \psi\,\alpha_i(\lfloor r/4\rfloor)
                                                         \,d\lambda_i .
$$
把 $I$ 分为有界个更小方片或盖入方片。可取继承第一坐标分离的子矩形，在各矩形内选心。若最初 $d\ge 20s$ 且 $K$ 半宽 $\le d/20$，全部子矩形片心到 $K$ 的距离仍大于 $19s$，$K$ 半宽至多新距离的 $1/18$。证明 (2) 对这些略松常数同样成立。递归每层的片心都在最初的 $I$ 中。各代 $1/g_{\lfloor r/4\rfloor}\le C/g_s$ 由固定倍径比较，故 $\epsilon$ 足够小后可吸收。小尺度直接用 $\alpha_i\le2$ 及 (2) 中 $H=\sigma_i$，费用常数只依赖起始尺度。于是 (4) 成立。

## 条件协方差的双端缩放

记 $z'=(0,0,n)$。对 $r\le |i|<2r$、$n\le r/100$，有以下估计。凡 $1\le s\le r/100$，
$$
                        \alpha_i(\lfloor r/8\rfloor)
                              \le C(s/r)^p \alpha_i(s).             \tag{5}
$$
将近壁站的磁化投到半宽 $s$ 的半盒壁，函数振幅至多 $\alpha_i(s)$。改变半宽 $\lfloor r/8\rfloor$ 的远侧壁和顶面，对这一整份小壁记录的总变差影响至多 $C(s/r)^p$，用[实场赔率][odds]及[贴壁臂][arm]。

当 $2n\le s\le r/100$，有只读 $0$ 附近半宽 $4s$ 的局部底面函数 $B_{n,s}\ge0$，且
$$
    E_\pi B_{n,s}\le C(n/s)g_s,\qquad
    D_i T^n\sigma_0\le
                   C(s/r)^{2p} \alpha_i(s) B_{n,s}.                \tag{6}
$$
取给了局部底面后，半宽 $3s$ 的半盒中两份样本在任意外壁符号下，从 $z'$ 到半宽 $s$ 外壁的分歧实臂概率上确界。按[真实平均贴壁臂 (1) 及局部包络证明][folded]，所得函数满足第一式。该稿局部包络写的是 $n=1$，把根移到深 $n\le s/2$ 时，半宽 $s$ 内所有记录的相对密度比仍只花常数，正好用该稿已证的一般 $n$ 的 (1)。

为证第二式，按 [path.md](path.md) 末节，先把梯度上盖为第一层 $i^+$ 与 $z'$ 的上半空间同场条件协方差的常数倍，再将 $i^+$ 磁化投到半径 $\lfloor r/8\rfloor$ 的半盒壁上，得到振幅至多 $\alpha_i(\lfloor r/8\rfloor)$ 的函数 $F$。条件于底面，取该上半空间的两份独立实场样本。由
$$
       \operatorname{Cov}(F,\sigma_{z'})
         =\tfrac12 E[(F(\sigma)-F(\tau))(\sigma_{z'}-\tau_{z'})],
$$
翻转 $z'$ 分歧簇可消去它没有碰到 $F$ 所读外壁时的贡献。故协方差至多为上述振幅乘从 $z'$ 走到原点附近半宽 $\lfloor r/3\rfloor$ 外壁的分歧实臂率。该臂率至多 $C(s/r)^p B_{n,s}$，因为在内臂之外还要有从半宽 $2s$ 到该外壁的贴壁臂，给定内区两份自旋及内内实键后，用[极端符号法][sector]、[贴壁臂][arm]。结合 (5) 即得 (6)。

若 $s\asymp n$ 而无需读取第二端的局部包络，还可用
$$
             D_i T^n\sigma_0\le C(n/r)^{2p}\alpha_i(n) g_n .        \tag{7}
$$
由 [path.md](path.md) 末节单端估计及 (5) 即可。

## 字典序的窄条

证明 (1) 只需在 $r\le |i|<2r$ 给上盖 $Cn/r$，且 $r/n$ 充分大。先将 $|i_1|\le 2048 n$ 的窄条盖为 $O(r/n)$ 个半宽 $\le n/16$ 的小块。应用 (7) 和 (4) 中 $\psi=1$，或用 [path.md (7)](path.md)，代价至多
$$
                         C(r/n)(n/r)^{2p}\le C n/r .
$$
剩余按 $l<|i_1|\le2l$ 分二幂条，$l=2048n,4096n,\ldots$，末条截断。取 $s=\lfloor l/512\rfloor$，于是 $2n\le s\le r/100$。每条可盖为 $O(r/s)$ 个半宽 $\le s/16$ 的小块。每块与 $B_{n,s}$ 的读数区满足 (4) 的全部要求，特别是第一坐标投影分开。由 (6)、(4)，每条代价为
$$
              C \frac r s (s/r)^{2p}\frac1{g_s}
                           \frac n s g_s
                          = C\frac n r(s/r)^{2p-2}.
$$
因为 $p>1$，各条求和即得该环带的上盖。对 $r=R,2R,\ldots$ 求和得 (1)。两端用同一 $s$ 使磁量精确抵消，故不用另加关于两个滑动幂差值的要求。

[sector]: ../../20261211-tangent-uniqueness/fk/sector.md
[folded]: ../../20261211-conformal-locality/choice/comparison/folded.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
