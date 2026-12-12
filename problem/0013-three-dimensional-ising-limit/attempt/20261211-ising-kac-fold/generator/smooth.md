# 标记半群对分离二次位置权的平滑

**条件定理。** 记号见[标记势 (1)–(5)](potential.md)。采用本端[联合入域](../mirror/domain.md)、[标记型的换参考](../mirror/band.md)、07 [正闭型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[传递](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)，03 [标记正则 (1)–(5)](../../20261211-ising-c4-03-even-channel/regular.md)、[片质量 (1)–(3)](../../20261211-ising-c4-03-even-channel/mass.md)、[点标记 (1)–(9)](../../20261211-ising-c4-03-even-channel/mark.md)、[乘积 (3)–(4)](../../20261211-ising-c4-03-even-channel/product.md)，t13s [片迹条件密度](../../20261211-tangent-uniqueness/fk/subplane.md)。所用输入保持候选状态。

标记半群 $S_h=e^{-hK}$，$K$ 的非负闭型记为 $\mathfrak h$，标记空间为 $\mathscr E=L^2(\pi M)$。$K$ 在本页不是磁二点。对任意实光滑紧支面窗 $f$、任意 $0<h\le d$，有
$$
 \boxed{\qquad
      \|S_h R_d(f)\|_{\mathscr E}
          +\|\mathbf1_{[0,1/h]}(K)R_d(f)\|_{\mathscr E}
                   \le C \sqrt h\,g(h)\|f\|_{L^1(d^2x)} .
 \qquad}                                                           \tag{1}
$$
常数只用固定环形权的上盖和几何以及前提中的一致常数。这里的 $L^1$ 不要求窗宽与 $h$ 有可比下盖。关键是对一次标记的孔外鞅用物理位移给出的条件方差，不在给定一枚精确位置的标记后另作谱隙假设。

## 一枚孔的条件方差

给定中心 $x$ 及半宽 $s$ 的开方片，令 $\mathcal F_s^x$ 表片外平面记录。任意 $J\in\operatorname{Dom}D$ 满足
$$
 \boxed{\quad
     E\operatorname{Var}(J\mid\mathcal F_s^x)\le C s\|D J\|^2 .
 \quad}                                                            \tag{2}
$$
确实给出片外记录后，片内记录与距离 $s$ 的另一张整面之间的条件联合律，相对于两份条件边际的乘积有固定正常数下界。这是片迹条件密度比较。平移面可由距原面至少 $s/2$ 的开域内部磨光，先取有界部分再穷尽。因此给定片外记录后 $J(\xi_0)-J(\xi_s)$ 的二次矩至少是 $J(\xi_0)$ 的条件方差乘该常数。先对有界读数使用再截断。另一方面
$$
       E|J(\xi_0)-J(\xi_s)|^2
            =2\langle J,(I-P_s)J\rangle\le 2s\|D J\|^2 .
$$
这只用全空间梯度能量。右边还没有限定到孔内。

## 二次标记总质量的矩

固定本页的单位参考 $H=A_1^0$。有
$$
                        \|M(P)\|_{L^n(\pi)}\le C_n,\qquad
                         1\le n<\infty ,                           \tag{3}
$$
$P$ 表整张平面。此结论还可直接用 05 [方片稿 (3) 至 (4) 之间](../../20261211-ising-c4-05/evolution/cell.md)，其远端上盖更强。另说明一种远处的求和。若只在每枚单位格使用统一高矩，并将总和的一次远尾界插值，格数可能吃掉高阶范数的衰减。这里直接在远环的尺度上换参考。

取 $L\ge C$ 与 $L\le|y|\le2L$，换成高度 $L/2$ 的 $H'=A_L^0$。有 $|b_H^{H'}(y)|\le C$。在原格，用 $y$ 上方宽 $l\ll L$ 的正窗对这两枚参考取条件协方差。把小端在以 $y$ 为中心半宽 $cL$ 的半盒侧顶壁上作预测，振幅记为 $U$。对 $H$ 的协方差至多 $C U$，因 $H$ 在半盒外可取有界清洁壳替身。对 $H'$ 的协方差至少 $c' U$，用 03 点标记 (5) 的分段及固定倍率清洁 Harnack，将高度为 $L/2$ 的参考在该高度水平移动 $O(L)$。换尺度后常数一致。传格极限再送 $l\downarrow0$，得所需比值。于是 $M^H\le C^2 M^{H'}$ 在该环成立。按 05 [相对梯度 (3)](../../20261211-ising-c4-05/energy/rank.md)，$M^{H'}$ 在该环的总质量等于 $L^{-1}$ 乘新单位下单位环的标记质量，后者由 03 片质量界有全部一致固定阶矩。对 $L$ 求二幂和，加有界片，得 (3)。

## 一次标记配对的标量测试

以下在单位尺度工作。令 $x$ 在原点一个充分小的固定邻域，$E$ 为包含 $1\le |x-y|\le4$ 全部可能位置 $y$ 的一个固定紧环，离所有这些 $x$ 有统一正距。写 $B=M(E)$，$M=M^H$。对联合测试代数中的实函数 $a(y,\xi)$ 取
$$
 \begin{aligned}
    U_a(\xi)&=(1+B)^{-1/2}\int_E |a(y,\xi)|M(dy),\\
    U_{a,s}(\xi)&=(1+B)^{-1/2}\int_E
                     (|a(y,\xi)|\wedge T_s)M(dy),\quad
        T_s=s^{-4}\|a\|_{\mathscr E},\qquad 0<s\le1.
 \end{aligned}
$$
显然 $\|U_a\|_{L^2(\pi)}\le\|a\|_{\mathscr E}$。对任意固定 $0<\epsilon<1-\beta$ 有
$$
 \boxed{\quad
       U_{a,s}\in\operatorname{Dom}D,\qquad
       \|D U_{a,s}\|\le C_\epsilon
                     \big(\mathfrak h(a,a)^{1/2}
                                   +s^{-\epsilon}\|a\|_{\mathscr E}\big).
 \quad}                                                            \tag{4}
$$
注意小幂**只乘零阶项**。先按 $\|a\|_{\mathscr E}=1$ 说明，零向量情形直接成立。

记 $b(y)=|a(y)|\wedge s^{-4}$。用 03 标记正则 (1) 对 $M=M^{H,H}$ 求导，再用商法则。所得三项在给定 $\xi$ 后的上盖为
$$
 \begin{aligned}
     |D_z U_{a,s}|\ \le\
     &\left(\int_E |D_z a(y)|^2 M(dy)\right)^{1/2}
        +2\int_E b(y)|c_H(y,z)|M(dy) \\
     &\qquad +\tfrac12 \left(\int_E b(y)^2 M(dy)\right)^{1/2}|D_z B| .
 \end{aligned}                                                     \tag{5}
$$
严谨地，先对压缩函数取光滑逼近，导数绝对值至多一，零处取零。联合代数元为有限个位置模板乘光滑预测函数之和，可对 $y$ 在固定紧片作有限分割逼近。压缩后每片是固定光滑预测函数，导数含 $D_z a$，原先各位置模板光滑，预测及其梯度有确定的全局上盖。03 标记正则给每片质量的导数以及乘绝对值后可积的总上盖。因此光滑压缩的公式可从分片极限得到。也可在撤去压缩函数的光滑逼近时只用型范数有界及弱闭性取得 (4)。第一项的系数一来自 $B/(1+B)\le1$。其平方积分由联合闭型的记录部分控制，势项有界，故第一项只花 $C(1+\mathfrak h(a,a))$。

写 $C(y,z)=|c_H(y,z)|$，$C_E(z)=\int_E C(y,z) M(dy)$，$C_P(y)=\int_P C(y,z) M(dz)$。由 03 标记正则 (3)–(5) 的绝对值上盖，$C_E(z)$ 在 $\pi M(dz)$ 下有全部固定阶矩。$C_P(y)$ 在 $\pi M(dy)$ 限于 $y\in E$ 时也如此，因两点核对称，远处 $C(y,z)\le C_E'$ 为确定常数，另用 (3)。于是随机行和
$$
             R(y)=\int_P C(y,z) C_E(z) M(dz)
$$
在该限制下有全部固定阶矩。确实对 $p\ge1$，其 $p$ 次积分至多
$$
       E\iint_{E\times P} C_P(y)^{p-1} C_E(z)^p
                                      C(y,z) M(dy)M(dz).
$$
按最后的正测度用 Cauchy，两边分别只用 $C_P^{2p-1}$ 和 $C_E^{2p+1}$ 的积分。对 (5) 第二项用核权的 Cauchy，平方积分至多 $4 E\int_E b(y)^2 R(y)M(dy)$。第三项也有这一形式，把 $R$ 换成 $\int |D_z B|^2 M(dz)$ 乘常数。此量的相应高矩由 $|D_z B|\le2 C_E(z)$、(3) 及 Hölder 得到。因 $\|b\|_{\mathscr E}\le1,\ |b|\le s^{-4}$，两项平方积分都至多 $C_p s^{-8/p}$。取 $p$ 足够大即得 (4)。

## 穿孔鞅

固定 $s_0>0$ 充分小。对 $x$ 在上述小邻域，用 03 点标记的移动参考密度
$$
        W_l(x)=\frac{\Gamma_\xi(A_l^x,H_x^1)}
                          {E\Gamma_\xi(A_l^x,H_x^1)}
$$
作为一次标记的有限宽度近似。取 $0<h\le s_0$，先令 $l\ll h$。有一个 $\mathcal F_{s_0}^x$ 可测的非负函数 $U$，其全部固定阶矩一致有界，且
$$
           \sqrt{1+B}\le C U .
$$
确实 $B$ 可上盖为 03 的移动参考二次标记在 $E$ 的总质量乘常数，因为两参考在固定片上可比。该移动量可再上盖为它在 $\mathcal F_{s_0}^x$ 下的条件均值乘二，由乘积稿 (4) 对有限宽度密度积分，取 $s_0$ 充分小后传极限。将此条件均值加一开方即可。

取 $\mathsf W_s=E[W_l(x)\mid\mathcal F_s^x]$，对 $C_* l\le s\le s_0$ 有
$$
       \|\mathsf W_s U\|_{L^2(\pi)}\le C\sqrt s\,g(s),\qquad
                          \|\mathsf W_s\|_\infty\le C s^{-\beta}.    \tag{6}
$$
由点标记稿 (7)，$\mathsf W_s\le C W_s(x)$。又
$$
         W_s(x)^2\asymp s g(s)^2 W_{2,s}(x)
$$
由一、二阶标定，而二次密度给定 $\mathcal F_{s_0}^x$ 的均值有确定上盖，对 $s\ll s_0$ 用同一 (7)，可比尺度用原上确界。这样得到第一式。第二式用点标记稿 (6)、(9)。在最细档 $s\asymp l$ 可将 $\mathsf W_s$ 换为 $W_l(x)$，两界同样成立。

目标配对取绝对值后，由 $k$ 的远距上盖，只须控制
$$
            E\left[W_l(x)\int_E |a(y)| M(dy)\right]
                                 \le C E[W_l(x) U U_a] .
$$
按 $h,h/2,\ldots$ 将 $W_l$ 展开成 $\mathsf W_h$ 及相邻差，最后一项从 $s\in[C_* l,2C_* l)$ 直接到 $W_l$。初项至多 $C\sqrt h\,g(h)\|a\|_{\mathscr E}$。以下只需 $\|a\|_{\mathscr E}=1$。每一枚差 $\Delta_s$ 条件于 $\mathcal F_s^x$ 的均值为零，且满足 (6) 的两条上盖，终档允许固定倍。因 $U$ 为孔外函数，
$$
    |E[\Delta_s U U_{a,s}]|
       \le C\sqrt s\, g(s)\|U_{a,s}-E[U_{a,s}\mid\mathcal F_s^x]\|_2
       \le C_\epsilon s g(s)
                    \big(\mathfrak h(a,a)^{1/2}+s^{-\epsilon}\big).
$$
用了 (2)、(4)。截断的代价为
$$
     E[|\Delta_s|U(U_a-U_{a,s})]
       \le C s^{-\beta} E\int_E U |a(y)|\mathbf1_{\{|a(y)|>s^{-4}\}}M(dy)
       \le C s^{2-\beta}.
$$
最后一步按 $\pi M$ 用 $U$ 的四次矩、$a$ 的二次矩及该事件质量至多 $s^8$。对 $s\le h$ 求和，取 $\epsilon<\min(1-\beta,1/2)$。由滑动幂，所有费用合计至多
$$
                 C\sqrt h\,g(h)\big(1+\sqrt h\,\mathfrak h(a,a)^{1/2}\big).
$$
$h\in[s_0,1]$ 用 $s_0$ 的结果即可。

## 换回单位

对固定光滑紧支 $f$ 先在上述小邻域内，用 $|f(x)|$ 积分并送 $l\downarrow0$。标记收敛采用[标记势 (1)](potential.md)的分离测试论证，初始 $a$ 有界，$k$ 只取上盖。半宽固定小片的平移给同一估计，换参考可用[本端标记型的酉识别](../mirror/band.md)，将 $f$ 按片分开只需一次范数和。由型稠密性，得到对全部联合型域测试的估计。用[远端稿 (2)](far.md)和标记型换元，原 $R_d(f)$ 对应于新单位下的 $\sqrt d\,g(d) R_1(d^2 f(d\,\cdot))$，时间 $h$ 变成 $h/d$。故
$$
 \boxed{\quad
     |\langle R_d(f),a\rangle|
           \le C\sqrt h\,g(h)\|f\|_{L^1(d^2x)}
                    \big(\|a\|_{\mathscr E}
                           +\sqrt h\,\mathfrak h(a,a)^{1/2}\big),
                         \quad 0<h\le d.
 \quad}                                                            \tag{7}
$$
取 $a=S_h b$ 或相应谱投影作用于 $b$，用谱演算，便得 (1)。
