# 带面记录的法向传递方程

本页的权同时依赖平面位置和随机面记录。另用 t15j 的[单梯度 (1)](../../20261211-ising-c4-05/energy/rank.md)、[两点核 (1)–(4)](../../20261211-ising-c4-05/energy/kernel.md)、[通量乘积差 (5)](../../20261211-ising-c4-05/energy/block.md)和[分离二阶型 (3)–(5)](../../20261211-ising-c4-05/energy/second.md)。这些是 UTC 2026-12-12 04:27 的本机候选稿。[无随机权对易子](bracket.md)与 t15j 二阶型 (2) 独立得到相同结果，后者的分离乘积公式更强。沿用[共同输入](input.md)的状态。

## 记号

按 t15j 的记号取正高度非负窗磁平均 $H$，$M=M^H$。$b_F(y)$ 是预测 $u_F$ 相对 $u_H$ 的单梯度，$b_H=1$。对面预测的光滑函数 $a=\psi(u_{F_1},\ldots,u_{F_n})$，写

$$
         D_z a=\sum_i \partial_i\psi(u)b_{F_i}(z).
$$

这里只在预测值域的邻域取光滑函数，$a,D_z a$ 在每个固定水平紧集上有确定上盖。由[链式 (1)–(2)](../../20261211-ising-c4-05/energy/chain.md)和[单梯度 (1)](../../20261211-ising-c4-05/energy/rank.md)，

$$
       M_f(a,G)=\int f(z)D_z a\ b_G(z)\,M(dz),
       \qquad E[a L_f u_G]=E M_f(a,G).
$$

同一 $a$ 的两种表示之差有零梯度平方积分，先用 $A$ 的链式公式取整面能量，再用连续版本与 $M$ 满支撑。$k(y,z)>0,c_F(y,z)$ 为[两点核 (1)](../../20261211-ising-c4-05/energy/kernel.md) 的两个随机函数，均对称。具体记 $w_h(y)=\Gamma(A_h^y,H)$，它们是将 $\Gamma(A_h^y,A_l^z),\Gamma_3(A_h^y,A_l^z,F)$ 各除以 $w_h(y)w_l(z)$ 后的极限。记

$$
         d_z b_F(y)=c_F(y,z)-b_F(y)c_H(y,z),\qquad y\ne z.          \tag{1}
$$

此记号来自商的微分。固定 $h$，把 $\Gamma(A_h^y,F)/w_h(y)$ 当作预测量的光滑函数。$w_h$ 在水平紧集有依赖 $h$ 的确定正下界。对商取 $D_z$ 再令 $h\downarrow0$，在分离紧集上一致得到 (1)，由两点核的联合极限。此时尚未证明 (1) 在对角附近平方可积。对 $A u_F$ 记相应相对梯度为 $b_{AF}$，这里和以下的 $AF$ 表一个满足 $u_{AF}=A u_F$ 的正高度有界代表，可用[局部平移 (2)](../../20261211-conformal-locality/local/translation.md) 的平移过渡壳取到。该代表离平面仍有正距。

## 结论

取测试 $a_y$ 为有限个 $f(y) a(\xi)$ 的和，$f$ 光滑紧支，$a$ 如上。则有

$$
 \boxed{\begin{aligned}
 E\int a_y\,[b_{AF}(y)-b_F(y)b_{AH}(y)] M(dy)
   ={}& E\iint (D_z a_y)\, d_z b_F(y)\, M(dy)M(dz)\\
      &+E\iint k(y,z)(a_y-a_z)(b_F(y)-b_F(z))\, M(dy)M(dz).
 \end{aligned}}                                                     \tag{2}
$$

两个积分均绝对可积。右侧是一个对称非负二次型的弱配对。精确地说，以普通测试 $c_y$ 代替 $b_F(y)$，以 $D_z c_y$ 代替 $d_z b_F(y)$，右侧给出记作 $\mathfrak d(a,c)$ 的对称型。此时令 $c=a$ 得到两项平方之和。对 $b_F$ 本身的取值需额外论证，不能直接把 $a_y$ 换成 $b_F(y)$。

## 分离权的带记录二阶式

先取 $f,q$ 光滑紧支、互隔正距。对 $a$ 不依赖 $y$ 定义

$$
  Y_{f,q}^a(G,F)=E[(a L_f u_G-M_f(a,G))L_q u_F] .
$$

则

$$
 \begin{aligned}
 Y_{f,q}^a(G,F)= E\iint f(y)q(z)\big[
   &a\,c_G(y,z)c_F(y,z) + (D_z a)b_G(y)c_F(y,z)\\
   &-2a\, k(y,z)b_G(y)b_F(z)
                    \big]\,M(dy)M(dz).                             \tag{3}
 \end{aligned}
$$

核算带权后的变化。按 t15j [二阶型 (3)](../../20261211-ising-c4-05/energy/second.md)，先将 $L_q u_F$ 替换成 $-\Gamma(T_q(t),F)$，再以链式法则在 $f$ 上分部。$a$ 上的导数与减去的 $M_f(a,G)$ 恰好抵消。与该稿 (4) 对应的式子为

$$
    Y_{f,q}^a(G,F)=\lim_{h\downarrow0}
          d(h)\int f(y) E[a\,\Gamma(B,G) P_q(F,B)]\,dy,
          \qquad B=A_h^y ,
$$

其中 $P_q(F,B)=L_q u_{FB}-u_F L_q u_B-u_B L_q u_F$。换元误差按[通量乘积差 (5)](../../20261211-ising-c4-05/energy/block.md) 与 $\|\Gamma(B,G)\|_2\lesssim h^{3/2}$ 控制，$a$ 仅以确定上界出现。固定 $h$ 再把 $P_q$ 的三项分别分部，得

$$
      E\int q(z)\big[
       D_z(a\Gamma(B,G))D_z\Gamma(B,F)
                -2a\,\Gamma(B,G)b_B(z)b_F(z)\big] M(dz).
$$

取两点核极限，$D_z a$ 依赖 $z$ 的版本连续且在支撑内一致有界。按[随机测度 (1)、(5)](../../20261211-ising-c4-05/energy/measure.md) 的局部弱收敛及一致高矩传递，即为 (3)。

## 消去对称的高阶项

在 (3) 中以 $Y_{f,q}^a(H,F)-Y_{f,q}^a(F,H)$ 相减，$c_H c_F$ 消失。剩余为

$$
 \begin{aligned}
   E\iint f(y)q(z)(D_z a) d_z b_F(y)\, M(dy)M(dz)
    +E\iint [f(y)q(z)-f(z)q(y)]a\,
                    k(y,z)(b_F(y)-b_F(z))\, M(dy)M(dz).             \tag{4}
 \end{aligned}
$$

第二项已对调 $y,z$ 平均。它在两权相交时仍绝对可积，由 $b_F$ 的 Hölder 界，以及 $E[k M M]\lesssim |y-z|^{-3}\,dy\,dz$。第一项在固定紧集内的近对角带 $r<|y-z|\le2r$ 也有绝对值上盖。由 $|c_F|^2+|c_H|^2\lesssim k$、[单片质量 (9)](../../20261211-ising-c4-05/energy/measure.md) 和 Cauchy，

$$
    E\iint_{r<|y-z|\le2r}|d_z b_F(y)| M(dy)M(dz)
               \lesssim (r^{-1})^{1/2}(r^{2p-1})^{1/2}=r^{p-1}.
$$

这里 $p>1$ 为严格壁臂指数。第二个因子使用 $O(r^{-2})$ 个片的加大盒质量平方和。所以第一项也可按环绝对求和。

对左侧近片用[无权对易子末节](bracket.md)同一对称分割。$a$ 有界，首项只需原格的反对称消去在**绝对值后**成立，也可直接用 t15j [通量块估计 (2)](../../20261211-ising-c4-05/energy/block.md) 对离两权中心都为 $O(r)$ 的同一点作相对梯度替换。得第二阶乘积反对称差的一次上界 $C r^{1+\delta}$，再对称化权多得 $r$。含 $M_f(a,G)$ 的近片项不需消去，由 $\|M(B_{C r})\|_2\lesssim r^{p+1/2}$ 和 $\|L_q u_F\|_2\lesssim r^{1/2}$，每对至多 $C r^{p+1}$。$O(r^{-2})$ 对的总误差趋零。这就把 (4) 的等式传到任意两枚光滑紧支权。

## 送第二枚权到一

取 $q=q_R$ 为频度 $R^{-1}$ 的圆盘截断，$R\to\infty$。左侧由 t13t 的[通量尾界](../../20261211-conformal-locality/choice/comparison/flux.md)传到 $L_1=A$，再用链式法则给出

$$
       Y_{f,1}^a(H,F)= E[a M_f(H,AF)] .
$$

另一项同理。右侧 (4) 在 $y$ 有界、$|z|\asymp R\gg1$ 时，其第一项的绝对积分上盖为 $O(R^{-4})$，第二项脱去反对称化写回 $2f(y)q(z)$ 后有相同上盖。下面核对两种尾部上盖。

$D_z a$ 是有限个 $b_I(z)$ 乘有界系数的和，$I$ 有固定正高度。以两个小端磁窗 $P_h,Q_l$ 乘回标定，所需三因子为

$$
  \Gamma(P_h,G)\Gamma(Q_l,I)\Gamma_3(P_h,Q_l,F),\quad
  \Gamma(P_h,G)\Gamma(Q_l,I)\Gamma(P_h,Q_l),
$$

其中 $G,I,F$ 各为固定正高度读数，允许为 $H$。取 $y$ 处固定小半盒和 $z$ 处半宽 $cR$ 的半盒，两处的预测振幅分别记为 $U,V$。再以原点为中心，取包含全部固定读数的半宽 $L$ 及半宽 $cR$ 的两个半盒，$L$ 固定且充分大。由[相对振幅](../../20261211-ising-c4-05/oscillation.md)，有一份 $W\lesssim b_0(CL,c'R)$ 满足

$$
 \begin{gathered}
 |\Gamma(P_h,G)|\le C U,\qquad
 |\Gamma(Q_l,I)|\le C V W ,\\
 |\Gamma_3(P_h,Q_l,F)|+|\Gamma(P_h,Q_l)|\le C U V W .
 \end{gathered}
$$

对第三项先投影两个小端并减均值，$P_h$ 一端的新读数与 $F$ 的乘积仍在半宽 $L$ 内，$Q_l$ 一端在大半盒外。对第二项同理。$U,V$ 可分别取各自内区的局部振幅。$W$ 可取同时不读这两个局部区域的可比上盖，即中间两张侧顶壁间对正参考磁点预测的振幅。具体先取外点为高度 $c'R$ 的清洁磁点，使用其侧顶振幅的[两段比较 (7)–(9)](../../20261211-ising-c4-05/second.md)，再将底面在距原点 $R/4$ 外固定。后一步由[固定倍率与外壁变化](../../20261211-ising-c4-05/evolution/distortion.md)及半盒振幅夹逼得到可比，或先使用只读半宽 $R/4$ 以内底面的近端振幅，再在半宽 $L$ 的小固定倍内填图样。两个单独的局部替身都与原振幅逐图样可比，因此同时改变两处也只付固定倍。遂可按相对混合先剥两个近端，再计中间段。由 $E U^2\lesssim h^3$、$E V^2\lesssim (l/R)^3$、$E W^2\lesssim R^{-3}$，两类乘积乘 $d(h)d(l)$ 后的期望至多 $C R^{-6}$，环上积分即得所列尾界。原格先完成这些比较，固定几何传到切线，无需逐图样通过 $U,V,W$。

因此令 $R\to\infty$ 后 (4) 右边得到 (2)。全程只用不碰对角的测试作两枚小窗的联合极限，再对二幂环求和。

## 范围

带记录的 (2) 是对单条实际切线的恒等式。此处只在测试端证明了完整的非负型。若要把 $a_y$ 换成相对响应 $b_F(y)$ 或其非线性函数来求熵耗散，还要处理对角附近的能量和逼近误差。
