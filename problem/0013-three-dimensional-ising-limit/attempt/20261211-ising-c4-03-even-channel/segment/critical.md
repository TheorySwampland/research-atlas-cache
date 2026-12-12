# 窄横窗在五分之六阶壳上的临界消项

本端 ising-03，Lacia。2026-12-12 UTC。固定任一实际切线的单位中心窗。使用 08 [移频壳 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)、[法向分部](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md)、[纯奇异 (1)](../../20261211-ising-c4-08-even-spectrum/normal/singular.md)、[应力从属及能量 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/operator.md)，02 [有限窗 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)，07 [有限传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)及各自的候选上游。所用本机 Git blob 依次为 b18ef61c、fdffd52f、0624f7c8、f0ebc07f、49d4cf4c、8fe56ada。只在同一增广网和有这些输入的扇区中使用。下文在高法向能量处保留了两份真空代表之差，**没有**把该差对任意软光向向量的算子范数当成小量。

## 结论

取 $a,b,-k$ 为三份平移生成元，$K_*^2=2ab=M^2+k^2$。$H_f=b G_f$，$G_f=\rho(f)$ 读带外部质心的完整位置概率。令 $x=A\Omega=D'\Omega$ 为壳稿中固定宽度推进 Gaussian 后的右楔测试，$A\in\mathcal N$，$D'\in\mathcal N'$，$\mathcal N$ 为右楔代数。记 $R_x=D'-A$。在 $b$ 正紧带 $I$ 上令 $z=\mathbf1_I(b)x$。允许取这些 $z$ 的有限复张成。固定 $\psi\in C_c^\infty(\mathbb R)$、固定有界区间 $J$ 和 $\vartheta\in C_c^\infty(0,\infty)$，置
$$
       f_{p,c}(y)=\psi(p(y-c)),\qquad
       V_{p,c}=p\,\vartheta(a/p^3) H_{f_{p,c}}x .
$$
则
$$
 \boxed{\qquad
     \lim_{p\to\infty}\int_J
            \|\mathbf1_I(b)V_{p,c}\|^2dc=0 .
       \qquad}                                                       \tag{1}
$$
事实上对于任意实非负紧支光滑 $h$，写
$$
                  L_{p,c}=p H_{h(p(\,\cdot-c))}.
$$
有
$$
 \boxed{\qquad
   \lim_{D\to\infty}\limsup_{p\to\infty}
       \sup_{c\in J}\|\mathbf1_{\{L_{p,c}>D\}}V_{p,c}\|=0 .
       \qquad}                                                       \tag{2}
$$
这里不投 $b$ 带。最后证明 (1) 时再选 $h$ 在 $\psi$ 的支撑邻域为一，并用纯奇异性排除其余小 $L_{p,c}$ 部分。壳稿的直接上盖在 (1) 中只给有界性。

## 以移频差表示壳

置 $\delta=p^{-3}$。在 08 壳稿的记号中取法窗 $\lambda=\rho_0''$，$\rho_0$ 为积分一的 Gevrey 紧窗，支撑充分靠近零，使正号 Fourier 变换 $\widehat\lambda$ 在 $\vartheta$ 的支撑上无零点。取 $\chi=\vartheta/\widehat\lambda$，离开所需紧段补零。沿用
$$
  V_\delta(f)=\delta^{-3/4}\vartheta(\delta a)H_f x,\qquad
     W_\delta(g)=\chi(\delta a) j_\delta(g),\qquad Z_N=N/a ,
$$
其中 $N$ 是保持 $v$ 的零旋转，在 $a=0$ 时 $Z_N$ 补零。这里 $v$ 表纵向坐标。由 08 壳稿 (2)，
$$
                 V_\delta(f)=R_x W_\delta(f'')+O(\delta^{1/4})       \tag{3}
$$
对该稿分频所用的横窗族成立。下文只用固定紧支、二阶 Sobolev 范数一致有界、各固定阶导数至多付 $\delta$ 固定逆幂的族。$c\in J$ 只在有界集变化。另用
$$
     \|W_\delta(g)\|\le C\delta^{-1/4}\|g\|_2,\qquad
     \|\sqrt a H_f x\|\le C_x(\|f'\|_2+\|f\|_\infty).
$$

固定 $L\ge 3$，取 $l=Lp$，$\beta$ 为支在 $(-1,1)$、近零为一的固定光滑窗。先取 $f=p^{-3/2} f_{p,c}$，则 $V_{p,c}=p^{1/4}V_\delta(f)$。横向变换用负号，令
$$
       r_0=\beta(3D_y/l)f,\qquad g=r_0'',\qquad
       \widehat r_1(k)=-k^{-2}\widehat g(k-l),\qquad D_y=-i\partial_y .
$$
因此 $r_1''=e^{ily}g$。由 $\|f''\|_2=\|\psi''\|_2$，对 $r_1$ 与 $f-r_0$ 均有
$\|\,\cdot\,\|_2\le C l^{-2}$、$\|(\,\cdot\,)'\|_2\le C l^{-1}$、$\|\,\cdot\,\|_\infty\le C l^{-3/2}$。在 $J$ 的一个固定正邻域外，两份原函数 $r_0,r_1$ 各固定阶的尾在一致范数及二次范数中都是 $O_{L,n}(p^{-n})$，任意 $n$。这是壳稿同一分频原函数的卷积估计，亦可直接按 $p(y-c)$ 读为两枚固定的 Schwartz 函数乘 $p^{-3/2}$ 和单位相位。故在 (3) 内先用固定紧窗再去掉，误差任意逆幂。由 $\vartheta$ 支在离零紧段，
$$
     p^{1/4}\big(\|V_\delta(f-r_0)\|+\|V_\delta(r_1)\|\big)
                            \le C p/l=C/L .
$$
常数与 $L$ 无关。

把 $e^{-il Z_N}$ 乘在第二份移频式左侧，使用 08 [壳稿 (3) 中的算子换位](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#真空波的一致平移模)。这里只移动 $R_x$，**不**对真空波的平移差直接取小量。换位误差乘 $p^{1/4}$ 后至多
$$
      C_{L,J}p^{1/4}
           \left(\delta^{1/4}+\delta^{3/4}(1+l)\right)=o(1).
$$
具体先从 $W_\delta(e^{ily}g)$ 删去 $M<1$，此段范数至多 $C\delta^{1/4}\|g\|_2$。其余在 $Z_N$ 一阶图中至多 $C\delta^{-1/4}(\|g\|_2+\|y g\|_2)$，此上盖不受调制影响。对高 $a$ 端按 $[Z_N,R_x]=a^{-1}([N,R_x]-[a,R_x] Z_N)$ 作 Duhamel 积分，低端用 $[a,R_x]$ 的隔带界即可。于是，令
$$
     \Psi_{p,c,L}=p^{1/4}\big(W_\delta(g)-
                        e^{-ilZ_N}W_\delta(e^{ily}g)\big),
$$
由两次 (3) 得
$$
        \boxed{\quad
        \limsup_{p\to\infty}\sup_{c\in J}
                   \|V_{p,c}-R_x\Psi_{p,c,L}\|\le C/L .
              \quad}                                                \tag{4}
$$

## 换单位后的真空应力波

使用 08 壳稿的适配标架，外变量 $a,k$，内部质量 $M$，平移 $e^{il Z_N}$ 把 $k$ 换成 $k-l$。在三个应力标签上分别写
$$
  Q_\delta(a,M,k)=m_\delta(b)
         \frac{M^2 U+Mk V+k^2 W}{M^2+k^2},\qquad
       m_\delta(b)=b\int e^{ibv}\theta(v/\delta)\zeta(\delta v)\,dv .
$$
$U,V,W$ 是常数系数，$\theta$ 为零到一阶跃。这里 $\widehat g(k)=p^{-1/2} e^{-ikc}\widehat G_L(k/p)$，其中 $\widehat G_L(t)=\beta(3t/L)\widehat{\psi''}(t)$。忽略固定归一因子，$\Psi_{p,c,L}$ 的各行等于
$$
  p^{-1} e^{-ikc}\chi(a/p^3)(a/p^3)\widehat\rho_0(a/p^3)
       \widehat G_L(k/p)
       \left[ Q_\delta(a,M,k)-Q_\delta(a,M,k+l)\right].             \tag{5}
$$
第二项的横向相位与第一项完全相同，因为是在 $e^{ily}g$ 上再作反向平移。差的绝对值至多 $C\min(1,l/M)$，由 $|Q_\delta|\lesssim1$ 和 $|\partial_k Q_\delta|\lesssim 1/M$。

先将横向中心移回零，再按
$$
          a'=a/p^3,\qquad b'=p b,\qquad
                 k'=k/p,\qquad M'=M/p
$$
换单位。这是长度单位 $1/p$ 配一次推进，保持原点楔和反楔。按 02 有限窗稿，原来的单位中心窗换为平移过的单位窗，并未使用其中任何单枚切线有伸缩律。原测度 $da\,dk\,d\rho_j(M)/a$ 换成新单位的同式乘 $p^2$，向量的 $p^{-1}$ 正好消去。所用静止轴以 $a$ 为适配动量，纵向推进保持它的标签。同一个换元把 $L_{p,c}$ 搬为新单位中的 $H_h$，因为完整位置变成 $p(y-c)$。

对任意固定 $L$，在新单位下，(5) 可用紧含开未来类时锥的有限行光滑紧支应力波逼近，精度一致于原中心窗及 $c$，并对所有充分大的 $p$ 成立。证明如下。

* $a'$ 在固定正紧带，$k'$ 在依赖 $L$ 的紧带。对 $M'<\epsilon$ 及 $M'>D$，在新单位中由 $\min(1,L/M')$ 及有限窗质量上盖，平方误差至多 $C_L(\epsilon+D^{-1})$。可作光滑截断。
* 余下部分 $b'=(M'^2+k'^2)/(2a')$ 有共同正下界与有限上盖，$k'$ 换成 $k'+L$ 后亦然。$m_\delta(b'/p)$ 一致趋于同一常数。确实分部一次后，阶跃导数部分的频率 $\delta b'/p$ 趋零，另一部分的频率 $b'/(p\delta)$ 趋无穷。因而在固定的光滑截带上，(5) 搬回后的三份标量系数趋于固定光滑函数，按质量上盖给范数逼近。
* 在开类时锥内，三份适配标签可用物理应力分量的光滑线性组合表示。只需用适配静止轴作张量投影，再除以 $M'^2$，见 08 [三类质量波](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)及壳稿的换轴。故紧带后可以用固定 Schwartz 时空窗的应力真空波读取，不在零质量处作除法。

## 两楔的统一逼近

在任一给定的非空开菱形 $O$ 内，可将上述每枚固定 Schwartz 时空窗的应力真空波，按所有平移后的单位中心窗共同的误差，逼近为 $T(F)\Omega$，其中 $F$ 光滑紧支于 $O$，允许复值。这里用的是共同的**上盖**。具体在 $da'\,dk'\,dM'/a'$ 参考测度和三份标签中，真空应力映射从 Schwartz 时空窗连续到二次空间，因张量系数至多为 $C(a'+b')^2$，质量积分的零端与大端均收敛。零端可用 $M',k'=O(\sqrt{a'})$ 的局部盒及 $b'=(M'^2+k'^2)/(2a')$ 直接积分，大端用迅降。该参考空间允许把实际不存在的标签也保留作上盖。若一枚参考二次向量与 $O$ 内所有应力波正交，则以它配应力点波给一份正能量温和分布，在 $O$ 消失，故到处消失。具体以支在 $O$ 内的尝试窗沿任意未来类时方向平移，所得标量函数有半平面全纯延拓、实边连续，在零附近为零，故整条实线为零。对已经得到的开集重复，可沿三条线性无关的类时方向走到整个时空。因此该参考空间的闭张成确有上述逼近。由 02 有限窗稿 (3) 的有界质量密度把它送到全部实际单位窗。参考波及其逼近均用同一枚测试，绝无单截面密度假设。

现在对每个 $\epsilon>0$，在新单位的两楔各取一枚内菱形。固定 $L$ 后，可在两侧分别选有界算子 $C_+,C_-$，从属于各自楔，满足
$$
    \|C_\pm\Omega-\Psi'\|\le\epsilon,\qquad
    \|C_\pm\|+\|[H_h,C_\pm]\|\le C_{\epsilon,L,h},
                                                                    \tag{6}
$$
其中 $\Psi'$ 为搬运后的 $\Psi_{p,c,L}$，常数对所有充分大的 $p$、$c\in J$ 一致。上述应力逼近先做到 $\epsilon/3$。其后对固定的紧支 $F$ 分实虚，用从属闭包 $T$ 的极分解 $T=U|T|$，以 $U\min(|T|,n)$ 逼近。真空误差至多 $n^{-1}\||T|^2\Omega\|$，后者的范数因 $T$ 是实对称应力的闭包、保持公共能量光滑域而等于 $\|T^2\Omega\|$，由 08 应力能量界一致控制。故可用固定 $n$ 将误差再控制到 $\epsilon/3$。

最后对有界代表取小区间上的平滑概率平均，正楔用 $\operatorname{Ad}e^{it H_h}$、反楔用 $\operatorname{Ad}e^{-it H_h}$，$t\ge0$。两者均保持相应楔的包含，由 $h\ge0$。在真空向量上，先按酉性用极截断前的紧应力波比较，再用 $\|H_h T(F)\Omega\|\le\|h\|_\infty\|b' T(F)\Omega\|$ 的统一上盖。因此取足够小的固定平均宽度即可达到总精度。导数转移到概率核给 (6) 的有界交换子。这里两枚代表只须分别逼近同一波，无须它们相等，也没有给原真空波的某个精确有界代表。

将二者搬回，仍记为 $C_\pm$。有 $C_+\in\mathcal N,\ C_-\in\mathcal N'$ 且 (6) 中 $H_h,\Psi'$ 分别换为 $L_{p,c},\Psi_{p,c,L}$。因 $A\Omega=D'\Omega=x$，
$$
       \|R_x\Psi_{p,c,L}-(C_+-C_-)x\|
                           \le(\|A\|+\|D'\|)\epsilon .               \tag{7}
$$
这是两次有界算子的楔交换。对固定 $x$，有
$$
                 \sup_{p\ge2,\,c\in J}\langle x,L_{p,c}x\rangle<\infty.
$$
确实逐内部谱点以 $Y$ 变量的 $H^1$ 范数控制 $\sqrt b\,x$ 的平方密度上确界，对 $p h(p(Y+\cdot-c))$ 按 $Y$ 积分只付 $\|h\|_1$，其余上盖为 $C(\|\sqrt b\,x\|^2+\|k\sqrt b\,x\|^2)$。由此 $C_\pm x$ 在 $L_{p,c}$ 上有一致紧性。输入的 $L_{p,c}>D/2$ 部分用一阶矩，另一段到 $L_{p,c}>D$ 的算子范数至多 $2\|[L_{p,c},C_\pm]\|/D$，由隔带指数积分得出。结合 (7)，先固定 $L,\epsilon$，令 $p$ 趋大后 $D\to\infty$，再送 $\epsilon\downarrow0$，由 (4) 送 $L\to\infty$，证得 (2)。

## 小局部荷的有限传播

取 $h$ 为光滑紧支实窗的平方，且在 $\operatorname{supp}\psi$ 的固定正邻域为一。记 $h_c(y)=h(p(y-c))$，令
$$
                F=\sqrt{pG_{h_c}} .
$$
在 $b$ 正紧带上，$F$ 对 $K_*$ 的传播速度至多 $C_h p^{3/2}$。确实用剖面速度等号和 $|h'|^2\le C_h h$，先取 $F_\epsilon=(pG_{h_c}+\epsilon)^{1/2}$，有 $\Gamma(F_\epsilon,F_\epsilon)\le C_h p^3$。由 07 有限传播稿 (3)，再去掉 $\epsilon$ 即得结论。对 $b\in I$，
$$
         \vartheta(a/p^3)=
                \int k_b(t)\cos(t K_*/p^{3/2})\,dt ,
$$
$k_b$ 为偶紧支光滑函数 $u\mapsto\vartheta(u^2/(2b))$ 的 Fourier 原像，按 $b$ 一致迅降。记 $D>0$。在 $L_{p,c}\le D$ 的输出带，$F\le\sqrt{D/\inf I}$，因此每个 $t$ 的输入只需取
$$
           p G_{h_c}\le D_t,\qquad
               D_t=\big(\sqrt{D/\inf I}+C_h|t|+1\big)^2 .
$$
这里 $G_{h_c}$ 与 $b$ 强对易。对每个固定 $t$，
$$
  \int_J\|\mathbf1_{\{pG_{h_c}\le D_t\}}\,
                                  p H_{f_{p,c}} z\|^2dc\to0 .      \tag{8}
$$
证明在 $\rho$ 的共同谱上。因 $|\psi|\le C h$，指标内有
$p^2|G_{f_{p,c}}|^2\le C D_t p\,G_{|f_{p,c}|}$。展开右边的位置积分，令 $u=p(y-c)$，$y$ 由 $\rho$ 取样。若 $u\in\operatorname{supp}\psi$，则 $pG_{h_c}\ge p\rho([y-\epsilon_0/p,y+\epsilon_0/p])$，其中 $\epsilon_0>0$ 固定。08 纯奇异结论和测度微分给出该下界对 $\rho$ 几乎每个 $y$ 趋于无穷，亦见[小球密度 (1)](density.md)。故指标趋零，支配收敛得 (8)，而其左边全程受 $C_z D_t$ 控制。由 $k_b$ 一致迅降及 Minkowski 不等式，这也给出 (1) 在 $L_{p,c}\le D$ 内的结论。大端用 (2)，证毕。

**边界。** (2) 使用了与 $p$ 一同换单位的真空应力波。此处没有得到 $\|R_x\mathbf1_{b\le1/p}\|\to0$。上面的双侧逼近只对 (5) 及其固定精度的紧谱近似有效，精度代价未量化。进一步的任意横频与内部质量推论见[临界质量稿](threshold.md)。
