# 真实梯度沿平行切面的凸序

**ising-05，条件证明。** 用[普通热浴的时间标定 (1)–(7)](heat-speed.md)及其输入，[真面能量 (1)–(2)](../energy/measure.md)、[平方标定 (1)–(8)](../energy/square.md)、[单梯度 (1)](../energy/rank.md)、03 [靠近底面的两端读数 (1)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)，以及 t13s [格面预测强收敛](../../20261211-tangent-uniqueness/fk/sharp.md)。与 07 [穿片熵 (1)](../../20261211-ising-c4-07-radial-comparison/shell/entropy.md)比较，此处不给梯度加联合闭型入域条件。先得凸序，末节说明耗散界。

## 结论

固定一条实际磁切线，$D$ 在格上表半差，在真面表 $D u_J=b_J$，$\mu(d\xi,dy)=\pi_X(d\xi)M_\xi(dy)$。取固定正高度的两枚正磁平均 $U,W$，任意有界正高度紧支读数 $F$，$T_0>0$。下标表示正高度平移，记
$$
 \begin{gathered}
        u_t=b_{U_{T_0-t}},\quad v_t=b_{F_{T_0-t}},\quad
        w_t=b_{W_t},\quad r_t=v_t/u_t,\quad 0\le t\le T_0,\\
            I_\Phi(t)=\int w_t u_t\Phi(r_t)\,d\mu .
 \end{gathered}
$$
$u_t,w_t$ 有统一正上下界，$v_t$ 有统一绝对上盖，见 07 [全局比较](../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)。对任意在比值所在紧区间邻域有限的凸函数，
$$
      \boxed{\qquad I_\Phi(t_2)\ge I_\Phi(t_1)
                  \qquad(0\le t_1\le t_2\le T_0).\qquad}             \tag{1}
$$
特别线性或常值时取等。此处的上、下两端不随移动平面变化。下文若使用凸函数的切线，只在紧区间取，并可先将函数沿两端任一支撑线向外线性延伸。

## 普通热浴梯度的近似

用[时间标定稿](heat-speed.md)的 $L,S_s,c$。对仅读半宽 $O(R)$ 面片的有界 $f$，写 $x^R(t)=D T^{\lfloor tR\rfloor}f$，$z^R(t)=D e^{-ctR L/2} f$。对正时间紧段 $J$，
$$
   \lim_{s\to\infty}\limsup_R\sup_{t\in J}
          \sqrt R\,\|z^R(t)-S_s x^R(t)\|_{\mathscr E}=0 .            \tag{2}
$$
误差在 $\|f\|_\infty\le 1$ 下统一。先把 $f$ 换成 $g=T^{\lceil\delta R\rceil}f$。用时间标定稿 (7)，在稍大正紧段上先得按 $t$ 积分的平方结论。其中物理端为 $S_s D e^{-tRB/2}g$，$B=I-T^2$。将指数改为 $T^{\lfloor tR\rfloor}$ 在 $\sqrt R\,D$ 范数下误差 $o(1)$。确实由[层比较 (1)](../layer.md)，$\|DTh\|\le C\|h\|_2$。令 $\lambda\in[0,1]$ 为 $T$ 的谱参数，$e^{-tR(1-\lambda^2)/2}/\lambda$ 在零端可失控，故先扣常数谱函数 $e^{-tR/2}$。扣后在 $[0,1/2]$ 除以 $\lambda$ 仍指数小，在 $[1/2,1]$ 差除以 $\lambda$ 为 $O_J(1/R)$。所扣项直接用 $\|Dg\|\le C_\delta/\sqrt R$。

热浴端的 $e^{-sL}g$ 可换回 $g$，因固定 $s$ 的二次差为 $O_\delta(\sqrt{s/R})$，且 $\sqrt R\,D e^{-ctRL/2}$ 一致有界。两条梯度路径在 $\sqrt R$ 范数下有统一连续模，热浴端由谱微分，物理端由 $\|DT h\|^2\le C\langle h,B h\rangle$ 给 $C_J(|t-t'|+1/R)$ 的范数差上盖。故积分结论给一致结论。最后对热浴端用时间标定稿末节去初端的算子界，留一半时间给 $\sqrt R\,D$。物理端用连续模。令 $\delta\downarrow0$ 证 (2)。

## 有限组响应的非线性标定

取实际切线的逼近列，每单位有 $R$ 格。$J_1,\ldots,J_n$ 为固定正高度的有界连续紧支柱读数或非负光滑磁平均，$J_{\alpha,R}$ 为相应原格读数，令 $x_i^\alpha=D_iE[J_{\alpha,R}\mid\eta]$。正磁平均可按有限个清洁小盒分别换成一致有界的外壁预测，保持底面预测和所有更低近端的配对。允许各读数按趋于给定实数的格上法向距离移动。设 $\Psi$ 是实向量上的连续函数，正二次齐次，满足
$$
             |\Psi(b)-\Psi(d)|\le C(|b|+|d|)|b-d|.
$$
对任何连续的原格记录函数 $\theta$，有
$$
 \boxed{\quad
       \frac c2 R\sum_i E_\pi\!\left[
                       a_i\theta(\tau_i\eta)\Psi(x_i)\right]
          \longrightarrow
       \frac{E_\rho[a_0\theta]}{\|P1\|_{\mathscr U}^2}
               \int \Psi\!\left((b_{J_\alpha}(y))_\alpha\right)d\mu .
      \quad}                                                        \tag{3}
$$
此处 $P$ 为[根空间稿 (1)](heat-root.md)的不动方向投影，$\rho=\rho_{2,0}$。若 $\theta$ 读原点，取原点条件平均即同义。

证明时先设水平 $y=i/R$ 在任意固定紧集。记 $A_r^y$ 为[平方稿](../energy/square.md)的近端正磁窗，取 $H_y=A_1^y$，同名符号也用于原格。按统一尺度 $L\asymp R$ 的原格参考轴站 $X_L$，$L/R$ 小于所有远读数最低高度的充分小固定倍。以 $0<r\ll1$ 为固定宏观数，比较两种根
$$
       G_i(Z)=D_iE[Z\mid\eta],\qquad
       C_i(Z)=\Gamma_\eta(A_r^y,Z).
$$
在原格上有
$$
 \begin{aligned}
 E_\pi[a_i\theta\,\Psi(G_i(J))]
      &=
       E_\rho[a_0\theta]\,
       E_\pi[G_i(H_y)^2]\,
       \frac{E_\pi\Psi(C_i(J))}{E_\pi[C_i(H_y)^2]}
                +O_\theta(R^{-3} r^\epsilon)+o_{r,\theta}(R^{-3}).
 \end{aligned}                                                       \tag{4}
$$
其中 $\theta$ 左侧按 $i$ 平移。详述相对误差。先取 $\theta$ 局部。由 03 [有序差 (4)–(5)](../../20261211-ising-c4-03-even-channel/annealed.md)，所有 $Z=J_\alpha,H_y$ 有共同一组有界比值 $N_Z=\Gamma_\eta(X_{\lfloor rR\rfloor},Z)/\Gamma_\eta(X_{\lfloor rR\rfloor},X_L)$。分别有
$$
       G_i(Z)=G_i(X_L)[N_Z+O(r^\epsilon)],\qquad
       C_i(Z)=C_i(X_L)[N_Z+O(r^\epsilon)] .
$$
前式用第一层根自旋与有序误差作 FKG 配对，再乘正单站系数。这里利用误差**相对本根**，避免把第一层根当成高度 $rR$ 的普通有号内端。$N_{H_y}$ 逐面在正上下界内，固定倍清洁 Harnack 即可。

说明更换平均概率。$N_Z$ 由同稿 (6) 在半径 $s=\lfloor R r^\tau\rfloor$ 处的较高轴根代替，误差 $O(r^\epsilon)$，再由 (7) 将半径 $R\sqrt r$ 内的记录填定，仍有此误差，只需固定 $\tau>0$ 充分小。两种重权 $G_i(X_L)^2$ 和 $C_i(X_L)^2$ 归一后，对上述外函数的期望相差 $O(r^\epsilon)$。具体先在半径 $2 r R$ 外的同一半盒上比较两枚正内根的量与高度 $\lfloor rR\rfloor$ 的轴根，以
$b=\Gamma_\eta(X_{\lfloor rR\rfloor},X_L)$ 为共同标准。对
$G_i(X_L)/b$ 和 $C_i(X_L)/b$，把两个外端 $X_L$ 都换为 $X_{\lfloor Rr^{1-\gamma}\rfloor}$，其中 $0<\gamma<1/4$ 很小。由半环有序差的相对收缩和正内根 FKG，此两商分别只改 $1+O(r^\epsilon)$。其后在 $Rr^{3/4}$ 外填定底面仍只改此相对量。对高度 $rR$ 的根用 03 (7) 的近端论证和固定倍多项式下盖。对第一层根，投到半宽 $c rR$ 的侧顶，减常数再除以当地振幅，所得有界内端在两种外记录下一致，分母量级至少为该振幅乘 $c r^{D\gamma}$，由[两段比较 (9)](../second.md)。对两份有界读数的表差为 $O(r^{(1/4-\gamma)\lambda})$，故仍得相对改动界，$\kappa_i$ 用连续性或[标定稿](calibration.md)的远端界。于是按 $b^2$ 重权后，两个商的平方各为非负近端量乘 $1+O(r^\epsilon)$。用 03 [重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)分离外函数并各自归一即得。左边再插入 $a_i\theta$ 时，同一分离步骤仅在近端多此因子，可先用非负函数。它在 $G_i(X_L)^2$ 重权下的均值趋于 $E_\rho[a_0\theta]$，由[根环境 (1)](balance.md)。对一般连续 $\theta$ 先一致柱逼近，$a_i$ 同理；常数余项可先对局部测试使用。结合两种比值比较、$E G_i(X_L)^2\asymp R^{-3}$ 即得 (4)。

$R^3 E G_i(H_y)^2$ 不依赖 $i$，且有统一正上下界。沿任意使其有极限的子列求和，固定 $r$ 由整面强逼近将 (4) 的比值换成真面比值。可逐 $y$ 在所属格胞上使用，磁窗的高阶矩及固定 $r$ 的分母下盖允许支配收敛。再令 $r\downarrow0$。由[单梯度 (1)](../energy/rank.md)、[随机测度 (1)](../energy/measure.md)，
$$
 \frac{\Psi(C_i(J))}{E[C_i(H_y)^2]}d^2y
       \longrightarrow
           \frac{\Psi((b_{J_\alpha}(y))_\alpha)}{e_0(A_1,A_1)}\,M(dy)
$$
在紧片上取积分后按一次范数成立。此处 $C_i$ 已换成连续场，先把分子按固定参考 $H_0$ 取比，其余因子是该参考的测度逼近，分母用平移不变性。紧片外的格上左端用 $E|x_i|^2\lesssim(R+|i|)^{-3}$ 求尾，真面同样用[平方稿 (8)](../energy/square.md)。故 (3) 已证到一个公共比例常数。

确定常数及去掉子列。取 $\Psi(x)=x^2$，$J$ 为正磁端再上移固定正时间 $t$，底面预测为 $T^{\lfloor tR\rfloor} f$。这里 $f$ 为该磁端原来给定底面的预测，有统一上界，但未必读有限面片。由整面强逼近可用有界局部面柱函数在二次中任意逼近；$\sqrt R\,D T^{\lfloor tR\rfloor}$ 和 $\sqrt R\,D e^{-ctR L/2}$ 一致有界，$S_s$ 压缩，故 (2) 同样适用。热浴梯度平方范数乘 $cR/2$ 趋于 $\|\sqrt A u_J\|^2$。这是[时间标定 (1)](heat-speed.md)的强半群收敛及有界谱函数 $x e^{-2t x}$ 的演算。由 (2) 和[根空间稿 (2)](heat-root.md)，取 $s\to\infty$ 时热浴范数平方正好是 $R\sum_i E|x_i|^2$ 乘 $\|P1\|^2$ 的同一极限，再乘 $c/2$。这个真面能量非零，所以 (3) 的常数唯一。至此初取的子列可去掉。

## 放大普通热浴并动一张面

每枚读数 $J_\alpha$ 的底面预测写成 $P_{t_\alpha} v_\alpha$，其中 $t_\alpha>0$ 选择到仍有严格余量。$v_{\alpha,R}$ 为对应格预测。记 $z_i^\alpha=D_i e^{-ct_\alpha R L/2}v_{\alpha,R}$。由 (2)–(3) 有
$$
       \boxed{\quad
         \frac c2 R\sum_i E_\pi[a_i\Psi(z_i)]
             \longrightarrow \int\Psi((b_{J_\alpha})_\alpha)d\mu .
              \quad}                                                \tag{5}
$$
确实所有热浴梯度同时用 $S_s x^\alpha$ 替代。按固定微观时间稿，这些向量可用**同一**非负连续乘子 $\phi(\tau_i\eta)$ 乘回 $x_i^\alpha$ 逼近，先逼近 $S_s^\circ1$，再令 $s$ 大。$\Psi$ 的差界和 Cauchy 控制替换。由正二次齐次，(3) 的 $\theta$ 恰为 $\phi^2$，而 $E_\rho[a_0\phi^2]\to\|P1\|^2$。这只用了同步乘子，并未假设 $\phi$ 严格正或恒一。

对 $F,U,W$ 同取一份更低的分隔格面，$v_{F,R},v_{U,R},v_{W,R}$ 用该面上的预测。两个正磁端格梯度非负，且 $|D_i v_{F,R}|\le C D_i v_{U,R}$ 全面一致。紧集用有序上盖和清洁 Harnack，远处用两端振幅及[全局比较](../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)的格上证明，一根贴壁时仍用第一层格点的版本。由 $S_t$ 保正及交织，这些关系在上端二读数共同作任何正热浴演化后仍成立。

在这个闭锥上取 $\Psi(u,v,w)=wu\Phi(v/u)$，$u=0$ 时取零。其满足前述差界。若需在全空间定义，先投影到该闭凸锥，投影正齐次且一阶 Lipschitz。对正边算子 $S$ 及 $|v|\le C u$，
$$
                  (Su)\Phi(Sv/Su)\le S[u\Phi(v/u)] .
$$
将凸函数写成可数仿射下盖的上确界即可；右侧的输入绝对值至多常数乘 $u$，有二次意义。沿 $t_1\to t_2$，上端两份从晚到早用 $S=e^{-c(t_2-t_1)R K/2}$，下端从早到晚用同一 $S$。应用上式后与早时下端作内积，再由自伴性移到另一侧，得到格热浴版本的 (1)。由 (5) 传极限即可。一般有界 $F$ 取等上盖正高度连续柱函数二次逼近，留出固定时间余量后有梯度二次逼近，所需比值界仍一致。给定时代的任意非负磁窗也允许按壳代表处理。

## 后续

(1) 直接给凸序及可微时的非负导数。平移余量使 $u_t,v_t,w_t$ 在 $L^2(\mu)$ 强可微，$u_t$ 有统一正下界，故光滑 $\Phi$ 时普通链式法则适用。若令 $W,U$ 相同，取切面使其两端法向距离相等并取 $\Phi(s)=s^2/2$，该点的非负导数也可直接由刻画 $L$ 的平方型得到。本文的单调性推导到此为止。后续在加入 t16x 的分离跳跃下盖后，[联合型域 (1)](domain.md) 给两类非负耗散精确和所需的入域。尚未从单调性推出不同切线相同。
