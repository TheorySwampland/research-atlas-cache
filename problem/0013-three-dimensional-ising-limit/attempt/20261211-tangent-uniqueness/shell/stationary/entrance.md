# 首态平均的单标记强入口

采用[联合型余项 (1)](hodge.md)、[首态平均高矩 (1)](power.md)、[混合分割 (4)–(5)](pair.md)、[仿射分部 (3)][affine]及[刚体通量 (6)][flux]、[固定片行和 (2)][record]、[正磁窗尺度比较 (5)][compare]、07 [真面磁入口 (1)][entrance]和[首态幂误差 (1)–(3)][power]的全部候选输入。沿用 $A,D,\pi,\mu,M,c_H$ 等记号。正参考窗 $H$ 取 [真面磁入口][entrance] 的同一枚，$h=u_H$，$Dh=1$。以 $M_1$ 为该稿的一次标记。

## 结论

取 $0<r\le1$，写
$$
       N_r=g_X(r)/\ell(X_{[r]}),\quad
       F_r(f)=N_r\int f(x)v_{r,x}\,d^2x,\quad
       \nu_r(f;dy)=D_y F_r(f)\,M(dy).
$$
$\ell$ 为[首态幂误差 (2)][power]的无穷远振幅。此处 $F_r(f)$ 与[联合型稿](hodge.md)的 $U_f$ 相差的正因子在两个一致正常数之间。事实上对固定非零非负参考窗，前者按该稿及磁二点有一致上下盖，后者由[短时间 (7)](short.md)同样成立。余下离零的闭区间直接用滑动幂、磁窗重叠和 $\ell$ 的上下盖。

对固定光滑紧支面权 $f$、固定连续紧支实函数 $q$，有
$$
 \boxed{\quad
        \int q(y)\nu_r(f;dy)
                 \longrightarrow \int q(y) f(y) M_1(dy)
                                  \qquad\text{于 }L^2(\pi).\quad}     \tag{1}
$$
误差可对实际切线一致。对上确界一、支在固定紧集的任意实面权另有
$$
         \left\|\int |D_yF_r(f)|\,M(dy)\right\|_2\le C .              \tag{2}
$$
(1) 是标记积分的零阶极限。对于与 $f$ 分离的测试，右边为零，不由 (1) 断言除以 $r$ 仍有极限。

## 仿射权与一次分部

下文 $U,V$ 可取任意固定有限个 $F_r(f)$ 的有界系数实线性组合。半径各自允许不同。$b_U=DU$，$c_U$ 为对称三点核。$Z$ 是固定紧片，$\lambda(z)$ 为支于 $Z$ 的有界可测确定向量，$a_z(y)=\lambda(z)\cdot(y-z)$。有
$$
 \begin{aligned}
 E\iint a_z(y)b_V(y)b_U(z) M_y M_z
    &= E\int V b_U(z) L_{a_z}h\, M_z\\
    &\quad-E\iint V a_z(y)\big[c_U(y,z)+c_H(y,z)b_U(z)\big]M_y M_z.
 \end{aligned}                                                       \tag{3}
$$
令 $B_U=\int_Z |b_U(z)|M_z$，取固定 $\gamma>0$ 小于[高矩稿 (1)](power.md)的额外幂。于是
$$
 \left|E\iint a_z(y)b_V(y)b_U(z) M_y M_z\right|
     \le C_Z\|\lambda\|_\infty\|V\|_{2+\gamma}
                 \left(\|B_U\|_2+\|d\,c_U\|_{L^2(E M M)}\right),
                            \qquad d=|y-z| .                         \tag{4}
$$
确实 $L_{a_z}h$ 是刚体微分的磁窗预测，有确定上盖 $C_Z\|\lambda\|_\infty$。按[固定片行和 (2)][record]及其证明，
$$
       M(\mathbb R^2)+\sup_{z\in Z}\int |y-z|\,|c_H(y,z)|\,M_y
$$
有全部一致正矩。紧片上用同稿的二幂网格上盖，远于紧片时 $|c_H|\le C_Z$，用 $M(1+|y|^2)$ 的矩。故含 $c_H$ 的项按先对 $y$ 积分后 Cauchy 支付，含 $c_U$ 的项对两点同时用 Cauchy 即得 (4)。

核对 (3) 的定义域。用[标记分部 (3)][form]的同一乘积展开，直接在联合型核上计算，使通量从一开始就是无截断的仿射权。对固定 $z$ 位置紧支掩膜，取联合型核 $u_n(z)$ 逼近该掩膜乘 $b_U(z)$。可再乘固定大一级掩膜，故位置共同紧支。核上每项为位置函数乘有界预测的光滑函数，按[测度梯度 (1)][regular]对 $\int u_n(z)\lambda(z) M_z$ 及另乘 $z_i$ 的版本作普通梯度分部。逐个 $i$ 与 $y_i D h$、$D h$ 配对，散度是刚体磁窗导数。于是 (3) 中方括号在此时写成
$$
             D_y u_n(z)+2 c_H(y,z)u_n(z) .
$$
对 $V$ 先取有界预测。$D_y u_n(z)$ 在 $E M M$ 的二次空间强收敛，另一因子的 $y$ 一次权用 $E[M(Z)M(1+|y|^2)]$ 控制。含 $c_H$ 的项用上述行上盖与 Cauchy，通量项用刚体上盖。左边由 $b_V$ 全局有界和位置质量高矩控制。故可直接使 $u_n$ 趋于掩膜乘 $b_U$，由联合型微分的识别得 (3)。最后让 $V$ 按 $D$ 图及 $L^{2+\gamma}$ 趋近所需输入。左边只须
$$
                      E B_U^2\,M(1+|y|^2)<\infty .
$$
这由下面的带权梯度界、$B_U^2\le M(Z)\int_Z |b_U|^2 M$ 和质量上盖得到。右边由 (4) 的证明传递。该做法不对截断通量作任何同片加权假设。

## 位置尾和紧片总量

写 $P_y=(1+|y|^2)^{1/2}$。对 $U=F_r(f)$，$|f|\le1$、支在固定单位片，取任意有正距的外部 $E$。在所有下式中，$Y\ge1$ 可取[混合分割 (4)](pair.md)的随机上盖，增大到还控制 $M(P^2)$。后一句由[随机上盖 (4)–(5)][major]即可，在半径 $R\ge1$ 的二幂环，$M(P^2)$ 的费用至多 $C R^{1-2p}Y_R$，其梯度平方根的各阶矩再付 $O(R^{1/2})$，可和。格子移至任一固定中心只改常数。由[混合分割的加权分部](pair.md#误差的幂)和 $P^2\lesssim r^{-2}\rho_x$，
$$
      \int Y^q P^2 |b_U|^2\,d\mu\le C_q r^{-2-2\beta}.
$$
无权时由互测，$\int_E P^2|b_U|^2 d\mu\le C_E r$，因为 $P^2\le C_E\rho_x$ 于该处。故按 Hölder 和 Cauchy，
$$
           \left\|\int_E P_y |b_U(y)| M_y\right\|_2
                                    \le C_{E,\epsilon} r^{(1-\epsilon)/2}.
                                                                    \tag{5}
$$
若 $E$ 与支撑的距离为 $a\le1$，常数只付 $a^{-1}$。固定紧集中的 $f$ 可用有限片分解取得同样上盖。

取 $S$ 为单位方片，$\widetilde S$ 为大固定倍扩大。令
$$
           H_0(r)=\sup_X E\left(\int_{\widetilde S}
                               D_y F_r(\mathbf1_S)M_y\right)^2 .
$$
对每个固定 $r$ 有限，离零的紧段也一致有限。由正性，上确界一并控制支在 $S$ 且 $|f|\le1$ 的情形。先取固定小数 $l$，$r\le l$。在 $\widetilde S$ 中按边长 $l$ 的方格分割 $y$，近对角 $d\le l$ 处两位置都落在某一三倍格内。对每格把 $f$ 分为五倍格内和外两份，外份由 (5) 处理。内份改以 $5l$ 为长度单位，用当地参考窗 $H_{5l}$，其梯度在三倍格内由[严格壁臂比较 (5)][compare]下盖 $c l^{-p}$。于是原参考下的标记积分绝对值至多为当地参考下的 $C l^p$ 倍。换元时质量多一份 $(5l)^{-1}$，平移平均多 $(5l)^2g_X(5l)$，由 $N_r$ 的定义这是精确倍率。因此
$$
 E\iint_{\substack{y,z\in\widetilde S\\d\le l}}
                   b_U(y)b_U(z)M_y M_z
        \le C l^{2(p-\beta)} H_0(r/(5l))+C_l r^{1/2}                 \tag{6}
$$
对 $f=\mathbf1_S$ 成立。这里已计入 $O(l^{-2})$ 片，使用平方三角不等式。

对于 $d>l$，(3) 取 $U=V$，$\lambda(z)=-z\,\mathbf1_{\widetilde S}(z)$。两端均在 $\widetilde S$ 时，交换位置取平均后仿射权变成 $d^2/2$。在 $y$ 外出的部分按 (5) 付 $C\sqrt{H_0(r)}$。由 (4)、[一致高矩](power.md)和[联合型余项 (1)](hodge.md)，得到该远距部分至多 $C_l(1+\sqrt{H_0(r)})$。将两项相加，取 $l$ 充分小，再以 Young 吸收平方根，得
$$
                     H_0(r)\le\tfrac12 H_0(r/(5l))+C_l .
$$
迭代得共同上盖。合并 (5) 得 (2)。同一证明将 (6) 用在任意固定紧片和固定紧支非负有界上盖窗，给
$$
             \limsup_{r\downarrow0} E\iint_{d\le l}
                      b_U(y)b_U(z)M_y M_z\le C l^{2(p-\beta)}         \tag{7}
$$
这里可先以有限枚单位片之和作上盖，交叉项在每一三倍格的积分用平方不等式。两端都离开大紧集的部分由 (5) 去掉。若两槽为两种不同半径，仍可对三倍格内总量平方应用 (6) 的证明，得到相同的上极限。

## 两半径的强 Cauchy 比较

先取光滑非负 $f$，固定连续紧支 $q$。记 $b=D(F_r(f)-F_s(f))$，$r,s\downarrow0$。以下误差对切线一致。用 $|b|\le D F_r(f)+ D F_s(f)$，(2)、(5)、(7) 对该上盖适用。要证
$$
                     E\left(\int q(y) b_y M_y\right)^2\to0 .
$$
固定 $0<\eta<l/10$。将 $f$ 光滑非负分解成有限和 $\sum_i f_i$，每份支在半径 $\eta$、中心 $x_i$ 的片内。置 $V_i=F_r(f_i)-F_s(f_i)$。按[首态幂误差 (1)–(2)][power]，$\|V_i\|_2\to0$，由[一致高矩](power.md)可得 $\|V_i\|_{2+\gamma}\to0$，必要时减小 $\gamma$。在 (4) 取 $U=F_r(f)-F_s(f)$，$V=V_i$，
$$
           \lambda_i(z)=q(x_i)q(z)
                  \frac{x_i-z}{|x_i-z|^2}\mathbf1_{|x_i-z|\ge l} .
$$
由于 (2) 和联合型余项上盖，每份 (3) 的左边趋零。对固定分解可求和。

现在比较这份和与所需平方。$|y-x_i|>2\eta$ 的部分由 (5) 及 (2) 去掉。其余位置在 $|x_i-z|\ge l$ 时把 $a_z(y)$ 换为 $q(y)q(z)$，绝对误差至多 $C_q(\eta/l+\omega_q(2\eta))$，$\omega_q$ 为一致连续模。全部 $|D V_i|$ 的和由 $D F_r(f)+D F_s(f)$ 上盖，故这一步对总和只付同阶误差。遗漏的 $|x_i-z|<l$ 部分有 $d<2l$，由 (7) 支付 $C_q l^{2(p-\beta)}$。先送两半径到零，再送 $\eta$ 到零、$l$ 到零即得所需结论。

最后以有界预测核 $G$ 测试。若 $q$ 光滑，
$$
     E\left[G\int q\,d\nu_r(f)\right]
             =\langle F_r(f),\delta(q G)\rangle
                    \to\langle \xi(f),\delta(q G)\rangle
             =E[G M_1(q f)].
$$
末步用 $P_t\xi(f)$ 作逼近及[真面磁入口 (1)][entrance]。核稠密识别每条切线上的强极限，由一致 Cauchy 界得到 (1) 的一致性。一般连续 $q$ 用 (2) 作一致逼近，光滑有号 $f$ 分为两枚光滑非负窗之差即可。

## 远端的一阶问题

若 $f\ge0$，有精确的正流关系
$$
       E\int a(y) W^N_f(y) M_y/r
                  =\lambda_r \langle F_r(f),h\rangle\quad(a=1),
             \qquad
        W^N_f(y)= N_r\int f(x)\rho_x(y)D_yv_{r,x}\,d^2x .             \tag{8}
$$
一般以任一有界正高度紧支预测 $u_J$ 作测试时，只要取 $a=D u_J$，右边将 $h$ 换成 $u_J$。故在 $y$ 与 $f$ 的支撑分离时，$\nu_r(f)/r$ 有一次总量上盖。若 $\lambda_r$ 沿列有极限 $\lambda$，则这些测试的 (8) 右边趋于 $\lambda\langle\xi(f),u_J\rangle$。这只刻画散度。按[真面磁入口 (2)][entrance]，实际磁点对应的远端除以 $r$ 后应出现 $2\int f(x) k(x,y) M_1(dx)$。本文 (5) 只有 $r^{1/2-\epsilon}$ 级的二次误差，(1) 的强极限不能用来识别这个一阶量。

[affine]: ../../harnack/rotation/affine.md
[record]: ../../harnack/rotation/record.md
[compare]: ../../harnack/rotation/affine.md
[flux]: ../../harnack/rotation/flux.md
[form]: ../../../20261211-ising-c4-07-radial-comparison/shell/form.md
[entrance]: ../../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[power]: ../../../20261211-ising-c4-07-radial-comparison/exterior/power.md
[major]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/majorant.md
[regular]: ../../../20261211-ising-c4-03-even-channel/regular.md
