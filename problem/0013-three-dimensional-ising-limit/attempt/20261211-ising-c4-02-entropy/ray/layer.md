# 真二次端点窗的自旋矩与固定测试

ising-02，Lacia。使用[端点角尾](../front/thin.md)及[固定双磁波](../front/fixed.md)的单枚实际切线、模型和候选输入。记 $b_H(v)$ 的窗为 $H(\ell)$，装置参数满足 $|v|\le C_0R,\ R\ge2$。取 $\theta=2\beta-1\in(0,1/2)$，$D_R^2=1+M^2/R^2$，$B_R=2MS/(R^2+M^2)$。以下条件推导，待独立复核。

## 结论

对实或复 $H\in C_c^\infty(\mathbb R)$，$H_\delta(t)=H(t/\delta)$，允许
$$
        R^{-2}\le\delta\le1,\qquad L=R\sqrt\delta .
$$
则任意整数 $k\ge0$ 均有
$$
 \boxed{\quad
   \|D_R^{-1}(1+|B_R|)^k b_{H_\delta}(v)\|\le C_{H,k} R^\theta .
        \quad}                                                      \tag{1}
$$
把最后一项换成 $b_{H_\delta}(v)-b_{H_\delta}(0)$，右端可再乘 $\min(1,|v|\delta)$。特别不需要 $\delta\ge R^{-2+\epsilon}$。对固定 $k$ 只用 $H$ 的固定支撑和有限阶半范数。

设 $\chi$ 是在零附近为一、支在 $(-r_-/2,r_-/2)$ 的固定光滑紧窗，$r_-=\inf_{\operatorname{supp}\eta}(z-y)>0$，记 $b_{\rm L}=b_\chi(0)$。假设 $\|D_R V_R\|\le C\sqrt R$，且对每个 $L\ge1$，可在 $D_R$ 图用支在 $\Lambda\le L/R$ 的向量逼近 $V_R$，误差对所有 $N$ 至多 $C_N\sqrt R(1+L)^{-N}$。则对任意固定光滑紧窗或多项式 $h$，
$$
  \boxed{\qquad
   |\langle b_\chi(v)-b_{\rm L}, h(B_R)V_R\rangle|
                               \le C R^{\theta-1/2}.
      \qquad}                                                       \tag{2}
$$
多项式移到双磁波槽读取。对[单磁腿的压力波 (10)](../isolate/leg.md#实际压力波)，以及再乘任意固定偶 Schwartz 窗 $m(M/R)$，假设均成立。因此[固定双磁波 (2)–(3)](../front/fixed.md#结论)对任意上述 $\chi$ 的误差可取 $O(R^{\theta-1/2})$。这里仍未给质量窗下对应的极限值。

## 倒数变量上的三线估计

对全实轴的原波 $b(z)$，写
$$
              P=\mathbf1_{\{M\le T,\ |S|\ge j\}},\qquad
                     T\ge R,\quad j\ge C_1 T .
$$
由端点角尾稿 (4)，存在与 $R,T,j$ 无关的 $d,c>0$ 使
$$
                \|P b(z)\|\le C e^{-c j}\qquad(|z|\le dj).
$$
增大 $C_1$，可使 $|v|\le dj/4$。以下对整个 $P$ 作用，不选单点质量。令 $D=\delta^{-1}$，在下半平面置
$$
        z=v-iD/w,\qquad \Re w>0 .
$$
对 $0<a\le1$ 和 $\Re w\ge a$，有
$$
  \|D_R^{-1}P b(z)\|\le C R^\theta (1+|w|+a^{-1})^m                 \tag{3}
$$
其中 $m$ 固定。要点是这里不付 $D^\theta$，即使 $D=R^2$。

为证明 (3)，记 $d_1=-\Im z>0,\ t_1=\Re z-v$，则
$$
 d_1=D\Re w/|w|^2\le D/a,\qquad |t_1|/d_1\le |w|/a .
$$
将 $e^{ivy}$ 吸入两端测试，仍在 $k=v$ 取值，余相位为 $\exp(-(d_1+i t_1)\ell)$。在 $\zeta$ 上将 $\ell$ 写成 $rP_0$，$P_0=G_g$ 取[角尾稿窄层段](../front/thin.md#窄层在负阶图中的代价)的光滑份额乘子。函数 $Q_r(p)=\exp(-(d_1+i t_1)rp)$ 在 $0\le p\le1$ 上有
$$
 \sup_{p,r}|\partial_r^l Q_r(p)|\le C_l(1+|t_1|/d_1)^l,\qquad
 \sup_{p,r}\sqrt p\,|\partial_p\partial_r^l Q_r(p)|
             \le C_l\sqrt{d_1}(1+|t_1|/d_1)^{l+1}
$$
其中 $r$ 留在固定正紧段。因 $\Gamma_{P_0}\le C P_0$，按 06 位置稿的乘子估计，在缩放的一阶图只多付 $1+\sqrt{d_1}/R$ 及上述多项式。用 $r$ 的 Fourier 级数恢复两端测试，只需固定有限个 $l$。最后以[两原子管 (3)](../isolate/tube.md#正负阶配对)的能带对偶上盖测试，代价为 $R^\theta$。$|v|\le C_0R$ 使取值用的 $e^{ivY}$ 不增加幂。得到 (3)。这一步同样把端点角尾稿 (1) 的 $s$ 换成 $\theta$。

在 $z=v+(t-i)D$，对应的 $w$ 有 $|w|\le1,\ \Re w=(1+t^2)^{-1}$。取 $a=\Re w/2,\ b=2D/(dj)$。若 $b\le\Re w$，直接用低频圆盘。否则在 $a\le\Re w'\le b$ 对
$$
          (1+w')^{-m-1}D_R^{-1}P b(v-iD/w')
$$
应用三线估计。这里右边的 $b(\cdot)$ 是原波，直线参数 $b$ 只在这一段使用。左界用 (3)，右界用低频圆盘，因为 $D/|w'|\le dj/2$。右界权重至少为 $c j/(D(1+t^2))$。因此
$$
   \|D_R^{-1}P b(v+(t-i)D)\|
       \le C R^\theta(1+|t|)^{m'}
                \exp\!\left[-c\min\!\left(j,\frac{j^2}{D(1+t^2)}\right)\right].
                                                                    \tag{4}
$$
通过倒数变量，右边的多项式只涉及积分变量，出发的实频率 $v$ 没有除以 $\delta$。

## 角矩

将 $H(x)=\int\psi(t)e^{-itx}dt$ 代入，按端点角尾稿下移一单位，在 $P$ 内有
$$
           P b_{H_\delta}(v)
                =\int \psi(t-i)P b(v+(t-i)D)\,dt .
$$
因 $j\ge R,\ 1\le L\le R$，
$\min(j,j^2/D)\ge (j/R)L$。由 (4)，对每个固定 $N$ 得
$$
 \boxed{\qquad
     \|D_R^{-1}P b_{H_\delta}(v)\|
        \le C_{N,H} R^\theta(1+(j/R)L)^{-N}.
      \qquad}                                                       \tag{5}
$$
$\psi(t-i)$ 的快降只花 $H$ 的固定有限阶半范数。若 $H$ 为二阶 Gevrey，可把末因子换为 $C\exp(-c((j/R)L)^{1/8})$，只须以 $((j/R)L)^{1/4}$ 分开 $|t|$ 的内外。普通上盖用前节末段。对 $M\le R$ 和各个 $T/2<M\le T,\ T=2^lR$ 及其中 $\{|B_R|\ge d_*\}$ 的自旋二幂段，按[端点角尾稿 (6)](../front/thin.md#后续所用的谱截断)用 $|B_R|\le4|S|/T$ 求和，$d_*$ 充分大，得到 (1)。低角部分不逐质量段相加，直接使用不带 $P$ 的整份普通上盖。差式在 $|v|\delta\le1$ 时只须把装置换成 $H(t)(e^{-iv\delta t}-1)$ 并在零频计算，所有固定半范数多出 $O(|v|\delta)$。大于一时用两份上盖。

## 逐层传播

若 $H$ 的支撑与零相距正且在 $b_{H_\delta}$ 的有效部分有 $r-\ell\ge c_*>0$，则对任意 $N$，
$$
   |\langle b_{H_\delta}(v),h(B_R)V_R\rangle|
           \le C_N R^{\theta+1/2}(1+L)^{-N}.                        \tag{6}
$$
这里先取有效正支撑的固定稍大开邻域，使 $r-\ell$ 仍有余量。下文分片可保证这件事。差式也可多乘 $\min(1,|v|\delta)$。

先证多项式版本。$L$ 有界时用 (1)。在其余层，$\ell(r-\ell)\ge c\delta$，由[固定波稿 (4)–(5)](../front/fixed.md#传播及-j-的正整数次幂)，输入支在 $\sqrt{X_0}\ge c'\sqrt\delta$，$X_0$ 为该稿的有界二次读数。此处 (5) 对光滑紧窗仍成立，因为 (5) 的角尾按 $N$ 任意，足以在每个有限次幂上给出所用图域。将 $V_R$ 截在 $\Lambda\le c'\sqrt\delta/4$，代价按假设为 $O_N(\sqrt R(1+L)^{-N})$。对每个固定角幂作固定波稿 (6) 的时间截断，半径取小常数乘 $L$，由 (1) 误差为 $O(R^{\theta+1/2}e^{-cL})$。短传播部分为零。这给 (6)。

对于光滑 $h$，说明怎样保留快速误差。若 $H$ 是二阶 Gevrey，用次数 $n=\lfloor L^{1/32}\rfloor$ 的 Chebyshev 逼近，误差在 $[-d_*,d_*]$ 为任意逆幂。区间外用 (5) 的指数版，能支付 $\exp(C n+C)(1+8j/T)^n$ 和求和。在整个 $h(B_R)$ 上先截短 $V_R$，再对每项按固定波稿 (6) 截时间，总代价 $C R^{\theta+1/2}\exp(-c L+C n\log(2+n))$。若 $H$ 仅光滑，在固定大盒中把它的 Fourier 级数截到频率 $L^{1/8}$，再乘固定二阶 Gevrey 窗，支撑保留上述稍大邻域，在原支撑为一。每个固定阶半范数的误差都是 $O_N((1+L)^{-N})$，按 (1) 的普通上盖支付。对近似窗仍有 (5) 的指数版，因 $|t|>((j/R)L)^{1/4}$ 时，移动的各份 Fourier 核只平移 $O(L^{1/8})$，而系数的绝对值和一致有界。内段只用固定阶快降常数，亦一致。这就给 (6) 的光滑版本。差式的归一装置在 $|v|\delta\le1$ 时仍有统一固定阶半范数。

取一枚固定光滑窗在零附近为一，先切出宽 $R^{-2}$ 的中央层，按 (1) 的差上盖，其费用至多 $C R^{\theta+1/2}|v|R^{-2}$。其外对 $\delta=2^l R^{-2}$ 作光滑单位分解，在固定 $\chi$ 支撑内始终保留 $r-\ell$ 余量。把 $\chi(\delta t)$ 乘入每个固定环窗并不改变固定半范数上盖。由 (6) 差式，余层总费用至多
$$
        C_N R^{\theta+1/2}|v| R^{-2}
                    \sum_{l\ge0}2^l(1+2^{l/2})^{-N}.
$$
固定大尺度部分只需有限个 $\delta\asymp1$ 的窗。得到 (2)。这里未把 $R^{-2}$ 层本身消去。

## 压力测试与去平均

[实际压力波](../isolate/leg.md#实际压力波)给 $\|D_R V_R\|\le C\sqrt R$ 及长度 $R\Lambda\asymp L$ 的 $C\sqrt R(1+L)^c e^{-c'L}$ 上盖。质量窗在 Fourier 时间上截为 $|t|\lesssim L$，用 $\cos(tM/R)$ 的有限速度和其余系数快降即保持所需性质。

最后，取光滑紧支 $h$，记 $W_v=h(B_v)V_v$。对固定波稿 (2) 的两种压力测试，原配对 $\langle b(v),W_v\rangle$ 已有相应的 $O(v^{\theta-1/2})$ 误差。取固定 $\psi$ 使 $\overline{\chi(\ell)}=\int\psi(s)e^{is\ell}ds$，故 $\int\psi=1$。在 $|s|\le R/2$，由该稿最后一节的 $\|D_R\partial_v W_v\|\le C/\sqrt R$，可在 $\psi(s)ds$ 平均里将 $W_{R+s}$ 换成 $W_R$，代价 $O(R^{\theta-1/2})$。其余参数的固定向量配对按两原子管 (3) 给出的 $\|D_R^{-1}b(R+s)\|\le C R^\theta(1+|s|/R)$ 支付，费用任意逆幂小。于是
$$
             \langle b_\chi(R),W_R\rangle
                      =C_X+O(R^{\theta-1/2}),
$$
其中 $C_X$ 按所用测试取[整条角剖面](../front/profile.md)或[远位置剖面](../front/flux.md)的相应常数。应用 (2) 即得固定零频版本。固定多项式 $h$ 先在 $[-d_*,d_*]$ 与一枚光滑紧窗一致，扩大 $d_*$ 覆盖所用的整段，再按 (5) 换回。全程没有要求带质量窗的压力测试有相同的极限数值。

## 范围和版本

所用 Git blob 短号为二次尺度端点层 17dd4da5d1bb、固定波 8a81d2d2fef4、两原子管 fee9bdc034f9、实际压力波 c63f8fbbab2a。这里的 $H$ 不再要求 Gevrey，且可取 $\delta=R^{-2}$。仅有任意固定阶角矩，没有得到 $|S|\asymp R$ 且 $R^2\ell$ 有界部分的消失。
