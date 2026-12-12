# 两动量可按任意不同速度趋于无穷

本端 ising-c4-07，Lacia。取伸缩不变概率。用 [06 角窗与低质量](../../20261211-c4-06-exterior-response/packet/band.md)、[总动量小的延拓](../../20261211-c4-06-exterior-response/packet/continue.md)、[异号零点上盖](../../20261211-c4-06-exterior-response/light/exponential.md)、[本端同号零点 (3)](../chart/same.md) 和[完整换轴](../global/vector.md)的候选条件。这里不需要假设快动量的比值有固定上盖。只取异号结论时不使用同号零点。

## 结论

记 $g\in C_c^\infty(E)$，$E=\mathbb R^\times$，
$$
 W_{p,r}(g)=r^2G(e^{ipx}g)Z_r,\quad
     A=2J/M^2,\quad T_v=2J/(v^2+M^2),\quad
       m=\min(|p|,|r|),\quad d=\max(|p|,|r|).
$$
令 $U$ 是测试支撑的任意开邻域，$N>0$。则存在 $C_{g,U,N}$ 和 $a_{g,U,N}>0$，使 $m$ 足够大时有
$$
 \boxed{\quad
   \|\mathbf1_{\{A\notin U\}\,\cup\,
             \{M\le |pr|/(a_{g,U,N}\log m)\}}W_{p,r}(g)\|
                       \le C_{g,U,N}m^{-N}.
        \quad}                                                      \tag{1}
$$
因此任取 $|r|\to\infty$、$\max(|p|,|q|)\to\infty$，有
$$
 \boxed{\quad
   \langle W_{p,r}(g),W_{q,r}(h)\rangle
      =d_2\int e^{i(q-p)x}\bar g(x)h(x)\frac{dx}{x^6}+o(1),
        \qquad d_2=\theta(\{1\}).
       \quad}                                                       \tag{2}
$$
此处对任意两符号合用时取同号与异号两份零点。尤其允许一枚调制参数始终为零，另一枚任意缓慢趋于无穷。与[同点密度 (2)](modulation.md)相比撤掉了固定幂门槛。

## 不对称的角窗

若 $d\le4m$，(1) 已由 06 总动量延拓及同号版给出。以下 $d>4m$，$v=p+r$ 满足 $|v|\asymp d$。先证对任意 $N$，
$$
           \|\mathbf1_{T_v\notin U} W_{p,r}(g)\|
                        \le C_{g,U,N}m^{-N}.                       \tag{3}
$$
写 $g(x)=\int\varphi(h)e^{ihx}dh$，置 $q=p+h$。由完整换轴，
$$
 W_{p,r}(g)=-\int\varphi(h)\left(
      \mathscr R(v+h)q^2(N_r-\nu(r)v_q)
                       +q^2r^2\mathcal E(q,r)\right)dh .
$$
$N_r=\nu(r)Z$，而 $v_q$ 表质量波。分离 $N_r$ 是为避免在 $|r|$ 远大于 $|p|$ 时将 $\sqrt{|r|}$ 乘到仅在 $|p|$ 迅降的误差上。

对任意非负整数 $a$，由 [06 角窗 (6)](../../20261211-c4-06-exterior-response/packet/band.md#角窗) 的换元，
$$
  \left\|\mathbf1_{T_v\notin U}
        \int \varphi(h)h^a\mathscr R(v+h)\,dh\right\|_{\rm op}
                                  \le C_{a,g,U,N}d^{-N}.             \tag{4}
$$
该证明只用 $|v|\asymp d$。先限 $|h|\le d^{1/4}$，其余用酉界，随后改变相位参数作 Taylor 展开，每项在 $U$ 外均由 $g$ 及其导数的支撑消去。故 $q^2N_r$ 项可在全积分中使用 (4)，只付 $O(d^{5/2})$。$q^2\nu(r)v_q$ 的第 $k$ 阶 $q$ 导数至多 $C_k |q|^{5/2-k}$，因 $\|\nu(r)\|\le2$ 和显式质量波。它在 $|h|\le |p|/2$ 对 $h$ 作任意阶 Taylor 展开，积分余项为 $O_k(|p|^{5/2-k})$。所截大端按原项及 Taylor 多项式的多项式上盖任意迅降，系数部分再用 (4)。这一步不涉及比值。

为明确接触项，正行除去常数后的两项为
$$
    q^2\frac{r^2}{(v+h+z)^2}
                 \left(\frac{q}{q-z}-\frac{r}{r+z}\right),\qquad z=iM.
$$
负行反号。若 $|h|\ge d/4$，可用原、换轴两向量的普通范数差为接触项上盖，至多 $C(1+d+|h|)^{5/2}$，因 $|v|\ge 3d/4$ 的小分母问题由向量式避开。对 $|h|\le d/4$，分母 $|v+h+z|\gtrsim d+M$。含 $r/(r+z)$ 项可在整个这段对 $h$ 作 $k$ 阶 Taylor 逼近，$k$ 阶导数的质量二次范数至多 $C_k d^{5/2-k}$。含 $q/(q-z)$ 项先只在 $|h|\le |p|/2$ 展开，此范围内 $|v+h|\gtrsim d$。该有理因子及各 $q$ 导数的质量二次范数至多 $C_k |p|^{1/2-k}$，故整项第 $k$ 阶导数范数至多 $C_k|p|^{5/2-k}$。在余下 $|p|/2<|h|\le d/4$ 若非空，该项范数至多 $C|q|^{5/2}$。各 Taylor 多项式补回全轴，因 $\varphi$ 的全部矩为零而消失。以上可分别取足够高阶，证 (3)。

## 用较小的一枚动量定指数

可缩小 $U$ 到有界离零的邻域。写 $L=a\log m$，$a$ 为待定正常数。在 $T_v\in U$ 且 $M\le dm/L$ 时，
$$
       |j|\gtrsim_g (d^2+M^2)/M,\qquad
       \frac{|j|-4}{1+(M/d)^2}\gtrsim_g \frac{d^2}M
                                    \ge \frac{dL}m .                \tag{5}
$$
若 $|r|=d$，在 $|h|\le m/2$ 用换轴后的 $q^2\nu(r)Z_q$。其离开真实两行的投影与原侧范数相同，此处先将 $T_v\in U$ 放宽成 $|T_v|\ge c_g$ ，所得谱集关于 $j$ 反号不变。按[两符号指数上盖 (3)](../chart/same.md#两符号的一致指数尾)，先以 $d$ 为单位，$s=|q|/d\asymp m/d$，阈值为 $c dL/m$。故投影范数至多
$$
           C m^2\sqrt d\,(dL/m)^{-1/2}\exp(-c'L)
                         \le C m^{5/2} e^{-c'L}.                    \tag{6}
$$
关键是 $\sqrt d$ 已被抵消。若 $|p|=d$，改在原侧以 $|q|\asymp d$ 为单位对 $r^2\nu(q)Z_r$ 直接使用同一估计，仍有 (6)。在 $|h|>m/2$ 的尾部，两种情形须不同处理。

* 若 $|p|=d$，普通范数直接用 $r^2(\|N_q\|+2\|v_r\|)$ 会付出 $\sqrt d$。因此将应用 (6) 的范围放大到 $|h|\le d/4$，该段中 $|q|\asymp d$，其余用 $\varphi$ 的迅降吸收全部 $d$ 幂。
* 若 $|r|=d$，在原来的积分中把 $|h|>m/2$ 且 $|q|\le d$ 的换轴项按同一阈值估计。即使 $q$ 接近零，去掉指数因子仍有 $C |q|^2\sqrt{m/L}$，故 $\varphi$ 的尾上盖足够。$|q|>d$ 则 $|h|\ge3d/4$，用普通的多项式界。接触项在 (5) 的投影下严格为零。

取 $a$ 足够大即得 (1) 的质量结论。最后在 $M\ge dm/L$ 有 $A=T_v(1+v^2/M^2)$，倍率是 $1+O((L/m)^2)$。先用略小的角邻域即得 (1) 全式。

## 去掉慢调制的门槛

若 $|p|,|q|$ 同时趋于无穷，(1) 使支撑分离的 $g,h$ 对应内积趋零。按 [06 同点稿 (3)](../../20261211-c4-06-exterior-response/packet/diagonal.md#不平均的同点极限)，对光滑测试先去掉固定的对角邻域，其余紧集按有限个支撑分离的张量一致逼近。测度一致局部有界，严格近点的质量由[原子标记 (3)](mark.md#同点与近点)在缩小邻域后消失。剩余的精确对角使用[同点密度 (5)](modulation.md#局部一致密度)，得到 (2)。

若 $|p|\to\infty$ 而 $q$ 有界，由 (1) 对每个固定 $K$，
$\|\mathbf1_{M\le K|r|}W_{p,r}(g)\|\to0$，因 $|p|/\log m\to\infty$。另一方面由 [06 图上盖](../../20261211-c4-06-exterior-response/packet/band.md#图范数)，直接对有界调制 $e^{iqx}h$ 用调和能量和单次位置尾，
$$
     \|W_{q,r}(h)\|+|r|^{-1}\|M W_{q,r}(h)\|\le C_h(1+|q|).
$$
故另一侧在 $M>K|r|$ 的范数至多 $C/K$。第一侧普通范数由非负大窗支配一致有界。送 $K\to\infty$ 给内积趋零，右侧 Fourier 积分也趋零。交换两个参数同样，按子列即覆盖全部情形。

**限制。** (1) 的误差相对于较慢的动量为任意逆幂。尚未去掉质量端的对数，亦未声称此份上盖自动控制全部质量加权。
