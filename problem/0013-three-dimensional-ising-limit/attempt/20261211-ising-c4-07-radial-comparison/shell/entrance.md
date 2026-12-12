# 面磁场的强入口

仅用本目录[共同输入](input.md)、t15j [磁窗通量标定 (1)–(2)](../../20261211-ising-c4-05/energy/square.md)、[单梯度 (1)](../../20261211-ising-c4-05/energy/rank.md)及两点核，另用 t15g [点标记](../../20261211-ising-c4-03-even-channel/mark.md)、[曲线 (1)–(5)](../../20261211-ising-c4-03-even-channel/curve.md)、[合并 (1)–(5)](../../20261211-ising-c4-03-even-channel/fusion.md)、[乘积 (3)–(7)](../../20261211-ising-c4-03-even-channel/product.md)。各项为工作稿输入。本页不使用[额外入域条件](transfer.md)，也不假定各切线已有尺度律。

## 两种标记

沿用[标记稿](mark.md)的固定参考窗 $H=A_1^0$、$w_l(y)=\Gamma_\xi(A_l^y,H)$，$A_l^y$ 取三维径向的单位质量磁窗除以 $g(l)$，中心为 $(y,l/2)$。记参考窗移到 $y$ 后为 $H_y$，$a_1=\partial_3 E[X(y,0)H_y]$，$a_2=e_y(H_y,H_y)$。下列极限在紧片、配任意固定连续权后均于 $L^2(\pi)$ 中取，
$$
   d_j(l)=\frac{a_j}{E[\Gamma_\xi(A_l^y,H_y)^j]},\quad
   M_j(dy)=\lim_{l\downarrow0}d_j(l) w_l(y)^j\,d^2y,\qquad j=1,2 .
$$
这样 $M_2=M$，$M_1$ 是 t15g [两端分部稿](../../20261211-ising-c4-03-even-channel/plane/chain.md)的动参考测度除以 $b_{H_y}(y)$。该除数和倒数在各紧集内有确定的 Hölder 上盖，取固定网格逼近即可换元。$d_2(l)\asymp l^{-3}$，$d_1(l)=(g(l)/l)(1+O(l))$，后式来自镜像差的 Taylor 展开。$M_1$ 和 $M$ 对几乎每张面互奇异，见[方差稿](../../20261211-ising-c4-03-even-channel/variance.md)。

对光滑紧支面窗 $f$ 和 $t>0$，设
$$
     F_{t,f}=\int f(x)X(x,t)\,d^2x,\qquad
     B_t[f](y)=b_{F_{t,f}}(y).
$$
于是 $u_{F_{t,f}}=P_t\xi(f)$，$B_t[f]=D P_t\xi(f)$。磁点和导数均取[正高度壳代表](../../20261211-conformal-locality/local/point.md)。若 $f\ge0$，则 $B_t[f]\ge0$。

**结论。** 对任何紧支连续面权 $q$，
$$
 \boxed{\quad
       \int q(y) B_t[f](y)\,M(dy)
         \ \longrightarrow\ \int q(y) f(y)\, M_1(dy)
                           \quad\text{于 }L^2(\pi).
       \quad}                                                       \tag{1}
$$
若 $q$ 光滑则有正幂误差。该结论在任意固定紧集内对 $\|q\|_\infty\le1$ 的确定性 Borel 权也有一致正幂，论证见下。若 $E$ 为离 $f$ 支撑正距的紧片，则还有
$$
 \boxed{\quad
 \sup_{y\in E}
 \left|\frac{ B_t[f](y)}{2t}
       -\int f(z) k(y,z) M_1(dz)\right|
       \ \longrightarrow\ 0\qquad\text{于 } L^2(\pi).
       \quad}                                                       \tag{2}
$$
(1) 是对实际面记录的强结论。对联合测度 $\pi(d\xi)M(dy)$ 下的 $B_t[f]$ 本身，(1) 没有给出二次收敛。

## 近端的有限尺度估计

先在动参考下推导，暂记 $w_l^*(y)=\Gamma_\xi(A_l^y,H_y)$，$M_j^*$ 是相应动参考测度。记 $Z_l^y=A_l^y$ 及 $C_t^x=X(x,t)/g(t)$。对 $l\ll t$ 令
$$
  R_{l,t}(y,x)=g(t)d_2(l)\,
        w_l^*(y)\,\Gamma_\xi(Z_l^y,C_t^x)\ge0.
$$
其均值是 $x-y$ 的函数。限制 $x,y$ 在固定紧集，分档 $r\le r_0$ 取为

* 首档 $r=t$，$|x-y|<K t$；
* 其余为 $r=K t,2K t,\ldots$，$r\le|x-y|<2r$。

$K$ 是充分大的固定数，$r_0$ 为充分小的固定数。写 $\mathcal A_r(y)$ 为这一档的 $x$ 集合。下列三项中，幂和常数对 $l,t,r$ 一致。
$$
\begin{aligned}
 E R_{l,t}(y,x)&\asymp t r^{-3}\qquad(x\in\mathcal A_r(y)),\\
 E[J R_{l,t}(y,x)]
   &=E R_{l,t}(y,x)\,\mathbb E_{1,y}J\,[1+O((r/s)^\eta)]
             \qquad(J\ge0,\ J\in\mathcal F_s^y,\ r\ll s),\\
 |R_{l,t}(y,x)-E[R_{l,t}(y,x)\mid\mathcal F_s^z]|
   &\le C(s/R)^\eta R_{l,t}(y,x)\qquad
           (R=|z-y|\wedge r_0,\ s\ll R,\ r\ll R).
\end{aligned}                                                       \tag{3}
$$
这里 $\mathcal F_s^z$ 只读 $z$ 的 $s$ 孔以外的面记录，$\mathbb E_{1,y}$ 按 t15g 一次穿孔律。可将 $s$ 上限取为某一固定小常数。

核对各次比较。先在原格用中心在 $(x,t)$、宽度 $\epsilon t$ 的径向正概率磁窗除以 $g(t)$，$0<\epsilon<1/16$。格点单位按该切线的宏观长度换算。下述常数对 $\epsilon$ 一致，因为用到的只有正性、总质量、离平面的高度和在外壁投影后的振幅。后者逐磁站用清洁 Harnack 或全正臂，再对正窗取平均。对正高度的固定尺度先做格极限，再让 $\epsilon\downarrow0$，在给定面及与 $Z_l^y$ 的配对中可先用同一份分离壳，壳投影按[点插入末节](../../20261211-conformal-locality/local/point.md)在上确界范数收敛。涉及孔外条件化的第三行还用挖孔片强收敛。

在 $r\ge K t$ 的各档，这正是[两标合并 (1)–(5)](../../20261211-ising-c4-03-even-channel/fusion.md)中 $(p,q,a)=(2,1,1)$ 的有限尺度式，右端的 $q=1$ 归一因子只用来换算。具体地，写 $U,V$ 为两端投向各自半宽 $c r$ 半盒的振幅，$W$ 为从尺度 $r$ 到单位尺度的共同外振幅。它们可在互隔底面区域取可比替身。则
$$
  w_l^*(y)\asymp U W,\quad
  \Gamma_\xi(Z_l^y,C_t^x)\asymp U V,\quad
  E U^2\asymp(l/r)^3,\quad
  E V\asymp \frac{t\,g(r)}{r\,g(t)},\quad
  E W\asymp\frac r{g(r)} .
$$
这给第一行。第二行只需把 $w_l^*(y)/U$ 分成近端、共同轴段及远端的乘积，给定轴段的一次重权后按相对混合分开。$\Gamma_\xi(Z_l^y,C_t^x)/(UV)$ 在取近端时改动的相对量有正幂上盖，用所引稿 (5) 的两个侧顶壁的相对表。第三行用[乘积稿 (3)–(4)](../../20261211-ising-c4-03-even-channel/product.md)的远端改动比较。以上并未要求一枚窄正窗的形状与 $A_l^y$ 相同。

首档中两个水平点可以相同。此时以 $t$ 代 $r$，仍有 $w_l^*(y)\asymp U W$，而 $\Gamma_\xi(Z_l^y,C_t^x)\asymp U$。取 $c t$ 的第一端侧顶壁，另一端用高度 $t$ 的清洁小盒，固定倍 Harnack 从轴点经过高度 $t$ 到 $x$，下盖允许依赖 $K$。两端支撑分别取在高度至多 $t/4$ 和至少 $3t/4$。给定底面，第一端投影减最小值再除以 $U$ 有界，另一端在自己的清洁小盒投影后有界。两者协方差在固定正上下界间。因此填掉半宽 $u\gg K t$ 以外的底面时，归一后的协方差相对变化至多 $C(t/u)^\eta$，由同一实场赔率。近端振幅 $U$ 不动。把 $w_l^*(y)/U$ 如上一段分解，取 $u=t(s/t)^{1/3}$、$v=s(t/s)^{1/3}$，在 $\ll$ 条件里给 $K$ 足够余量。按[合并稿第二节后半](../../20261211-ising-c4-03-even-channel/fusion.md)分开 $u$ 内和 $v$ 外，得到第二行。一枚远孔的改动对上述两盒联合表的相对影响至多 $C(s/R)^\eta$，对 $w_l^*$ 用乘积稿 (3)，得第三行。这就补上了原两标分离小窗的公式不直接覆盖的首档。

## 四点和按档求和

取非负确定性 $|q|\le1$，暂把 $f(x)$ 换为一。置
$$
 \lambda_r=\int_{\mathcal A_r(y)} E R_{l,t}(y,x)\,d^2x\asymp t/r,\qquad
 Z_r(q)=\lambda_r^{-1}\int q(y)\!\int_{\mathcal A_r(y)}
                           R_{l,t}(y,x)\,d^2x\,d^2y .
$$
对 $q$ 支撑的固定紧集，有某个 $\delta>0$，
$$
              \|Z_r(q)-M_1^*(q)/a_1\|_2\le C r^\delta .          \tag{4}
$$
详述与[乘积稿 (5)–(7)](../../20261211-ising-c4-03-even-channel/product.md)接合的条件。以边长 $r/20$ 的片 $B$ 切分，$X_B=Z_r(q{\bf1}_B)$、$Y_B=M_1^*(q{\bf1}_B)/a_1$。则
$$
       E X_B^2+ E Y_B^2\le C r^{4-\rho},\qquad 0<\rho<1 .
$$
对于非首档，两个 $y$ 端在同一枚片内，两个 $x$ 端都与该片有正比例间隔。乘积稿的四点上盖逐个使用 $U^2,V,W$ 的分解，$V$ 只须与标准尺度 $t$ 的正窗振幅双向可比，故仍适用。对于首档，归一的 $R_{l,t}/E R_{l,t}$ 由常数倍 $(U^2/E U^2)(W/EW)$ 上盖，无需再保留两枚 $x$ 的振幅。对两点 $y,y'$ 共用外振幅 $W$，选在这批半盒以外，$E W^2/(EW)^2\le C r^{-\rho}$。内振幅积的归一均值按[曲线 (3)](../../20261211-ising-c4-03-even-channel/curve.md)在 $r$ 的单位下至多 $C(1+(|y-y'|/r)^{-\rho})$，可积。这些原格替身只用于上下界，固定尺度传递时仍换回正窗。

对片距 $R$ 远大于 $K r$ 的两片，用 (3) 后两行及点标记相同的远端稳定式，按乘积稿取 $s=\sqrt{r R}$，即得
$$
 |E[(X_B-Y_B)(X_{B'}-Y_{B'})]|
          \le C(r/R)^{\eta'}r^4 R^{-\rho} .
$$
$R$ 可截在 $r_0$。确切地，先把第二片的量投影到第一片的 $s$ 孔外，相对代价 $O((s/R)^\eta)$。按 (3) 第二行将第一片一次替为 $Y_B$，代价 $O((r/s)^\eta)$；用同法交换两片，将上盖中的两份量都换成 $Y$，其乘积均值按曲线稿 (3) 控制。近片用四点上盖。取 $\eta'+\rho<2$ 后求和得 (4)。

原来 $f$ 光滑紧支，逐档把 $f(x)$ 换为 $f(y)$，误差在二次范数中至多 $C r\lambda_r$，用 (4) 对 $|q|$。$\lambda_r r^\delta$ 按档可和且和为 $O(t^\delta)$，取 $0<\delta<1$。余下 $|x-y|\ge r_0$ 的固定紧集，利用两点核一致有界和 $g(t)E\Gamma_\xi(C_t^x,H_x)\asymp t$，二次代价 $O(t)$。这里需限制两端积分。具体用有限尺度的动参考核界，得到归一后两个局部质量的乘积。以小于 $r_0/100$ 的有限个水平片覆盖两支撑，分离的两片使两端振幅分别可用局部替身。两枚 $y$ 端、两枚 $x$ 端各成一组，用相对混合把两组分开，组内只需曲线稿 (3)。固定尺寸的片与另外一片相距不足 $r_0/2$ 时不参与此估计。故此处只依赖已列的二次输入。

记 $\lambda(l,t)$ 为以上各个近档的 $\lambda_r$ 之和。已得
$$
 \left\|\iint q(y)f(x) R_{l,t}(y,x)\,d^2x\,d^2y
             -\frac{\lambda(l,t)}{a_1} M_1^*(q f)\right\|_2
                         \le C t^\delta .                         \tag{5}
$$
有号测试按正负部分处理，常数可取与 $\|q\|_\infty$ 成比例。

## 入口的绝对单位

固定 $t$ 令 $l\downarrow0$，(5) 第一项按单梯度一致极限和测度强收敛趋于 $\int q D_y^*F_{t,f}\,M_2^*(dy)$，$D_y^*F=b_F(y)/b_{H_y}(y)$。确实对 $F_{t,f}$ 可用正高度壳的有界代表，对固定 $t$ 两点即使水平重合也有竖直余量。$q$ 允许有界 Borel，用[曲线 (1)–(2)](../../20261211-ising-c4-03-even-channel/curve.md)。取 $\lambda(l,t)$ 的任一聚点，仍有 (5)。

用 $q(y)/b_{H_y}(y)$ 代 $q$，就换回本页固定参考。该替换保持一个正幂上界。先在格宽 $t^\epsilon$ 的有限个片内用各自中心的有界随机系数乘 (5)，合计只损失 $O(t^{-2\epsilon})$，确定的 Hölder 模使替换余项为 $O(t^{\eta\epsilon})$，使用正的总质量上盖。取 $\epsilon$ 充分小即可。

最后取 $f\ge0$ 非零，$q$ 在其支撑邻域为一、光滑紧支。固定参考下，左端第一项的均值为
$$
 E[(P_t\xi(f)) L_q u_H]
        = E[\xi(f)L_q u_H]+O(t^\gamma)
        = E M_1(f)+O(t^\gamma)
$$
某个 $\gamma>0$。首式误差用 $L_q u_H\in L^2$，以及面二点在 $r\le t$ 的 $O(r^{-2\beta})$ 上盖与 $r>t$ 的 $O(t^2r^{-2-2\beta})$ 增量上盖，$\beta<3/4$。末式用 t15g [单端分部 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)。$E M_1(f)>0$，所以每个所取聚点除以 $a_1$ 都是 $1+O(t^{\delta'})$。这给 (1)，不必选择 $\lambda$ 的极限版本。

## 离端的点态响应

在 $y\in E$ 时，按 t15j [两点核 (1)](../../20261211-ising-c4-05/energy/kernel.md)及端点替换，
$$
 B_t[f](y)=\int f(x)g(t)\Gamma_\xi(C_t^x,H)
             [k(y,x)+O(t^\eta)]\,d^2x .                          \tag{6}
$$
确实 $C_t^x$ 端以高为 $t$ 的清洁盒置换，振幅由同样位置的标准正磁窗振幅上盖，分母有对应下盖，故该稿双端极限的单端比值误差仍一致。也可在原格用有号秩一式把任意两枚高为 $t$ 的正磁窗互换，再用同一上确界界去掉窗宽。

第二因子 $g(t)\Gamma_\xi(C_t^x,H)/(2t)$ 作为面测度密度，配任意固定有界面权后于二次范数趋于 $M_1$ 相应读数。核对点源的归一。按点标记 (8) 的证明，窄窗和 $A_{2t}^x$ 同时取为近端读数，其投影除以 $g(t)$ 后一致有界且有序振幅可比，故两者在一次重权下对 $s$ 孔外的归一密度比为 $1+O((t/s)^\eta)$。按曲线稿 (3)–(5) 比较两窗的互乘及自乘，离重合处仍有相同的误差，近重合处分别用 (3)。积分即给归一一次标记的同一个二次极限。镜像差给 $g(t)E\Gamma_\xi(C_t^x,H_x)=2t a_1+O(t^2)$，换回固定参考仍用单端比值。最后 $k$ 在分离紧集有确定的 Hölder 模和确定上界，可以按固定精度同时离散化 $x,y$。在有限格上逐项以有界随机系数乘二次收敛，再送格宽趋零，得 (2)。
