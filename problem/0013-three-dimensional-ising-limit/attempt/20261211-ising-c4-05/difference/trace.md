# 从一张平面的扣除项恢复应力迹

**候选，待独立复核。** 用[单层恒等式 (1)–(5)](identity.md)、[双层障碍 (1)](obstruction.md)、本端[零水平动量空间 (2)](../energy/zero.md#平移和与正时间)、[迹预测的内积](../energy/band.md)、t16w [一个分离距离的迹判据](../../20261211-conformal-locality/stress/trace.md)及其上游。无须假设 10 端的正表示、全高度次序或完整伸缩积分恒等式。

取 10 端[全高度稿 (1)](../../20261211-ising-c4-10-replica-coupling/boundary/flux.md)的记号
$$
  B_t^\Theta(G)=t\int_\Pi\mathcal L_+
          [(\Theta^X-\Theta^Y)(z,t)G(D)]\,d^2z,\qquad
  R_t^\Theta=B_t^\Theta-k(t) I_t,\qquad k(t)=B_t^\Theta(D(\rho)),
$$
$\rho$ 为非负光滑紧支面概率窗，$\Theta=\operatorname{tr}T$。$I_t(D(\rho))=1$，$R_t^\Theta$ 在全部线性窗上为零。设 $E_X$ 为[双层障碍](obstruction.md#反演与例外高度)的离散集合。

对任一实际归一切线 $X$ 和任一 $t>0,\ t\notin E_X$，
$$
  \boxed{\quad
     X\ \text{有尺度律}\quad\Longleftrightarrow\quad
       R_t^\Theta(G)=0\ \text{对全部光滑紧支面窗上的奇柱多项式 }G .
     \quad}                                                        \tag{1}
$$
右端也可只要求 $R_t^\Theta(G)\le0$ 在**所有**逐表导数非负且有有界紧支包络的光滑奇柱函数上成立。若用未扣项 $B_t^\Theta$，则等号版对每个 $t>0$ 成立，不须剔除 $E_X$。后面给出该高度可恢复的一枚迹二点积分。

## 先恢复被扣的系数

若有尺度律，[分离迹判据](../../20261211-conformal-locality/stress/trace.md)给 $B_t^\Theta=0$，故 $k=0$ 且 $R_t^\Theta=0$。反向固定 $t\notin E_X$，按[双层障碍 (1)](obstruction.md)选三枚互异面点 $i,j,k$ 使 $\mathcal C_{ij|k}(I_t)\ne0$。对[单层恒等式 (3)](identity.md#单层的限制)使用 $Z=2t\int_\Pi\Theta(z,t)\,d^2z$，只用其分离配对，得到
$$
             \boxed{\qquad k(t)=-
                      \frac{\mathcal C_{ij|k}(R_t^\Theta)}
                           {\mathcal C_{ij|k}(I_t)} .\qquad}        \tag{2}
$$
方括号和分离点由前稿的固定正高度极限定义。因此一旦已知 $R_t^\Theta$ 在所有奇面多项式上的数值，结合原场律即可恢复 $k(t)$ 和 $B_t^\Theta$。若 $R_t^\Theta$ 恒零则 $B_t^\Theta$ 恒零。

## 逐点恢复全部普通偶矩的变化

对任一有限互异面点集 $A$，写 $X_A=\prod_{j\in A}X_j$。取
$$
 u(A)=
 \begin{cases}
     E[X_A],& |A|\ \text{偶},\\
     \ell[X_A],& |A|\ \text{奇},
 \end{cases}
 \qquad
 v(A)=
 \begin{cases}
     E[Z X_A],& |A|\ \text{偶},\\
     \ell[Z X_A],& |A|\ \text{奇}.
 \end{cases}
$$
这里 $\ell=\mathcal L_X$。$u(\varnothing)=1,v(\varnothing)=0$，且 $u(A)>0$。偶矩由 GKS 逐对下盖，奇矩先令一枚点与磁荷的远腿配对，再除以远距离二点并送远，余下仍是偶矩的下盖。

若 $i\notin A$，置 $A'=A\cup\{i\}$，
$$
                 G_{A,i}= D_i\prod_{j\in A}[D_j^2].
$$
依[平方极限 (1)](identity.md)作分离配对，得到
$$
  \boxed{\quad
   \frac{B_t^\Theta(G_{A,i})}{(-2)^{|A|}}
       =v(A')u(A)-v(A)u(A'),\qquad
   \frac{v(A')}{u(A')}=\frac{v(A)}{u(A)}+
       \frac{B_t^\Theta(G_{A,i})}
            {(-2)^{|A|}u(A)u(A')}.
      \quad}                                                       \tag{3}
$$
确实 $G_{A,i}$ 在该配对中就是 $(-2)^{|A|}(X_{A'}Y_A-X_A Y_{A'})$。两层交换奇使 $B_t^\Theta(G)$ 等于 $\mathcal L_+[Z_X G]$，再由奇偶性恰好一层取远荷。各点均在面上，个数每次固定，(1) 的近端取壳法和[恒等式稿](identity.md#单层的限制)的远尾上盖仍适用。这给出 (3)，从空集起沿任意加点次序恢复全部 $v$。

对偶的光滑面窗多项式 $F$，记 $v(F)=E[Z F]$。它由上述 $v(A)$ 决定。先对两两互离窗用点积分，再对重叠窗做二次逼近。固定 $t>0$ 和共同支撑时
$$
                     |v(F)|\le C_t E|F| .
$$
这是近水平区的点应力壳上盖和远区 $O_t(|z|^{-3})$ 预测的直接积分。对任意窗乘积，把全部窗共同分到细格，丢掉两个槽落在同格或相邻格的项。误差的二次矩由两组槽上 Wick 配对核在丢弃区域的积分上盖，$2\beta<2$ 给可积性，故趋零。格边界可按同一方法光滑逼近。这排除了普通偶矩变化在对角上的额外质量。

## 水平零动量范数

令 $\Theta_t$ 为正高度迹点给定真面的预测，以本端[零动量空间](../energy/zero.md)的单位取值。对中心化的局部偶多项式 $F$，
$$
          v(F)=2t\,(\Theta_t,F)_0 ,\qquad
  \boxed{\quad
      2\pi\int_{2t}^\infty s\,b_X^{\rm tr}(s)\,ds
       =\|\Theta_t\|_0^2
       =\sup_{F:\|F\|_0>0}
                   \frac{|v(F)|^2}{4t^2\|F\|_0^2}.
    \quad}                                                         \tag{4}
$$
$b_X^{\rm tr}(s)=\langle\Theta(0)\Theta(se_1)\rangle$。前两处等式用[迹预测的内积](../energy/band.md)及水平平移和的定义。特别，$\Theta_t$ 的壳代表可位于上半空间，整面预测具有 $O_t(L^{-p})$ 的局部二次逼近，$p>1$，所以它确实在 $\mathcal K_0$ 内。真面 Markov 与反射给出其平方范数为穿过高度 $2t$ 的水平迹积分。不能只用普通概率空间的二次稠密性来交换整面积分。这里固定局部支撑半宽 $L$ 时，[平移和上盖 (2)](../energy/zero.md#平移和与正时间)给 $\|F\|_0\le C L\|F\|_2$。局部磁多项式由指数矩在局部二次空间稠密，取偶部、中心化，逐个固定支撑逼近。因此这些 $F$ 的像在 $\mathcal K_0$ 稠密，得 (4) 最后一式。

若 $B_t^\Theta=0$，(3)–(4) 给 $\|\Theta_t\|_0=0$。由 $b_X^{\rm tr}$ 非负且连续及[单个距离的迹判据](../../20261211-conformal-locality/stress/trace.md)，即得尺度律。这证明 (1) 的多项式版，也证明未扣项的结论。

## 有界递增门与单侧检验

固定正高度，$I_t$ 也在固定支撑奇读数的一次范数上有界，由[法向流尾 (3)](../../20261211-ising-c4-10-replica-coupling/boundary/locality.md#尾部及挖孔)和近水平区壳代表即可。因此 $R_t^\Theta$ 有同样的界。把有号窗拆成非负窗之差后，任意奇多项式在各坐标先作光滑递增奇截断。所得 $\Psi$ 各正阶导数有界。取足够大的常数 $C_\Psi$，则 $C_\Psi\sum_j D(f_j)\pm\Psi$ 两个门均逐坐标递增。它们的线性部分对 $R_t^\Theta$ 为零。若两者的值均非正，则 $R_t^\Theta(\Psi)=0$。用固定窗高矩去截断即得 (1) 右侧。反向有尺度律时，应力迹在分离处对任一可积读数为零，可由分离矩和局部密度逼近取得。

特别地，若 $X$ 无尺度律，每个 $t\notin E_X$ 都有光滑递增奇门 $V$，$p(V)=1$，各正阶偏导有界，$R_t^\Theta(V)>0$。也可取得反号。只需在上面两门中选择符号，增大线性系数使偏导严格正，再按正磁荷归一。槽均可用非负光滑面窗。可对水平正方形群取平均，不改响应。这里仅给真实切线上的检验，没有证明原格选出的 $X$ 必然通过。见[整层上盖的一个等价条件](criterion.md)。
