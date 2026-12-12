# 单档跳率的空间平均

ising-03，Lacia。以下在一条实际磁切线上，沿用[两点合并 (1)–(4)](../fusion.md)、[小片质量 (1)](../mass.md)、[点标记 (3)、(5)–(6)](../mark.md)及各自候选输入。这里的消去先在同一张面上进行，不需不同时间面记录独立。

## 单位与结论

$M,k$ 仍用[桥稿](path.md)的固定正窗 $H=A_1^0$。$M_*,k_*$ 用[移动参考窗](../plane/chain.md#单位) $H_y=A_1^y$，令 $a_2=e_y(H_y,H_y)>0$，$M_*=a_2 N_2$。在任意紧片上
\[
 M(dy)=R(y)^2 M_*(dy),\qquad k(y,z)=\frac{k_*(y,z)}{R(y)R(z)},
 \qquad R(y)=D_y H .
\]
$R$ 在该片上有确定正上下界和统一 Hölder 模，$D$ 此处取移动参考。记 $J_{22}^1$ 如两点合并稿，使用 $N_2$ 而非 $M_*$。取任意确定有界 Borel 测试 $\chi$，支在 $1\le |x|\le2$，$|\chi|\le1$。令
\[
 \lambda_s(y)=2s\int \chi((z-y)/s)k_*(y,z)M_*(dz),\qquad
 m_s=2a_2s\int\chi(z/s)J_{22}^1(|z|)\,d^2z,\qquad
 G_s=(\lambda_s-m_s)M_* .
\]
$0<s<s_0$，$s_0$ 足够小。$m_s$ 一致有界，$\chi$ 非负时与 $\int \chi$ 双向可比。$E G_s=0$。在任一固定紧片 $D$，有 $\eta>0$ 使
\[
 \boxed{\quad
 \sup_{A\subset D}\|G_s(A)\|_{L^2(\pi_X)}\le C_D s^\eta .
 \quad} \tag{1}
\]
上确界取确定 Borel 集，允许 $\chi$ 随 $s$ 变。特别地，令 $\mu=\pi_X M$，对 $v\in L^2(\mu)$ 写
\[
       \mathcal J(v)=E\iint k(y,z)|v(y)-v(z)|^2M(dy)M(dz).
\]
若 $b=b(\xi,y)$ 在 $D$ 有确定有界性及统一正阶 Hölder 模，则对某个 $\eta'>0$ 有
\[
 \boxed{\quad
 \left|E\int_A b\,v\,dG_s\right|
       \le C_{D,b} s^{\eta'}(\|v\|_{L^2(\mu)}+\mathcal J(v)^{1/2}) .
 \quad} \tag{2}
\]
这里 $v$ 可随 $s$ 任意变化，无需其记录能量有限。

## 统一质量矩

把 $\chi$ 换成整个单位环指示所得两项和乘 $M_*$，记作 $U_s=(\lambda_s^++m_s^+)M_*$。有 $|G_s|\le U_s$，
\[
  \sup_s E\int_D(1+\lambda_s^+)^n M_*(dy)<\infty,\qquad
  \sup_s E U_s(D)^n<\infty \qquad (1\le n<\infty).
  \tag{3}
\]
确实在边长 $s$ 格片 $Q$ 上，中心为 $o$，置 $B_s=\Gamma_\xi(A_s^o,H_o)$，则
$\lambda_s^+(y)\le C s M_*(Q^+)/B_s^2$，$Q^+$ 为固定倍放大片。由[两点核 (4)](../../20261211-ising-c4-05/energy/kernel.md)及固定倍 Harnack 即得。$s M_*(Q^+)/B_s^2$ 有给定 $K s$ 外部全部面记录的一致正负矩，见小片质量稿及 $E B_s^2\asymp s^3$。$B_s$ 与仅读 $K s$ 外的振幅双向可比，$K$ 充分大固定，按[点标记 (5)、(7)](../mark.md)或用 (7) 的外部条件均值。故第一式每片费用至多 $C_n s^2$。第二式由第一式、Hölder 和 $M_*(D)$ 高矩得出。

## 补孔的相对误差

将 $D$ 按边长 $\rho/8$ 分片，$s\ll\rho\ll d\ll1$。取其中两片的任意确定子集 $A,B$，两片相距至少 $d$。记 $P$ 为给定第一片中心半宽 $2\rho$ 方孔以外全部面记录的条件期望。则
\[
 \begin{aligned}
       |P G_s(A)|&\le C(s/\rho)^\epsilon P U_s(A),\\
       |G_s(B)-P G_s(B)|&\le C (\rho/d)^\epsilon d^{-C_0} U_s(B) .
 \end{aligned} \tag{4}
\]
第二行先在右端系数充分小时使用。常数与两子集和尺度无关。第一行是[两点合并 (2)](../fusion.md)取 $p=q=2,a=1$。在 $y$ 处两点权的外部归一律至相对误差为 $\mu_{2,y}$，一枚 $M_*$ 的外部归一律恰是 $\mu_{2,y}$。外部测试在各个 $y\in A$ 所用的半宽 $\rho$ 孔之外。两端按定义积分后主项相消，正负分开即得。

核对第二行。先在原格，对两个小窗统一用正宽 $l\ll s$，并用有限宽的两点比。$M_*(dy)$ 的近似密度和 $k_*(y,z)M_*(dy)M_*(dz)$ 的近似密度，除去确定系数，分别为
\[
 b_l(y)^2,\qquad
 b_l(y)b_l(z)\Gamma_\xi(A_l^y,A_l^z),
 \qquad b_l(y)=\Gamma_\xi(A_l^y,H_y).
\]
此处 $y\in B,\ s\le |z-y|\le2s$。改变上述方孔内的任意底面图样，三份正因子都只变相对 $O((\rho/d)^\epsilon d^{-C_0})$。对末因子，在两点分别投影到半宽 $c s$ 的侧顶壁。两个预测的振幅及减去各自最小值后除振幅的读数不变，且归一协方差有统一正下盖，由[合并 (5)](../fusion.md)。两壁联合表的相对变化至多 $C(\rho/d)^\epsilon$，用[共同实场赔率](../../20261211-tangent-uniqueness/box/posterior.md)。因此归一协方差的绝对变化也是该阶。对 $b_l(y)$，先取半宽 $c d$ 的壁，另一端 $H_y$ 换成分离的小清洁壁预测。第一端除振幅后的协方差至少为 $c' d^{C_0}$，由[点标记 (5)–(6)](../mark.md)及壁比较。对应联合表仍只变 $O((\rho/d)^\epsilon)$，故得到所说的相对误差。$z$ 端相同。以上对真实底面作比较，未将给定孔外的预测误作直接固定孔内。

对同一外部记录取孔内条件平均后，这个相对误差仍成立。固定各正尺度用[整面](../../20261211-tangent-uniqueness/fk/sharp.md)及[挖孔面](../../20261211-tangent-uniqueness/fk/subplane.md)强收敛传递，正窗先用高矩截断。对这些固定位置的正因子乘积可按逐点二次收敛再对位置积分，故确定 Borel 权也可用。最后 $l\downarrow0$，有限宽比在分离紧片一致收敛，测度按[曲线稿](../curve.md)的二次收敛，各固定高矩由[小片质量 (3)](../mass.md)控制。积分中有界 Borel 对权可先按面积一次范数作连续逼近，因为固定 $s$ 时两点均值密度有共同确定上盖，见[合并 (1)](../fusion.md)。所以相应积分在一次空间收敛，条件期望也如此。取子列给出 (4)。这一步不要求穿孔后有另一张面律的极限。

## 空间二次误差

对相距至少 $d$ 的片对，用 (4) 在第二因子先扣掉 $P$，再将 $P$ 放到第一因子，得
\[
 |E[G_s(A)G_s(B)]|
   \le C\left[(s/\rho)^\epsilon+(\rho/d)^\epsilon d^{-C_0}\right]
                                   E[U_s(A)U_s(B)] .
\]
确实 $|P G_s(B)|\le P U_s(B)$，且第二行的同一证明给 $P U_s(B)\le C U_s(B)$。于是即使对全部片对求和，也只需 (3) 的二次矩。

其余片对用
\[
 E\iint_{\substack{y,z\in D\\ |y-z|\le C d}} U_s(dy)U_s(dz)
       \le C_D d^{(2p-1)/2} .
\]
先在 $E M_*M_*$ 上对两个密度的积用 Cauchy，高矩由 (3) 给出。近带的 $E M_*M_*$ 质量为 $O_D(d^{2p-1})$，覆盖 $O(d^{-2})$ 枚半宽 $O(d)$ 的方片并用[随机测度 (9)](../../20261211-ising-c4-05/energy/measure.md)即可，$p>1$ 为严格壁臂指数。取 $\rho=s^{1/2}$，$d=s^\theta$，$\theta>0$ 充分小，所有误差都为严格正幂。这证明 (1)。

## 检验能量有界向量

按边长 $h$ 分片，保留交 $D$ 的片，以下允许略扩大 $D$。在每片取
\[
 \bar v_Q=\frac{\int_Q v\,dM_*}{M_*(Q)},\qquad
 L_Q=h M_*(Q)/B_h^2 .
\]
$L_Q$ 有统一负矩。两点核在 $Q$ 内下盖为 $c/B_h^2$，由两点核 (4) 及[位置定位 (2)](position.md)中的振幅比较，故逐面有
\[
       \int_Q |v-\bar v_Q|^2\,dM_*
          \le \frac{C h}{L_Q}
             \iint_{Q^2} k |v(y)-v(z)|^2\,M(dy)M(dz).
\]
用 Cauchy 和 (3)，把 (2) 中 $v$ 换成片均值的总误差至多
\[
 C\mathcal J(v)^{1/2}
       \left(E\sum_Q \frac h{L_Q}
               \int_Q (1+\lambda_s^+)^2 M_*(dy)\right)^{1/2}
        \le C_\delta h^{1/2-\delta}\mathcal J(v)^{1/2}.
\]
最后一步用 $\max_Q L_Q^{-1}$ 的二次矩至多 $C_\delta h^{-2\delta}$，可通过任意高负矩得到。把 $b$ 换成片中一处值的误差至多 $C h^\gamma\|v\|_2$，$\gamma>0$ 来自其 Hölder 模，片均值在二次空间压缩。剩余量至多
\[
 C\|v\|_2
 \left(\sum_Q E\left[\frac{|G_s(A\cap Q)|^2}{M_*(Q)}\right]\right)^{1/2}
        \le C\|v\|_2\, h^{-C_1}s^{\eta_1}.
\]
末步由 (1)、(3) 插值得四次小幂，$M_*(Q)^{-1}$ 的二次范数至多 $C h^{-C_2}$，由 $L_Q$ 负矩及点标记 (6) 的确定多项式下盖。取 $h=s^{\theta'}$，$\theta'>0$ 充分小即证 (2)。取片中 $b$ 的值时可用其相应连续版本，只在 $A\cap Q$ 非空的片内取。

(2) 的消去针对空间位置跳项。它保留切线自己的标量 $m_s$，尚未证明这个数在不同尺度或不同切线上一样。
