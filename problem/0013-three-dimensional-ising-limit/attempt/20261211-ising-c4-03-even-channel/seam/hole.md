# 先挖孔再引入壁预测

ising-03，Lacia。以本机 `a337d959` 的同题工作稿为准。本页仅作条件数学证明，沿用[贴面波动](../plane/fluctuation.md)、[两端振幅](../plane/refined.md)、[单端混合](../boundary.md)、[点标记](../mark.md)、[镜偶接触](../plane/contact.md)与其上游。这里补[两系数之差](../plane/mismatch.md)开头标出的强逼近缺口。只用固定资料的[整面](../../20261211-tangent-uniqueness/fk/sharp.md)和[挖孔面](../../20261211-tangent-uniqueness/fk/subplane.md)强收敛。没有使用固定盒壁预测的强收敛。

## 结论

$X$ 是任一实际磁切线，取轴距一二点归一。$O$ 是具[镜偶接触稿](../plane/contact.md)所列三次壳界和一次导数界的平移协变镜偶插入。采用[两系数之差](../plane/mismatch.md)的记号
\[
 r_q^O(t)=c_q^O(t)/a_q,\qquad \delta_O(t)=r_1^O(t)-r_2^O(t),\qquad
 V_t^O(x;H)=\Gamma_\xi(O(x,t),H),\quad H=A_1^0 .
\]
对 $0<h<h_0$ 和 $0<\tau<\tau_0$ 令 $t=h\tau$，$\widehat X(z)=X(hz)/g(h)$，$\widehat O(z)=h^3 O(hz)$。帽号系数均用新单位的参考窗。有一个 $\epsilon>0$ 使
\[
 \boxed{\quad r_q^O(h\tau)=\widehat r_q^{\widehat O}(\tau)+O(\tau^\epsilon),\qquad q=1,2.\quad}
 \tag{1}
\]
常数可对同一壳界、导数界和所用切线族的一致上游估计统一。特别地，取固定光滑紧支面权 $f$，在零点邻域为一。对每个 $b>0$ 存在 $c_b,t_b>0$，使
\[
 |\delta_O(t)|\ge b,\quad 0<t<t_b
    \quad\Longrightarrow\quad
 c_b\le \sqrt t\,\|V_t^O(f;H)\|_2\le C .
 \tag{2}
\]
因此原稿 (1)–(2) 在其余候选输入下成立。没有证明 $\delta_\Theta(t)$ 的消失，亦没有证明 (2) 的逆向。

## 仅对补孔差作局部展开

以小单位叙述。原点方孔半宽 $\rho=\tau^{1-\theta}$，$w=16\rho$，$\theta>0$ 充分小。令 $P_\rho$ 为仅给孔外面记录的投影。设 $G,G_i$ 是有界的闭上半空间读数，与零点距离至少一固定正数，允许依赖原格和远处底面。取 $v_i=u_{G_i}$，$v_i^{>\rho}=P_\rho v_i$。以 $m$ 表一枚光滑面磁窗 $\varphi$ 的读数，$m^{>\rho}$ 只删去窗内落在孔中的部分。$P(v,m)$ 是固定多项式，对 $m$ 至多一次，记 $P^{>\rho}=P(v^{>\rho},m^{>\rho})$。取 $W\ge0$ 只读距离零点大于上述窗半径充分大固定倍的远底面。

在原格用 $K$ 代替 $\widehat O(0,\tau)$，只要求支在正高度小壳内且 $\|K\|_\infty\le C\tau^{-3}$。写 $\widehat H=A_1^0$ 为小单位参考磁窗，$\widehat b_w=\Gamma_\xi(A_w^0,\widehat H)$，并写
\[
\begin{aligned}
 C_2(K)&=E[(u_{\widehat H}-P_\rho u_{\widehat H})\Gamma_\xi(K,\widehat H)],\\
 C_1(K)&=E[\xi({\bf1}_{Q_\rho^P})\Gamma_\xi(K,\widehat H)],\\
 A_2&=\frac{\sum_i E[W P_{v_i}\Gamma_\xi(A_w^0,G_i)\Gamma_\xi(A_w^0,G)]}{E\widehat b_w^2},\\
 A_1&=\frac{\varphi(0)E[W P_m\Gamma_\xi(A_w^0,G)]}{E\widehat b_w}.
\end{aligned}
\]
这里所有窗按当前单位归一。则在固定正尺度并取足够细的原格时，
\[
\begin{aligned}
 E[W(P-P^{>\rho})\,\Gamma_\xi(K,G)]&=C_2(K)A_2+C_1(K)A_1
                         +O(\tau^{-3}\rho^{3+\gamma}EW),\\
 |A_1|+|A_2|&\le C EW
\end{aligned}
\tag{3}
\]
对某个 $\gamma>0$ 成立。格胞取整引起的窗中心误差在固定尺度取极限时消失。式 (3) 完全不需要 $K$ 和其镜像有共同壳代表。

为核对，先按[单端混合 (7)](../boundary.md)在原格的证明把一个补孔差留下，其余坐标改为只读半宽 $\rho^{1/4}$ 孔外。预测差及 $\tau^3\Gamma_\xi(K,G)$ 各由[镜偶接触 (5)](../plane/contact.md)的同一近远分解表示为 $b$ 乘近端因子和远端因子之积，余项为 $O(b\rho^\gamma)$。$b$ 是高度 $w$ 至固定小高度的正轴站协方差。预测差用该式本身，协方差用其下一段。任意固定底面下的[全记录相对影响 (1)](../../20261211-ising-c4-05/oscillation.md)只要求读数有同一上界及相同距离余量。[逐面秩一 (6)–(7)](../annealed.md)把远因子局部化在孔外，适用于同一上界的原格函数。

以 $b^q$ 重权，$q=1,2$。将 $W$ 并入远因子用[重权混合 (1)](../mixing.md)，相对误差乘远因子的绝对一次矩。此矩的费用由 $E[W b^q]\lesssim EW\,E b^q$ 和[单端混合 (3)](../boundary.md)的磁窗矩界给出。确实先将 $b$ 在固定小半径分段，至终点的固定倍率部分可由常数夹住，余下部分与 $W$ 互隔。若同乘半径 $l$ 的一档磁环，先在 $cl$ 与 $Cl$ 处分段，保留该磁环及两段各自的非负读数，以固定倍率相对表分开，$W$ 仍与最外段分开。$l\lesssim w$ 时只需保留外段。磁环费用为 $Cl^2\widehat g(l)$，对内圈可和。该论证对任意固定阶成立。因此附加的 $W$ 只给每项上盖添 $EW$。另一枚补孔差的代价有严格幂，预测差至多 $C\rho^{1+\kappa}$，磁差在相应重权下用上述磁环矩。由此两项近端因子分别以 $C_2(K)$ 和 $C_1(K)$ 标定，远比值中的 $\rho^{1/4}$ 孔外因子再换回原变量，仍有严格幂。这就是 (3)。

对固定 $h,\tau$，只在连续场的正高度小壳上选择 $\widehat O$ 的有界代表，再以同上界、同支撑的磁柱逼近并传到原格。$C_q(K)$ 只用固定参考读数及固定孔投影，先取格极限再去柱逼近，所得为
\[
 C_q(\widehat O)=\widehat c_q^{\widehat O}(\tau)+O(\tau/\rho).
 \tag{4}
\]
这里才使用[单端混合 (6)](../boundary.md)的共同壳，远读数仅为 $\widehat H$，对 $q=1$ 还用参考面窗在孔内恒一。取 $\theta$ 使 $\tau^{-3}\rho^{3+\gamma}+\tau/\rho\lesssim \tau^\epsilon$。下文 (3) 的左侧会在原格恒等变换后仅含固定几何的原始读数。对其余 $A_q$ 只需一致界、正下界，或在固定有限次应用时共取其数值子列。无需原格 $G_i$ 的任何极限。

## 大单位的外项

令 $J_h(y;H)$ 为[两端振幅稿](../plane/refined.md)定义的四次平移差，取 $|y-x|_\infty\le M h$，$M$ 固定。以 $x$ 为孔心，$0<s\le c h$。将其写为预测多项式，各正位移项用
\[
 \Gamma_\xi(K_j,H)=u_{K_jH}-u_{K_j}u_H,\qquad K_j=\tau_{jh}K_h^y,\quad 1\le j\le4,
\]
第零项用 $m_h^y(u_{A_h^y H}-u_{A_h^y}u_H)$。令 $J_h^{>s}$ 将所有预测分别作 $P_s$ 投影后再代入，且将 $m_h^y$ 删去孔内部分。这里 $P_s$ 仍仅给孔外面资料。此操作通常与直接投影 $J_h$ 不同。令 $B_r(x)=\Gamma_\xi(A_{16r}^x,A_1^x)$。对 $x$ 留在固定小紧片、$H$ 取上述固定窗，有
\[
\begin{aligned}
 E[B_r(x)|J_h^{>r}-J_h^{>2r}|]&\le C_M r^3,\qquad 0<2r\le c h,\\
 E[B_r(x)|J_h^{>r}|]&\le C_M h^3,\qquad c h/2\le r\le c h .
\end{aligned}
\tag{5}
\]

先在原格，以中心 $x$、半宽 $Lh$ 的上半盒侧顶壁预测 $H$，$L\gg M+10$。壁外的底面和侧顶壁给出的预测记 $a+UG$，$a$ 为最小值，$U$ 为振幅，$0\le G\le1$。$a,U$ 只读距离 $x$ 至少 $Lh$ 的底面。$G$ 只读此底面及侧顶壁。与[两系数之差 (4)–(5)](../plane/mismatch.md)相同，
\[
 E U\asymp h/g(h),\quad E U^2\asymp h^3,\quad
 J_h^{>r}(y;H)=U J_h^{>r}(y;G),\quad J_h(y;H)=U J_h(y;G).
 \tag{6}
\]
最后两式因为 $a,U$ 都在孔外，且 $a$ 在预测协方差的两项中严格相消。例如 $P_r u_{K_jH}=aP_r u_{K_j}+U P_r u_{K_j G}$。所有 $K_j$ 和 $A_h^y$ 与壁分离，可将磁窗在小清洁盒中换成有统一上界的局部代表。壁预测 $G$ 只在原格使用。

以 $\beta_r$ 表 $x$ 处半宽 $16r$ 至 $c_0 h$ 的归一化正窗振幅，$c\ll c_0\ll1$。由[点标记 (5)、(9)](../mark.md)和[两端振幅 (4)](../plane/refined.md)可用
\[
 B_r(x)\lesssim_M U\beta_r,\qquad
 E\beta_r^2\lesssim(r/h)^3,\qquad
 E\beta_r\lesssim (r/h)g(h)/g(r).
\]
同一 $O_M(\beta_r)$ 控制 $J_h(G)$ 中各预测坐标的 $P_r-P_{2r}$ 差，因为各正高度读数最低高度为 $h$ 的固定倍，且 $G$ 远离孔。$\beta_r$ 可在固定倍比较下换成只读 $x$ 附近 $O(h)$ 内底面的振幅。因此
\[
 |J_h^{>r}(G)-J_h^{>2r}(G)|
  \lesssim_M \beta_r(1+|m_h^{y,>r}|)+|m_h^{y,>r}-m_h^{y,>2r}|.
\]
将此式乘 $U^2\beta_r$ 取期望。第一项用二次权下磁窗的一次矩上盖，第二项用一次权下磁环的一次矩上盖，两者均按 (3) 证明中分段处理，外权为 $U^2$。在 $h$ 单位下，后一磁环费用至多 $C(r/h)^2g(r)/g(h)$。因此两项合计至多
\[
 C_M h^3\left((r/h)^3+(r/h)\frac{g(h)}{g(r)}(r/h)^2\frac{g(r)}{g(h)}\right)
     \lesssim_M r^3 .
\]
末档用所有预测有界及外权下的磁窗一次矩。这就给出 (5) 的格上版本。原式只含固定窗、整面和单孔预测以及 $B_r$，故按其强收敛传递。用磁窗本身取极限时以 Wick 矩作截断，清洁小盒替身只在原格估计中使用。

现在先在连续场，用[单端混合 (4)](../boundary.md)逐档作用于 $J_h^{>r}-J_h^{>2r}$，并在最后一档作用于 $J_h^{>r}$。每档至多 $C_M t/r$，所以
\[
 \left|E[V_t^O(x;H)J_h^{>s}(y;H)]\right|
        \le C_M t/s,\qquad 16t<s\le c h .
 \tag{7}
\]
这里共同壳只与原来的固定 $H$ 及孔外面读数配对。尤其无需把共同壳变成原格上对任意 $G$ 成立的等式。

## 接触系数换算

令 $s=h\rho$，取 $x=0$。先在大单位使用[镜偶接触 (8)](../plane/contact.md)和[单端混合 (6)](../boundary.md)，有
\[
\begin{aligned}
 c_2^O(t)&= E[V_t^O(0;H)(u_H-P_s u_H)]+O(t/s),\\
 c_1^O(t)&= E[V_t^O(0;H)\xi({\bf1}_{Q_s^P})]+O(t/s).
\end{aligned}
\]
第一行在原格由壁预测恒等式化为小单位下 (3) 取 $W=U^2,\ P=u_G$ 后乘 $h^{-3}$。第二行对应 $W=U,\ P=m$，乘 $g(h)/h$，此处选小单位参考面窗，恰在小孔内恒一。由 (3)–(4)、(6) 得
\[
 c_q^O(h\tau)=D_q\,\widehat c_q^{\widehat O}(\tau)+O(\tau^\epsilon),
 \quad 0<c\le D_q\le C .
 \tag{8}
\]
其中 $D_2=h^{-3}E[U^2\Gamma_\xi(A_w^0,G)^2]/E\widehat b_w^2$，$D_1=(g(h)/h)E[U\Gamma_\xi(A_w^0,G)]/E\widehat b_w$，$A_w^0$ 均取小单位。每个分子可直接按 (6) 使用原来的 $H$，成为 $E[\Gamma_\xi(A_{wh}^0,H)^q]$，所以这两个数本身也有极限。双向比较由[点标记 (9)](../mark.md)及 $\widehat g(w)=g(wh)/g(h)$ 给出。

$D_q$ 与 $O$ 无关。将相同证明用于 $-T_{33}$，按[单位换算 (3)](../../20261211-conformal-locality/stress/separated.md)及[法向标定](../boundary.md#法向标定)，有 $a_q=D_q\widehat a_q+O(\tau^\epsilon)$。两种标定常数都有上下正界，由[点标记 (4)、(9)](../mark.md)所用的分离磁二点导数和平方标定。这就证明 (1)。

## 检出

取 $O^\circ=O+r_2^O(t)T_{33}$。由 (1) 和标定，
\[
 \widehat c_1^{\widehat O^\circ}(\tau)=\widehat a_1\delta_O(t)+O(\tau^\epsilon),\qquad
 \widehat c_2^{\widehat O^\circ}(\tau)=O(\tau^\epsilon).
\]
对 $|y-x|_\infty\le Mh$，用 (7) 先丢弃 $J_h^{>s}$。仅对补孔差用 (6) 及 (3)，取 $W=U^2$，$P$ 为 $J_h(y;G)$ 对应的小单位多项式，外乘 $h^{-3}$。第零项是唯一含面磁窗的项，其偏导为 $\Gamma_\xi(A_h^y,G)$。因而
\[
 E[V_t^{O^\circ}(x;H)J_h(y;H)]
     =\widehat a_1\delta_O(t)\phi((x-y)/h)\,B_{x,y}+O_M(\tau^\epsilon),
 \qquad
 B_{x,y}=h^{-3}\frac{E[\Gamma_\xi(A_h^y,H)\Gamma_\xi(A_{wh}^x,H)]}{E\widehat b_w}.
 \tag{9}
\]
$B_{x,y}$ 的表达式已经把两份 $U$ 换回原 $H$。对 $x,y$ 在固定小紧片且 $|x-y|_\infty\le h/16$，$B_{x,y}$ 有独立于 $M,\tau,h$ 的正上下界。用[点标记 (5)](../mark.md)在半宽 $h$ 处分段，短段均值可比于 $E\widehat b_w$，共同外段平方均值可比于 $h^3$，两段用固定比例相对表。两中心只差 $h/16$，固定倍率 Harnack 比较的常数统一。

取闭方片 $D$ 有正面积且紧含于 $f=1$ 的开集，靠近零点。对 $y\in D$ 和 $|x-y|_\infty\le Mh$ 用 (9)，外部用[两端振幅 (1)](../plane/refined.md)，积分费用至多 $C h^2/M+C h^3$。先依 $b$ 取 $M$ 大，再取 $\tau$ 小，保持这两个数固定而令 $h=t/\tau$ 小。在 $|\delta_O(t)|\ge b$ 时有
\[
 \left|E\left[V_t^{O^\circ}(f;H)\int_D J_h(y;H)\,d^2y\right]\right|\ge c_D b h^2 .
\]
由于[两端振幅 (3)](../plane/refined.md)给后一积分的二次范数上盖 $C_D h^{5/2}$，而法向应力的 [通量 (1)](../../20261211-conformal-locality/choice/comparison/flux.md)给 $\|V_t^{T_{33}}(f;H)\|_2=O(1)$，得到 (2) 的下盖。上盖由[贴面波动 (2)](../plane/fluctuation.md)给出。

上述所有固定正几何的格极限均先于 $\tau,h$ 的最终选择。这里只消除了原稿对变化壁预测再作共同壳强逼近的需求。排除真实应力迹的非零贴面波动仍是独立问题。
