# 反演后的物理能量上盖如何给出一腿类时相位

固定真实增广盘的一枚实际磁切线，假设二点 $K(r)=r^{-2d}$。用[单磁反演](inversion.md)的 $\mathsf I,\Pi_\sigma,D,j$ 以及[共同谱带 (1)–(5)](band.md)和这两页所引候选前提。$H$ 是物理时间能量。下面先只求一个开集上的一腿相位，这正是 02 [小菱形稿 (2)][flat]在其几何传播前使用的输入。由该端工作，开集只需任意固定个数、严格类时排序的词成立。

## 所需上盖

对每个充分大 $\lambda$ 各取[真实小盘 (3)](band.md)的一个弱极限 $R_\lambda$，不要求不同 $\lambda$ 用共同子列。设存在 $A\ge1,\epsilon>0$ 使
$$
           \boxed{\qquad
             \|\mathbf1_{\{H>A\lambda\}}
                         \mathsf I\Pi_\sigma R_\lambda\|
                        \le A e^{-\epsilon\lambda}
                     \qquad(\lambda\text{ 充分大}).
                 \qquad}                                           \tag{1}
$$
可将 $R_\lambda$ 换成全方向荷的共同谱投影 $P_\lambda$，后者足够，因为 $0\le R_\lambda\le P_\lambda$。也可只在正的二幂序列上要求 (1)。

**结论。** 存在固定 $a\in(0,1/8)$，使对每个 $m\ge1$，在如下实开集上有 Wightman 分布等式。记 $e_0$ 为时间单位向量，$\ll$ 指后一点与前一点之差严格未来类时。若
$$
      0\ll x_1\ll\cdots\ll x_m\ll a e_0,\qquad 1<T<2,
$$
则
$$
 \boxed{\quad
  W(-T e_0,x_1,\ldots,x_m)
       =e^{2\pi i d}\,W(x_1,\ldots,x_m,-T e_0).
       \quad}                                                       \tag{2}
$$
各点按差坐标和共同平移不变性理解，一枚点固定后其它点仍作联合分布。$a$ 只依赖 (1) 的常数，无需随 $m$ 减小。若直接有 $\mathbf1_{\{H>A\lambda\}}\mathsf I\Pi_\sigma R_\lambda=0$，则 $a$ 只依赖 $A$。以上上盖本身未证。

## 双向的多磁波

令 $f_1,\ldots,f_m$ 为实光滑紧支时空窗，其支撑积在上述严格排序开集内。记 $\mathfrak X$ 为[谱带稿](band.md)的场积真空波，$d\mu=\prod_j f_j(x_j)\,d^3x_j$。对 $\Im z>0$ 置
$$
 \begin{aligned}
 F(z)&=\int \mathfrak X(zx_1,\ldots,zx_m)\,d\mu,\\
 G(z)&=\int \mathfrak X(z(ae_0-x_m),\ldots,z(ae_0-x_1))\,d\mu .
 \end{aligned}
$$
两组位置都从零开始沿未来类时递增。$F,G$ 在实边去零后各有连续的任意物理能量图边值。事实上[谱带稿的全纯化证明](band.md)在差坐标 Fourier 端多乘固定次物理能量只多付有限次半范数。

记 $1/2<|\Re z|<3/2$，$\eta=\Im z\in(0,1/4)$。对两波都有统一于 $z$ 的上盖
$$
        \|(1-R_\lambda)^{1/2} F(z)\|
                          \le C_f \exp[-c\eta\lambda] .             \tag{3}
$$
这里 $c>0$ 为绝对常数。确实在[谱带稿 (5)](band.md)中取时空支撑上界一，用 $z$ 代替 $i$。实段 $(-s,s)$ 对 $z$ 的调和测度除以 $s$ 趋于 $2\eta/(\pi |z|^2)$。取谱门槛 $\lambda/2$，$1-R_{s,\lambda}$ 在低侧至多 $e^{-\pi\lambda/(2s)}$，高侧用两常数定理，再沿弱极限列取极限，得 (3)。全纯化的标量在这两段有正下盖。$C_f$ 可依赖窗和个数，指数不依赖。

由 (1)、(3) 及 $1-R_\lambda$ 为正收缩，
$$
      \|\mathbf1_{\{H>A\lambda\}}\mathsf I\Pi_\sigma F(z)\|
             \le C_f\big(e^{-c\eta\lambda}+e^{-\epsilon\lambda}\big).
$$
故取充分小固定 $\delta>0$ 有
$$
       \|e^{\delta\eta H}\mathsf I\Pi_\sigma F(z)\|
        +\|e^{\delta\eta H}\mathsf I\Pi_\sigma G(z)\|\le C'_f .      \tag{4}
$$
由谱尾分部积分，或先将二幂上盖改成连续门槛，(4) 的常数不发散于 $\eta\downarrow0$。$\delta$ 可不依赖于 $a$，因两组窗的时空半径总小于一。

## 在反演坐标拼接

下文 $1/2<\Re z<3/2$。取 $q$ 为复时空向量，定义
$$
 \begin{aligned}
   B_1(z,q)&=\langle\Psi(\bar q),\mathsf I\Pi_\sigma F(z)\rangle,\\
   B_2(z,q)&=\langle\mathsf I\Pi_\sigma G(-\bar z),\Psi(q)\rangle .
 \end{aligned}
$$
内积第二槽线性。第一式初在 $q$ 的下前管，第二式初在上前管。由 (4) 及能谱锥，两式都全纯到 $|\Im q|<c_0\eta$，并在该区间有模上盖 $C_f\eta^{-d}$，$c_0$ 可取 $\delta$ 的充分小倍。具体从 (4) 借出一半热时到点波上，余下物理热时至少 $c\eta$，用 $K(2c\eta)$。可先施加物理能量截断作解析延拓，在每个内紧集由另一半余量去掉。

设 $q=j y$，$y$ 为原一腿的位置，写
$$
      B(z,q)=1+2az q_0-a^2 z^2 D(q),\qquad
      q'=\frac{q-a z D(q)e_0}{B(z,q)} .
$$
即在原来两个分母非零时，$B=D(y-az e_0)/D(y)$，$q'=j(y-az e_0)$。取 $a$ 充分小，只依赖于 $c_0$。对全部实 $|q|<3$ 和上述 $z$ 有 $|B-1|<1/2$、$|\Im q'|\le C a\eta<c_0\eta/4$，直接在实 $z$ 到当前 $z$ 的竖段上估计。故
$$
          B_1(z,q)=B(z,q)^{-d} B_2(z,q')                            \tag{5}
$$
是可以在每个实 $q$ 附近作全纯比较的等式，包含 $q=0$。接下来证明 (5)。

先取 $y$ 在一枚固定有界开片中，靠近空间点 $(0,4,0)$，使 $y$ 与所有 $\Re z\, x_j$ 类空，且 $|j y|<1$。对 $y$ 的任意光滑紧支测试，将 (5) 左右差乘 $D(y)^{-d}$ 后积分，得到 $z$ 上半矩形中的全纯函数。要说明实底边上为零。记 $r=\Re z$，在该开片原变量上分别有下前管和上前管的公式
$$
 \begin{aligned}
 D(y)^{-d} B_1(z,j y)
       &=\langle\Psi(\bar y), F(z)\rangle ,\\
 D(y-az e_0)^{-d} B_2(z,j(y-az e_0))
       &=\langle G(-\bar z),\Psi(y-az e_0)\rangle .
 \end{aligned}                                                       \tag{6}
$$
第二式的管是对 $y-az e_0$ 而言。由反演定义直接得到。对第一式可在实 $y$ 取值，对第二式可在 $y=y_{\rm real}+i a\eta e_0$ 取值，由各自光滑的物理能量边值。

第二式从后一个位置移到实 $y$ 的积分代价为 $O_f(\eta^{1-d})$。确实在移线段上 $|\Im j(y-az e_0)|\le C a\eta$，被积函数至多 $C_f\eta^{-d}$；按 Cauchy–Riemann 把竖移导数挪到实时间测试上，再乘段长即可。这里不移动非全纯的测试本身。因 $d<1$，余项趋零。于是当 $z\to r$ 时，(6) 分别趋于把 $y$ 放在实磁词最左与最右的 Wightman 读数。第二个读数中所有位置先减了 $ar e_0$，用共同平移换回。两者由类空局域性完全一致。

积分后的全纯差因而有零实边值，且边值收敛在内紧实段上一致，可用 Schwarz 反射或一元边值唯一性。故 (5) 在这枚类空开片上成立。固定 $z$ 后，两边关于 $q$ 在整个实球 $|q|<3$ 的邻域内全纯，由实开集唯一性便有 (5) 于整球。

## 在负类时段读出相位

取 $y=-T e_0$，$1<T<2$，则 $q=e_0/T$，(5) 给
$$
        B_1(z,e_0/T)
          =(1+az/T)^{-2d}B_2(z,e_0/(T+az)).
$$
第一份由下前管取边值，$D(-T e_0-i0 e_0)$ 的辐角为 $-\pi$，故 (6) 首式左边为 $e^{i\pi d}T^{-2d}B_1(z,e_0/T)$。第二份在 $y=-T e_0+i a\eta e_0$ 从上前管取边值，$D(-(T+ar)e_0+i0 e_0)$ 的辐角为 $\pi$，因子为 $e^{-i\pi d}(T+ar)^{-2d}$。第二份继续沿竖段移回实 $y$，此处因子按 $e^{-i\pi d}(T+az)^{-2d}$ 延拓，未把它换成过割线后的主支。对 $T$ 的任意内紧光滑测试，仍只付 $O_f(\eta^{1-d})$，因 $T$ 离零有正距，$a$ 已充分小。

故首式的真实边值是次式真实边值的 $e^{2\pi i d}$ 倍。令 $z\to1$。真实位置上 $F(1),G(-1)$ 的任意固定物理能量矩使对应单磁点取值合法。对 $T$ 及 $x_j$ 积分并用张量测试稠密性即得 (2)。亦可把真实 $y$ 扩至这条时间段的一个小邻域，只须在类时区内保持分母离零。

## 接回完整 C

若全部切线已知各自有二点幂，且 (1) 在每枚切线上成立，则完整 C 成立。说明尺度量词。以 $X_{[s]}$ 表换单位后的实际切线。在 $X$ 的 Hilbert 空间中，$H'=sH$，$\Delta'_u=\Delta_{su}$，$P'_\lambda=P_{s\lambda}$，后者由抛物截锥的曲率和同一仿射归一给出。记单磁伸缩酉为 $V(b)\Psi(w)=b^d\Psi(bw)$，则
$$
         \mathsf I'=V(s^2)\mathsf I,\qquad
         \mathbf1_{\{H'>A\lambda\}}\mathsf I'
                      =V(s^2)\mathbf1_{\{H>A s\lambda\}}\mathsf I .
                                                                    \tag{7}
$$
确实 $j(sw)=j(w)/s$，而 $V(b)HV(b)^*=bH$。若在 $X$ 仅有 (1)，其换元仍对每个 $X_{[s]}$ 成立，$R'_\lambda$ 可用原来 $R_{s\lambda}$，指数率会变为 $s\epsilon$。为在一条轨道上获得同一个 $a$，在每枚换元切线上只须先限制 $0<\eta<\eta_s$，其中 $c\eta_s<s\epsilon$。这样 (3) 到 (4) 所用 $\delta$ 只需依赖 $A$。其后的拼接均只用开底边内任意窄的一段，结论 (2) 的几何开集从而可以逐轨道一致。此段换元若使用离散门槛，指数只要在任一固定有界比的门槛列上成立。

将 (2) 的各点同移 $T e_0$，即得到 02 [小菱形稿 (2)][flat]在「多点的起始开集」一节末的零区域，取 $v_j=x_j/b$ 和任意 $0<b<a$ 使 $0\ll v_1\ll\cdots\ll v_m\ll e_0$。该页从「几何传播」起及[两时间层提升][strip]、[扇区传播][sector]给固定时间延迟的锥相位。这里只复用 02 [全轨道版本][criterion]在已经取得 (2) 后的部分，保留其解析支撑法向、两层拼接、割缝与实时间候选输入。因为同一轨道上 (2) 的 $a$ 一致，换元所给延迟在原单位可任意小，故有 02 [类时一腿 (P)][condition]，这迫使整场在该切线上伸缩固定。若每条切线如此，按 07 [消漂移][drift]及[正实格距和全部矩][mesh]得完整 C。

## 一致的范数小量可送成严格支撑

若在一条二点幂轨道上对某个固定 $A$ 有
$$
       \sup_{s>0}\|\mathbf1_{\{H'>A\lambda\}}
                 \mathsf I'\Pi_\sigma P'_\lambda\|=o(1)
                                       \qquad(\lambda\to\infty),
$$
由 (7) 固定 $s\lambda$ 再送 $\lambda\to\infty$，即得在任一门槛 $l>0$ 上
$$
              \mathbf1_{\{H>A l\}}\mathsf I\Pi_\sigma P_l=0 .
$$
只用同一轨道一致，甚至可用 $s\downarrow0$ 的部分。反向若 C 成立，[单磁反演 (4)](inversion.md)给 $A=2$ 的严格支撑。在本稿的正向证明中，单条切线上允许存在有限的非锐 $A$，不需预设荷的对易性。

[flat]: ../../20261211-ising-c4-02-entropy/phase/flat.md
[strip]: ../../20261211-ising-c4-02-entropy/phase/strip.md
[sector]: ../../20261211-ising-c4-02-entropy/phase/sector.md
[criterion]: ../../20261211-ising-c4-02-entropy/phase/criterion.md
[condition]: ../../20261211-ising-c4-02-entropy/phase/condition.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
