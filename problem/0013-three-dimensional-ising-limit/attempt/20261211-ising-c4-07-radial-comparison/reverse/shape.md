# 带位置形状的有符号质量支撑

Lacia，ising-c4-07。采用[光面代数 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、[未来角能流 (1)、(6)](../metric/celestial.md)、[归一角测量 (1)–(2)](../metric/shape.md)、[有符号质量轴 (5)](../../20261211-ising-c4-02-entropy/ray/speed.md#带符号的质量轴)和[在标准部分的核验 (3)–(5)](../nulljump/reverse.md#从长度向质量再回到长度)的候选前提。取伸缩不变概率及偶扇区，先用[正质量](../massless/README.md)。按 $2ab=M^2+k^2$ 归一。以下形状支撑不要求 $K_*$ 有限。整锥的非标准部分只在明确的 $E$ 投影处删去。

## 结论

在光面内部空间 $\mathcal K$，以 $\sigma$ 记位置交换测度 $\mu$ 的谱点，即质心零、二阶矩 $\Lambda^2$ 的实轴概率。$\Lambda>0$ 时其归一形状是 $\nu=(x\mapsto x/\Lambda)_*\sigma$。在整锥标准部分的静止标架中，以 $\tau$ 记[天球测量](../metric/shape.md) $\eta$ 的谱点，质心零、方差一。$\eta$ 和 $L$ 强交换。各份形状按二次 Wasserstein 距离 $W_2$ 拓扑使用，$Q_\sigma$ 是分位函数。置
$$
         c(\sigma,\tau)=\int_0^1Q_\sigma(s)Q_\tau(s)\,ds
               =\frac{\Lambda^2+1-W_2(\sigma,\tau)^2}{2}.
$$
同序分位的协方差非负，Cauchy 给上盖 $\Lambda$。$E$ 为标准投影，$C_W,C_+$ 是[有符号轴稿](../nulljump/reverse.md#从长度向质量再回到长度)的两个内部反酉，定义收缩 $U$ 为
$$
  \widehat U f(M)=2^{-1/2}M^{iL}Ef(M),\qquad
  \widehat U f(-M)=-2^{-1/2}M^{iL} C_+ E C_W f(M)\qquad(M>0).
$$
$U$ 是对 $\widehat U$ 用 $e^{-itM}/\sqrt{2\pi}$ 作整线变换。下文 $\Pi_A^\mu,\Pi_B^\eta$ 是两套概率测量的共同谱窗，分别作用于源与输出，未假定在原空间强交换。若
$$
                   C=\sup_{\sigma\in A,\,\tau\in B}c(\sigma,\tau)<\infty ,
$$
则
$$
    \boxed{\qquad
          \mathbf1_{t<-C}\,\Pi_B^\eta\, U\,\Pi_A^\mu=0 .
                 \qquad}                                            \tag{1}
$$
特别若源 $\Lambda\le R$，且 $\Lambda>0$ 时两份单位形状的距离至少为 $d$，就可以取 $C=R(1-d^2/2)$，$0\le d\le\sqrt2$。此处比较的是每个谱点的整份条件概率，保留随机形状，不先对态取一次边际。

相应地，令 $W(\zeta)$ 为 $f\mapsto[r\mapsto r^{iL}(Uf)(-r)]$ 在真长度到 $r>0$ 之间的对数 Fourier 乘子，号如[有符号质量变换 (4) 前](../nulljump/reverse.md#从长度向质量再回到长度)。对任意两个归一形状 Borel 集 $A,B$，若 $d=\inf_{\nu\in A,\tau\in B}W_2(\nu,\tau)$，则有
$$
  \boxed{\qquad
      \|\Pi_B^\eta W(\zeta)\Pi_A^\nu\|
                \le(1-d^2/2)^{\Im\zeta}
                \le e^{-d^2\Im\zeta/2},\qquad \Im\zeta>0 .
     \qquad}                                                       \tag{2}
$$
这给[高频形状极限](../metric/shape.md)以外的一份算子范数上盖，对输入、输出的全部重数同时成立。


## 由两张切口消掉两个相位

取实光滑严格凸 $g$，$g''$ 有严格正常数下盖，且在充分远处同一正二次多项式给出两尾。记 $g^*(z)=\sup_y(zy-g(y))$。于是 $g^*$ 也有同样性质，$-g^*$ 可作为[未来角切口](../metric/celestial.md#结论)。用 $Y=i\partial_k$，有
$$
 \begin{aligned}
     H_g&=b\int g(Y+x)\,\sigma(dx),\\
     \mathcal A(g^*)&=b\int g^*(k/b+(M/b)y)\,\tau(dy).
 \end{aligned}
$$
$W_g$ 是 $u<0$ 侧光面剖面区域，$O_h$ 是 $\ell_z(x)=v-zy+uz^2/2\ge h(z)$ 的共同开内核。由
$$
       g(y')\ge zy'-g^*(z),\qquad
       \sup_{y'}\left(zy'+\frac{(y-y')^2}{2u}\right)
                       =zy-u z^2/2\quad (u<0)
$$
得到 $W_g\subset O_{-g^*}$。以 $K(W)$ 表右楔闭实空间，$K_+^{\rm s}$ 表未来锥的标准实空间。故
$$
         e^{i\mathcal A(g^*)} E e^{iH_g} K(W)
                                        \ \subset\ K_+^{\rm s}.     \tag{3}
$$
这里先用 $e^{iH_g}K(W)=K(W_g)$，再用角切口代数及其共同真空支撑，故不需要 $E$ 保持 $K(W)$。

先令源窗满足 $\Lambda\le R$ 和 $\sigma(g)\le A_0$，目标满足 $\tau(g^*)\le B_0$。取 $C_W f=f$ 的源内波。$C_W$ 保持源窗，因为 $J_W H_gJ_W=H_g$ 对一切实剖面成立，且反酉和横动量反射合起来保持 $Y$。取实光滑紧窗 $\varphi$ 支在 $|y|\le\delta$，$\widehat\varphi(k)=\int e^{-iky}\varphi(y)dy$。另取 $G(b)=\int e^{ibv}\gamma(v)dv$，$\gamma$ 为正半轴内实光滑紧窗、积分零。在 $Y$ 表示，$|Y|\le\delta$ 上
$$
            \sigma(g(Y+\cdot))\le A_0+C_g(1+R)\delta=:A_\delta
                                \qquad(0<\delta\le1).
$$
于是
$$
                e^{ib A_\delta-iH_g}G(b)\widehat\varphi(k) f
                                                   \in K(W).
$$
确实 $G(b)\widehat\varphi(k)f$ 由楔模推进半圈满足实条件。额外相位是在共同 $Y,\sigma$ 谱片上按非负量沿 $v$ 正向平移，实谱片约化楔模共轭及模群。用简单函数逼近即可。这一步是[02 楔内先消去长度](../../20261211-ising-c4-02-entropy/ray/reverse.md#在楔内先消去长度)的剖面版本。

代入 (3)，先消去 $H_g$，再投 $E$。固定速度 $b=cM,\ k=dM$，$c>0$。按[整锥质量坐标](../../20261211-ising-c4-02-entropy/ray/speed.md#用整锥模群平凡化正质量谱)，所得整线函数在正半边是
$$
        \sqrt M\, M^{iL} Ef(M)\, G(cM)\widehat\varphi(dM)
       \exp\!\left(icM\left[A_\delta+
                         \eta\left(g^*((d+\cdot)/c)\right)\right]\right)
                                                                    \tag{4}
$$
且负半边由 $-iC_+$ 镜射，逆 Fourier 支在非负半轴。因 $C_+LC_+=-L$ 且 $C_+$ 保持 $\eta$，负半边将 $G,\widehat\varphi$ 和末相位按有号质量读取，首段换为 $-i\sqrt M\,M^{iL}C_+ Ef(M)$。严格地，此式先对几乎处处的速度成立。$g^*$ 至多二次增长，$\tau$ 方差一，故对 $c$ 在正紧段、$d$ 在紧段的目标相位按谱点连续，模为一。用 $f$ 的二次可积性配迅降测试，得到温和分布下的连续性，所以可取 $c=1,d=0$。


在 $c=1,d=0$ 取 $\int\varphi=1$，把输出投到 $\Pi_B^\eta$，再乘 $e^{iM(B_0-\eta(g^*))}$，$M$ 此处按整轴带号。最后一个相位在各谱片上沿非负时间平移，不改变支撑下界。对固定 $G$ 可在二次范数中用简单谱逼近。故总偏移只剩 $A_\delta+B_0$。令 $\delta\downarrow0$，再令 $G\to1$，第二步用[02 的零均值逼近](../../20261211-ising-c4-02-entropy/ray/reverse.md#在楔内先消去长度)，先将负的补偿窗送往无穷再把正窗缩向零。复波用 $C_W$ 的实虚分解，负质量首段的 $C_+E$ 改为 $C_+ E C_W$。最后按[同端有符号轴 (5) 后](../../20261211-ising-c4-02-entropy/ray/speed.md#带符号的质量轴)乘 $(\epsilon-iM)^{-1/2}/\sqrt2$，再送 $\epsilon\downarrow0$，去掉同一个单位相位。由此
$$
            \mathbf1_{t<-A_0-B_0}\,\Pi_B^\eta U\Pi_A^\mu=0 .        \tag{5}
$$

## 从凸函数到全部谱点

对实轴上二阶矩有限的概率有
$$
        c(\sigma,\tau)=\inf_g \{\sigma(g)+\tau(g^*)\},               \tag{6}
$$
$g$ 可限于上节的类。给出适配这里增长条件的证明。由 $xy\le g(x)+g^*(y)$，右边至少为同序分位乘积积分。两份支撑有限时，同序分位配对的有限点表 $(x_i,y_i)$ 满足 $x_i<x_j$ 时 $y_i\le y_j$，可取凸分段线性函数使 $y_i\in\partial g(x_i)$，例如相邻不同横点之间取前一横点对应的最大斜率。则全部配对同时取等。以此也得一维平方距离的最优耦合公式，有限支撑后用二次范数逼近一般分位即可。

为明确逼近，先截两份分位到 $[-R,R]$ 再单调量化，$R\ge1$。取上述 $g(0)=0$，在 $[-R,R]$ 上斜率在 $[-R,R]$，两端补斜率 $\pm R$，外部用 $x^2/2+c_\pm$ 连续接上，$|c_\pm|\le2 R^2$。故 $|g(x)|+|g^*(x)|\le C(R^2+x^2)$，且在内段 $g,g^*$ 的 Lipschitz 常数不超过 $R$。为让两个尾常数相同，在 $L R\le |x|\le2 L R$ 光滑地把 $c_\pm$ 截为零，$L$ 取充分大常数。因二阶误差至多 $C/L^2$，保持凸性，对内段的共轭值没有影响。再作窄光滑偶卷积，混入任意小正比例的 $x^2/2$。在固定内段上两函数与各自的共轭均可任意一致逼近，因对偶最优点在固定有界段内。此构造保持统一二次上盖。取量化步长 $o(R^{-1})$，内段误差任意小，两份外尾误差至多固定常数乘相应二阶矩尾，故得 (6)。

对有界长度的紧谱点集 $A,B$，$W_2$ 拓扑下 $\sigma(g),\tau(g^*)$ 连续。取 $\epsilon>0$，按 (6) 对每对谱点取开矩形邻域，使其上两上确界之和不超过 $C+\epsilon$。取有限子覆盖，把两边分别按各开集组成的有限布尔代数分割。每个小矩形都落在某个覆盖矩形中，于是 (5) 逐片给 $t<-C-\epsilon$ 的消失。令 $\epsilon\downarrow0$。对一般 Borel 窗，二阶矩有限的实概率按分位嵌入可分的 $L^2(0,1)$，像是非降函数闭锥，质心和二阶矩约束也是闭条件。在给定的两侧向量上以谱概率的紧内逼近即可去掉紧性，先截去 $\Lambda$ 的大端，再用收缩性传递。证明 (1)。

在 $\Lambda>0$ 写 $\sigma=(x\mapsto\Lambda x)_*\nu$。由 $c(\sigma,\tau)=\Lambda(1-W_2(\nu,\tau)^2/2)$，当单位形状相距至少 $d$ 时，负时间半边给 $r=-t\le (1-d^2/2)R$。$r^{iL}$ 不改变 $\Pi_B^\eta$。将输出伸缩 $r\mapsto r/(1-d^2/2)$ 后，仍为上长度支撑不增的收缩，故由[半轴谱乘子](../../20261211-ising-c4-02-entropy/loss/symbol.md#构造)其对数乘子在上半平面收缩。其值为
$$
             (1-d^2/2)^{i\zeta}\,\Pi_B^\eta W(\zeta)\Pi_A^\nu ,
$$
先在实轴由伸缩给出，再以有界延拓的唯一性乘回 $(1-d^2/2)^{-i\zeta}$。即得 (2)，$d=\sqrt2$ 直接由负时间半边消失。

(1) 只在有符号质量轴上。单独切去负质量会失去严格的时间支撑。$W(\zeta)$ 的实轴边界也不能直接代入 (2) 取得小量。
