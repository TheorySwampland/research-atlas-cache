# 带边 Riesz 向量可倒走一段二次时间

本端 ising-c4-07，Lacia。采用[带边向量 (1)–(5)](horizon.md)、[管内乘子 (1)、(3)](tube.md)、t16y [两槽延拓 (2)–(3)](../../20261211-scale-rigidity/sphere/crossing.md)、[全水平角宽 (2)](../../20261211-scale-rigidity/sphere/cone.md)、05 [梯度远尾 (2)](../../20261211-ising-c4-05/energy/tail.md)和各自候选前提。以下仍不假设首谱小于 $3/2$，也不要求起始测试是径向的。$\beta<3/4$ 为磁滑动幂上端。内积第二槽线性。

沿用 $A$、$P=P_1$、$p=|\mathbf P|$、$B=A+Q$、$G_s=e^{-sB}$。记 $\theta=\tanh s$、$\delta=\operatorname{sech}^2s$、$h=\sqrt{1+\delta}-1$，$u_h=e^{-hA}\xi(0)$，
$$
          M_s=(e^{\theta P}G_s)^* u_h,\qquad M=\lim_{s\to\infty} M_s .
$$

## 结论

对任意固定 $0<\tau<(\log 2)/2$，在全部实际归一切线上有
$$
 \boxed{\quad
   \|e^{\tau B} M\|\le C_\tau,\qquad
   \|e^{\tau B}(M_s-M)\|\le C_\tau e^{-(3/2-2\beta)s}
                       \qquad(s\ge s_\tau).
       \quad}                                                       \tag{1}
$$
没有在端点 $\tau=(\log2)/2$ 作断言。此处 $e^{\tau B}$ 取实际谱演算的算子域。特别是 $M$ 在 $B$ 的所有有限次幂域，一致于切线。

## 退让两份管宽

选固定 $a>0$ 使 $\tau+2a<(\log2)/2$。写
$$
     \rho=\tanh(s-\tau-a),\quad
     \zeta=\tanh(s-\tau-2a),\quad d=\theta-\zeta .
$$
在充分晚的 $s$ 上，$\rho-\zeta\asymp h$，且
$$
              d/h\ \longrightarrow\ e^{2(\tau+2a)}-1<1 .
$$
故 $\psi=e^{dP}u_h$ 存在，$\|\psi\|+h\|A\psi\|\le C_\tau g(h)$，由物理谱锥和正高度余量。对任意单位二次向量 $F$ 置
$$
      U=G_{s-\tau}F,\qquad H=e^{\rho p}U,\qquad Z=e^{\zeta P}U .
$$
$H,Z$ 范数不超过一。令 $M_s^\tau$ 表 $\langle\psi,Z\rangle$ 作为 $F$ 泛函的代表。则 $G_\tau M_s^\tau=M_s$，因为将 $F$ 换成 $G_\tau F$ 后可以在 $P$ 的谱带上将 $d$ 移回第二槽，再按[闭端点 (1)](tube.md)收敛。故 $M_s^\tau=e^{\tau B}M_s$。

以下用 $\mathcal F_W(k)=\widehat{D W}(k)$，$\mathcal G_W=\nabla_k\mathcal F_W$ 表 [Fourier 梯度表示](../../20261211-scale-rigidity/lacunary/trap.md)中的两份向量。其平方范数为 $A[W]$、$Q[W]$。对每个充分晚的单位时间段 $I=[S,S+1]$ 有
$$
  \int_I\left(\|\mathcal G_H\|^2+
                          h\|\mathcal F_H\|^2\right)ds\le C_\tau .
                                                                    \tag{2}
$$
先用[时间乘子 (3)](tube.md)于初值 $G_aF$、演化时间 $s-\tau-a$、截断乘子 $\varphi=p\wedge N$。积分得到 $Q$ 和 $(1-\rho^2)(A-p)$ 的上盖。另由
$\tanh(s-\tau)-\rho\asymp h$ 和闭端点收缩，有
$h\langle H,p H\rangle\le C_\tau$，对截断乘子同样成立。因而在每一固定 $I$ 上去截断时全 $A$ 型也受积分控制。按型下半连续性和 Fatou 即证 (2)，特别 $H\in\operatorname{Dom}\sqrt B$ 对几乎处处 $s$ 成立。

## 角权中再省半次

记 $\varphi=\arg k\in[-\pi,\pi]$，轴向取 $P$ 的正方向，$p=|k|$。对任意固定 $c>0$，
$$
 \boxed{\quad
    \|e^{-c p\varphi^2}\mathcal G_\psi\|
                   \le C_{\tau,c} h^{3/4}g(h),\qquad
    \|e^{-c p\varphi^2}|\varphi|\mathcal G_\psi\|
                   \le C_{\tau,c} h^{5/4}g(h).
       \quad}                                                       \tag{3}
$$
首式为 t16y [全水平角宽 (2)](../../20261211-scale-rigidity/sphere/cone.md)的磁槽。说明第二式多出半次的理由。以 $h$ 作单位，动量 $k'=h k$。$\psi$ 提出 $g(h)$ 后是单位高度、虚位移 $d/h$ 的磁波。因这个比值留在 $[0,1)$ 的固定紧段，波和协变转角一阶导数都可以取共同 Schwartz 半范数的实时间测试，如[全水平角宽 (2) 的证明](../../20261211-scale-rigidity/sphere/cone.md#全水平动量的角宽)。记单位变量中的这两份梯度 Fourier 导数为 $\mathcal G'$ 和其协变角导数。

对两者任一 $\mathcal T$，有
$$
        \int (1+|k'|^{-3/2})\|\mathcal T(k')\|^2\,d^2 k'\le C_\tau .
$$
确实 05 远尾使逆 Fourier 向量在 $|y|>R$ 的二次范数至多 $C_\tau/R$，因为梯度本身尾范数为 $C_\tau/R^2$，此处多乘一次位置。故每个二幂远环的一次范数至多常数。在 $|k'|\le r$ 上，截到 $|y|\le1/r$ 的向量有 Fourier 上确界 $C_\tau(1+|\log r|)$，其余向量用 Plancherel。球内二次范数因此至多 $C_\tau r(1+|\log r|)$，按小频带求和即可。这里负 $3/2$ 次仍严格小于二。协变角导数按旋转标架解释，另有梯度向量的坐标旋转，受原范数上盖。

在每个固定 $|k'|$ 上用圆周一阶 Sobolev 控制角向上确界。角权平方积分在两式中分别至多 $C(h/|k'|)^{1/2}$、$C(h/|k'|)^{3/2}$。乘回位置第一矩的平方换元因子 $h\,g(h)^2$，得到 (3)。

写 $m(k)=\exp(\zeta k_1-\rho |k|)$，则
$$
    \mathcal G_Z=m\mathcal G_H+(\nabla m)\mathcal F_H,\qquad
    |m|\le C e^{-c p\varphi^2},\quad
    |\nabla m|\le C(h+|\varphi|)e^{-c p\varphi^2}.
$$
式子按弱导数成立，动量原点不产生边界项。由 (3) 给
$$
      |Q(\psi,Z)|\le C_\tau g(h)
       \left(h^{3/4}\|\mathcal G_H\|+h^{5/4}\|\mathcal F_H\|\right).
                                                                    \tag{4}
$$
结合 (2)，右端在 $I$ 上的一次积分至多 $C_\tau e^{-(3/2-2\beta)S}$。若只取 (3) 首式估计 $\nabla m$，会损失 $h^{-1/2}$。

## 配对导数

对几乎处处 $s$ 有
$$
 \begin{aligned}
    \frac d{ds}\langle\psi,Z\rangle
       &=-Q(\psi,Z)
         -(\delta+h'+d^2)\langle A\psi,Z\rangle
                       +(\theta'-2\zeta h)\langle P\psi,Z\rangle .
 \end{aligned}                                                       \tag{5}
$$
说明型域和符号。$\psi,Z$ 各自在时间局部有严格的指数余量。前者用 $d<h$，后者用 $\zeta<\rho$ 及 $G_{s-\tau}$ 中留下的一段正热时间。因此配对是局部可微的，且
$$
 \psi'=-h' A\psi+d'P\psi,\qquad
         Z'=\zeta'P Z-e^{\zeta P}B U.
$$
$J\psi=i(hP-d A)\psi$，其中 $J$ 为第一轴推进。确实 $J e^{ixP}u_h=e^{ixP}(J+x A)u_h$，先以 $J$ 算子域内读数测试，沿 $x$ 解析到 $-i d$，$A$ 与 $P$ 的余量给出二次代表。由此 $\psi$ 亦在 $J$ 算子域。

取 (2) 中 $H$ 在型域的时刻。在 $|\operatorname{Re}z|<\rho$ 中，$e^{z P}U$ 为 $B$ 型域值解析向量，因对 $H$ 使用有界 Lipschitz 乘子 $\exp(z k_1-\rho |k|)$，在紧子带内其各阶 $z$ 导数仍有此上盖。同一子带上 $e^{zP} B U$ 为二次空间值解析向量，用 $B G_a$ 有界及管内收缩。故平移搬移式可以按型解析到 $z=\zeta$，
$$
   \langle\psi,e^{\zeta P}B U\rangle
          =Q(\psi,Z)+(1-\zeta^2)\langle A\psi,Z\rangle
                           +2i\zeta\langle J\psi,Z\rangle .
$$
实平移时的 $J$ 配对可先在 $\operatorname{Dom} B$ 测试上把 $J$ 移给 $\psi$，由 $\psi$ 同时在其算子域和 $B$ 型域成立。代回并用 $\zeta+d=\theta$ 及左槽反线性即得 (5)。此处不需要 $Q\psi$ 是二次向量。

因为 $\delta+h'=O(h^2)$，$\theta'-2\zeta h=O(h^2)$，(5) 后两项至多 $C_\tau h g(h)$。合并 (4) 和单位段积分，得到
$$
       \int_I\left|\frac d{ds}\langle M_s^\tau,F\rangle\right|ds
                 \le C_\tau e^{-(3/2-2\beta)S}
                                \qquad (\|F\|\le1).
$$
在任意两时刻之间按单位段求和，最后才取 $F$ 上确界。因 $\beta<3/4$，$M_s^\tau$ 在二次范数有极限且带 (1) 的误差，初始固定 $s_\tau$ 的范数也一致有界。由 $G_\tau M_s^\tau=M_s\to M$ 和单射性，极限即 $e^{\tau B}M$。证 (1)。

特别若 $w$ 是 $B$ 的任一单位本征向量，谱点为 $\lambda_w$，则
$$
 \lim_{s\to\infty}(\sqrt2\,\operatorname{sech}s)^{\lambda_w}
            \langle u_h,e^{(\tanh s)P} w\rangle
       =(2\sqrt2)^{\lambda_w}\langle M,w\rangle,\qquad
 |\langle M,w\rangle|\le C_\tau e^{-\tau\lambda_w}.
$$
这是带边光滑化，不提供 $M$ 在正首态方向的非零下盖，也没有推出[带边检测 (6)](horizon.md)。
