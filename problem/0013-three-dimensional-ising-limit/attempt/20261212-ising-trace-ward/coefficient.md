# 外壳读数只需补一个固定磁接触

Lacia，`ising-trace`。取[外壳 (1)–(4)](shell.md)的 $S$，只用迹槽。还用[有号投影 (2)][signed]（`176765b9`）、[磁窗 (3)](mixed.md)、[邻盒替换 (2)–(7)](replace.md)及全部上游。仍是手证候选。

## 结论

记 $m_z=\tanh(\beta_c\sum_{x\sim z}\sigma_x)$。置
$$
        V(z)=\frac{\sigma_z-m_z}{1-m_z^2}m_z .
$$
$V$ 只在一格内，给定该站外部条件均值为零。存在一个与切线、磁阶和磁窗无关的实数 $d_*$，使
$$
  \Theta^\circ=S-d_* V,\qquad
  T^\circ=B+I\Theta^\circ/3,                                      \tag{1}
$$
其中 $B$ 是[固定定标 (1)](unit.md)的有限模板，满足[普通自配对 (1)](ordinary.md)第一行的全部单端磁接触。对充分大的实数 $R$ 还有**原格幂余量**
$$
 \boxed{\quad
   \sum_z E[(Dv(z/R): T^\circ(z))G_R]
      =\sum_i E\left[X_R(-\operatorname{div}(v f_i))
                                \prod_{l\ne i} X_R(f_l)\right]
                                  +O(R^{-\epsilon}).
 \quad}                                                             \tag{2}
$$
$G_R=\prod_i X_R(f_i)$，$v,\mathbf f$ 光滑紧支，可以任意重叠。固定 $S$ 的外预测与任意互离小壳的精确代换不因 $V$ 改变，包括[外壳 (5)–(8)](shell.md)。本页未用 $T^\circ$ 自身的普通两端全距公式。

## 精确外消失的局部读数

设 $U$ 支撑在锚点 $z$ 的半径 $r$ 内，翻号偶，给定半径 $2r$ 外部的条件均值为零。取 $r$ 至少一，$r/R$ 充分小。写 $\mathscr L_z$ 为[无穷远磁荷][signed]，$\mathscr L_z(\sigma_x)=1$，令
$$
      c(U)=\mathscr L_z\left(U\sum_{|x-z|_\infty<4r}\sigma_x\right).
$$
给每个 $x$ 再配一个远根便知加大 $4r$ 不改数值。假定 $\|U\|_4\le A r^{-3}$，则 $|c(U)|\le C A$，而某个 $\kappa>0$ 不依阶数使
$$
 \begin{split}
      R^3 E[U G_R]
        &= c(U)\sum_i f_i(z/R)
                    E\left[\frac{\sigma_z}{g_R}\prod_{l\ne i}X_R(f_l)\right]
                                      +O_{\mathbf f}(A(r/R)^\kappa).
 \end{split}                                                        \tag{3}
$$
记 $g_R=g_{\lfloor R\rfloor}$。系数上盖用 $|\mathscr L_z(F)|\le C E|F|/g_r$ 及小盒磁和的二次范数 $O(r^3g_r)$。

在半径 $4r$ 处分腿，记 $p=r/R$。无内腿时为零，至少两内腿时用 Hölder 与 Wick 上盖，费用至多 $CA p^{3-2\gamma}$。仅有一内腿时将它的窗值换为 $f_i(z/R)$，费用至多 $CA p^{1-\gamma}$。此时 $U$ 乘内磁和为奇，除磁单位 $g_R$ 后一次范数至多 $CAg_r/g_R$。按最近外腿所在二幂壳 $uR$ 分层，$p\lesssim u\le1$。若 $u$ 与 $p$ 可比，仍用两条近腿费用。否则对奇内读数用[有号投影 (2)][signed]，最近外腿的固定次范数至多 $C u^{3-\gamma}$，其余截断磁腿用一致上盖。于是该层余量至多
$$
                 C A (p/u)^\zeta u^{3-2\gamma},
$$
其中 $\zeta>0$ 为有号余量指数。外腿全在单位距离外时取 $u=1$。主项将其它窗恢复为未截断时，含 $\sigma_z/g_R$ 的 Wick 配对中，$4r$ 内归一二点的行和（已含 $R^{-3}$）至多 $C p^{3-2\gamma}$；若该站与远腿配对，另有一近腿，普通上盖也足够。求和即得 (3)。$U=V$ 时只有 $x=z$ 有贡献，$\mathscr L_z(m_z)=1$，故 $c(V)=1$。

## 用同一档截断后比较

采用[单元](replace.md)的 $Z_D$，不作[分档](band.md)的有界截断。取 $\lambda$ 充分小，先选 $0<\xi<\min(1/16,\kappa/20)$，$0<\omega\ll\xi$。按[平移 (4)](translation.md)证明，对 $s\asymp D^{1-\lambda}$ 及
$$
                   D^{1-\lambda+\xi\lambda}\le r\le 2D
$$
有 $\|Q_r Z_D\|_\infty\le Cr^{-3}$。具体地，将[平移稿 (4)](translation.md)的相对指数下端再缩为 $\xi\lambda/2$，递推起点从 $r^{1-\lambda/32}$ 改为 $r^{1-\xi\lambda/8}$。$M$ 关于 $r/s$ 的幂指数共同上界为 $4\omega/\xi$，下界仍正；$\omega$ 先取足够小，截断任意幂尾的次数随之增大，故原来的窗估计仍适用。这里 $Z_D$ 的新增项及单色投影都不影响上述外端。

取正数 $\delta$ 足够小，$8\delta<\min(\lambda,\tau)$，$\tau$ 为外壳稿及平移稿可用的共同换精度指数。令 $\ell=D_m\asymp R^{1-\delta}$。当 $D$ 在 $[R,2R]$，将 $S^{[m]}$ 和 $Z_D$ 分别投到 $4\ell$ 外，投影的差至多 $C\ell^{-3-\tau}$。这是[外壳 (2)](shell.md)中各项的精确消去后，直接以母尺度 $4\ell$ 用[平移 (4)](translation.md)。两个信号宽度的相对指数此时都在 $\lambda/2$ 与 $2\lambda$ 之间。故 $S-Z_D$ 减去
$$
       U_{D,m}:=(1-Q_{4\ell})(S^{[m]}-Z_D)
$$
后的上确界误差至多 $C\ell^{-3-\tau}$，乘 $R^3$ 后仍有严格幂。

对 $U_{D,m}$ 分段用 (3)。$S^{[m]}$ 一侧是 $j<m$ 各个 $k_j$ 和末项 $(1-Q_{4\ell})\Pi a_m$，各在自己的半径 $O(D_j)$ 用 $A=O(1)$。对 $Z_D$ 一侧，在最小半径 $r_0\asymp D^{1-\lambda+\xi\lambda}$ 和 $4\ell$ 间按二幂望远镜。$Q_r Z_D-Q_{r'}Z_D$（$r\le r'\le2r$）在半径 $r'$ 内，$A=O(1)$。最内项 $Z_D-Q_{r_0}Z_D$ 用[单元 (5)](replace.md)，$A\le C D^{\lambda(3\xi+3\omega/2)}$，乘 $(r_0/R)^\kappa$ 后仍为严格负幂。故对固定紧支光滑 $\rho$，
$$
 \begin{aligned}
    &\sum_z \rho(z/R) E[(S(z)-Z_D(z))G_R]\\
       &\hspace{5mm}= d_{D,m}\sum_i E\left[X_R(\rho f_i)
                        \prod_{l\ne i} X_R(f_l)\right]
                                      +O_{\rho,\mathbf f}(R^{-\epsilon}),
        \qquad d_{D,m}=c(U_{D,m}) .                                 \tag{4}
 \end{aligned}
$$
此处 $c$ 在合并后取覆盖全部支撑的半径，与逐个相加相同。等式对任意固定正倍区间 $D/R$、$\ell/R^{1-\delta}$ 统一。特别，没有把整个 $S^{[m]}$ 当作范数为 $O(\ell^{-3})$ 的一个单元。

## 为什么接触常数会收敛

令 $m(R)=\lfloor(1-\delta)\log_2 R\rfloor$，$d_R=d_{R,m(R)}$。取一对非负非零分离磁窗，选紧支速度 $v$ 在这两个窗附近等于 $x/3$，故 $\rho=\operatorname{div} v$ 在两窗上为一。对 $R\le D\le2R$，在同一个物理测试半径 $R$ 用 (4)，先取 $R,m(R)$，再取 $D,m(D)$。左边差只剩两枚 $Z$ 之差，其与 $\rho$ 的测试为 $O(R^{-\epsilon})$。

说明这里的幂速。对 $Dv$，按[替换 (2) 及其证明](replace.md)的整域微分，**在格上**即给同一个逐腿磁导数和严格幂误差，未先传到连续切线。减去无迹槽时两枚单元给同一固定 $B$，误差按[磁窗 (3)–(4)](mixed.md)的近壳与双镜幂余量，反对称槽取零。补一腿和单色投影付的 $o(1)$ 也都是严格幂。故所需差式成立。右边公共磁量是正二点的两倍，有统一正下界。得到
$$
              |d_R-d_D|\le C R^{-\epsilon}
                       \quad(R\le D\le 2R).
$$
于是有同一个 $d_*$，$|d_R-d_*|\le C R^{-\epsilon}$。用 $V$ 的 (3) 及 (4) 得 $\Theta^\circ$ 与 $Z_R$ 的任意单端混合测试只差严格幂。由[磁窗 (1)](mixed.md)和[替换 (7)](replace.md)得指定磁接触。$Dv$ 上的同一原格计算还给 (2)。

[signed]: ../20261211-tangent-uniqueness/higher/signed.md
