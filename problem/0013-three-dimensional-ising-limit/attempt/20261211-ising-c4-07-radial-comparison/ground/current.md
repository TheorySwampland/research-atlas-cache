# 首态速度的一次谱矩与带符号双标记积分

本端 ising-c4-07，Lacia。采用[半阶以上 (1)](half.md)、[高谱稿 (3)–(6)](frequency.md)和 t16y [径向单频 (1)–(5)](../../20261211-scale-rigidity/lacunary/frequency.md)的候选输入。记 $B=D^*wD$，$w=1+|y|^2$，首态 $v$ 在中心化空间中单位归一，$Bv=\lambda v$，$a=\langle v,Av\rangle$，$b=(A-a)v$，$H=B-\lambda$ 在常数及首态的正交补上使用。点为按 $\log r$ 的导数，即用 $B_r=r A+r^{-1}Q$ 改变半径，再在 $r=1$ 读值。任意半径均可换元到一。

## 双标记读数

记 $G=Dv\ge0$、$F=D A v$，后者在 $L^2(w\mu)$ 有定义，$d\nu=\pi(d\xi)M(dy)M(dz)$。有

$$
 \boxed{\begin{aligned}
       M_v&:=\|H^{1/2}b\|^2\\
          &=\int k(y,z)(w_z-w_y)(F_y G_z-F_z G_y)\,d\nu \\
          &=\lim_{t\downarrow0} t^{-2}
                \langle P_t v,(B-\lambda)P_t v\rangle ,
                 \qquad P_t=e^{-tA}.
 \end{aligned}}                                                     \tag{1}
$$

第三行的配对按型解释。第二行取括号内的反对称差后绝对可积。确实对 $A v$ 作 $B$ 的二幂谱分割。每档的上述绝对积分由[高谱稿](frequency.md)及[全权消去 (2)](half.md)在取符号优化前给出，费用至多 $C E^{1/2}(1+\log E)^{1+\beta_*}\|\mathbf1_{[E,2E)}(B)Av\|$，指中心化高谱带 $E\ge 2\lambda$。有界谱带同证，只需将估计中的 $E$ 换为固定大常数。由[改进谱尾](half.md)这可逐档求和。梯度在 $L^2(w\mu)$ 中收敛，取子列逐点识别即可，因为两位置在互隔紧片上的边际对 $\mu$ 绝对连续。对每个有限谱和用[全权对易子 (2)](half.md)，左槽趋向 $A v$ 于 $B$ 型范数，得第二行。

[t16v 传播 (2)–(3)](../../20261211-tangent-uniqueness/harnack/rotation/propagation.md)给 $P_t$ 在 $B$ 型域内强连续。因 $A v$ 属于此域，$(v-P_t v)/t$ 是 $P_s A v$ 从零到 $t$ 的平均，故亦在此域趋于 $A v$。减去首态或再减去 $a v$ 不改变 $B-\lambda$ 的型，证第三行。没有在 (1) 使用 $A v\in\operatorname{Dom} B$。

## 未投影部分的二阶变动

令 $\Pi$ 为**无权**标记空间至梯度闭像的投影，$Z_i u=(1-\Pi)y_i D u$，$\mathbf P$ 为自伴水平动量。则

$$
 \boxed{\quad
    M_v=\langle v,|\mathbf P|^2 A^{-1}v\rangle+
      \lim_{t\downarrow0}\sum_{i=1}^2
       \frac{\|Z_i P_t v\|^2-\langle Z_i v,Z_i P_{2t}v\rangle}{t^2}.
 \quad}                                                           \tag{2}
$$

第一项可写成 $a-\langle v,(A^2-|\mathbf P|^2)A^{-1}v\rangle$，有限性由前向谱锥。第二项保留原标记空间的余量。它的有限极限由等式得到，不预设 $Z_i A^2 v$ 存在。

由 $Bv=\lambda v$，(1) 的极限前的分子恰为

$$
       \sum_i \left[
        \|y_i D P_t v\|^2-\langle y_i Dv,y_i D P_{2t}v\rangle
                      \right] .
$$

极分解 $D=U A^{1/2}$ 与[推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)给 $U^*y_i D v=A^{-1/2}J_i v$。同理 $U^* y_i D P_t v=A^{-1/2}P_t(J_i+t\partial_i)v$，后式可先对刚体核配对，再用加权传播保证该位置乘积二次可积。把两份 $\Pi$ 分量代入，常数项和一次项相消，留下 $t^2\|A^{-1/2}P_t\partial_i v\|^2$。另一正交分量即 (2) 的第二项。见 t16x [磁窗的位移分解](../../20261211-ising-kac-fold/mirror/motion.md)，此处用于首态并保留二阶极限。

## 只在非正速度处检验

记 $N_v=\|b\|^2=\int G F\,d\mu-a^2$。则有恒等式

$$
 \boxed{\quad
       \| H^{1/2}b-2H^{-1/2}b\|^2
                       =M_v-4N_v+\tfrac12(\lambda-\ddot\lambda).
 \quad}                                                           \tag{3}
$$

确实 t16y [径向单频 (3)](../../20261211-scale-rigidity/lacunary/frequency.md)给 $8\langle b,H^{-1} b\rangle=\lambda-\ddot\lambda$。由 (1) 可直接展开平方。若对每条实际切线，在其完整轨道上有某个 $\delta>0,C<\infty$ 使

$$
     M_v-4N_v+\lambda/2
        \ \le\ C |\dot\lambda|^2\log(2/|\dot\lambda|)
                  \qquad(-\delta\le\dot\lambda\le0) ,              \tag{4}
$$

其中 $0^2\log(2/0)$ 取零，则在所引候选前提下可得完整 C。这是**待证上盖**。这里不需要一并估计水平两份 $J_i v$ 的高谱矩。

具体地，令 $y=\dot\lambda$，由 (3) 在 $-\delta\le y<0$ 内有 $y'\le 2C y^2\log(2/|y|)$，先缩小 $\delta\le1/2$，放大 $C\ge1$。若某处 $y<0$，在第一次上达零以前始终为负。在每一段 $-\delta\le y<0$ 内从起始值 $y_0<0$ 上行，$-\lambda$ 的增量至少为

$$
         (2C)^{-1}\int_{|y|}^{|y_0|}
                                    \frac{ds}{s\log(2/s)} .
$$

这是求积分上限的导数后应用不等式，允许中途逆行。因此有界的 $\lambda$ 不允许负速度趋近零。若中途曾下降过 $-\delta$，到更近零的每个值前从最后一次 $-\delta$ 重计即可。故 $y$ 将永久与零有负距离，与有界性矛盾。于是 $\lambda$ 沿轨道非减。

在整条轨道 $\lambda$ 为常数时，(3)–(4) 给 $H b=2b$，由[径向单频 (1)](../../20261211-scale-rigidity/lacunary/frequency.md)为固定轨道。由[首谱连续 (2)](strong.md)，任一轨道两端聚点集上各有一个常数谱底，故每端都只含固定点。非固定轨道端值必严格有序，使用[首次退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)即可。反向在尺度律切线上 (3) 的两边为零，故有 (4)。

同一论证核对了 t16y [三坐标 (3)–(4)](../../20261211-scale-rigidity/sphere/trace.md)的代数。其条件可放宽到只在相同小负速度段及零处要求
$\mathcal S\ge6+4\dot\lambda/\lambda-C|\dot\lambda|^2\log(2/|\dot\lambda|)$。
这也没有给出所需单边不等式。
