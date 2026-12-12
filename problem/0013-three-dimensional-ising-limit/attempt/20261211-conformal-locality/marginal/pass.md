# 两份格面算子经过中间切缝

Lacia。固定一枚实际切线，取[薄环 (1)–(6)](gate.md)的几何及[切缝支撑 (1)](slit.md)。使用 07 [平面加性 (1)][slice]、[面核 (1)–(3)][kernel]、[有界提升][local]、t16v [投影 (1)–(4)][projection]、t16x [中间因子 (2)][factor]、08 [剖面 (1)–(2)][profile]和各自候选输入。这里先在每一份宏观切线上把格距送至零。$R\ge10$ 及 $0<\delta<10^{-4}$ 在这一步固定。

## 区域与结论

此处 $x,y$ 是宏观面坐标，光坐标为 $(t-x)/\sqrt2,(t+x)/\sqrt2$，轴向单位向量记作 $e_u,e_v$。$W_f$ 是切口剖面 $f$ 的右楔，$W_0$ 为普通右楔。在两份真空空间上设
$$
   W_*=-e_u+R^{-2}e_v+W_{y^2},\qquad
   f(y)=y^2/100-1,\qquad
   \mathcal L=1\otimes\mathcal M(W_*),\qquad
   \mathcal N=\mathcal M(W_0)\bar\otimes\mathcal M(W_f).
$$
有 $W_*\subset W_f$。事实上对 $u<-1$，右楔条件中的二次几何项是 $(y-s)^2/(-2u)$；从棱 $-1$ 改到零要减小此项，不能只比较两剖面。直接用
$$
 \sup_s\{c s^2-(y-s)^2/(2d)\}=c y^2/(1-2cd)
                        \quad(0<2cd<1).
$$
在 $W_*$ 中 $-3/2<u<-1$，右侧的下界为 $R^{-2}+y^2/(1+2(u+1))$，严格盖住 $f$ 所需的 $-1+y^2/(100+2u)$。故 $\mathcal L\subset\mathcal N$。

承接薄环稿中 $U,M,V$ 和 $u,m,v$ 三块记录的记法。写 $\Omega$ 为两份真空的积，$s$ 对换两副本的整块 $U$，$D=\sqrt{K(su,v)/K(u,v)}$。对任意 $A\in\mathcal L$ 存在 $\Phi(A)\in\mathcal N$，$\|\Phi(A)\|\le\|A\|$，对一切二次可积的 $F=F(u,v)$ 同时满足
$$
 \boxed{\quad
   |\langle F,\Phi(A)\Omega\rangle
            -\langle D F(su,v),A D\Omega\rangle|
             \le C\delta^\nu \|F\|_2\|A\| .
         \quad}                                                       \tag{1}
$$
$C$ 不依赖 $R,\delta$，也不含 $D$ 的上确界。内积右线性。另有对偶读法，任取 $B\in\mathcal N'$、$\|B\|\le1$，
$$
 \boxed{\quad
   \|B D F(su,v)\|\le
      \|F-A\Omega\|+\|A\|\,\|BD\Omega\|
                  +C\delta^\nu(\|F\|_2+\|A\|) .
       \quad}                                                         \tag{2}
$$
此式是 03 的交换次序。两式分别对应先右和先左。

## 两个控制区

取薄环稿的左右格门 $T_-,T_+$。存在两个有界开直角区域 $D_-,D_+$，将各自格门的支撑包在内部，并满足在时间零面上
$$
      \overline{D_-}\subset W_*',\qquad
      \overline{D_+}\subset W_0\cap W_f .
$$
两者的交还包含[折线 (2)](gate.md#切口)的一枚开邻域 $J$，在两个穿出端可覆盖半径 $10^{-4}$ 的小盒。事实上左侧在 $x\le0$ 处自动满足 $u>-1,\ v<R^{-2}+y^2/(3+2u)$。对于正 $x$，在 $|y|<0.49$ 可要求 $x<1/(2R^2)$，在 $|y|\ge0.49$ 可放至 $x<0.02$，涵盖所有左门的控制资料。右门的全部支撑有 $x>0$ 且在半宽 $2$ 以内，故包含在右述两个区域中。中间切缝的两端有固定余量，接近 $y=0$ 时宽度允许依赖 $R$。相应的紧包络和 $J$ 可在格距充分小时固定下来。这样 $A$ 与 $D_-$ 的两份面代数对易，$B$ 与 $D_+$ 的两份面代数对易。以下只用这些面域条件和 $[A,B]=0$。

## 向格面提升交换子元

若 $Z$ 与某个有界开直角区 $D_0$ 的面代数对易，给 $D_1\Subset D_0$，则可在实现切线的原格列上选 $\widehat Z_h$ 满足
$$
  \|\widehat Z_h\|\le\|Z\|,\qquad
  \widehat Z_h\text{ 作用在 }D_1\text{ 以外},\qquad
  \widehat Z_h,\widehat Z_h^*\text{ 在强收敛副本上给出 } Z,Z^* .      \tag{3}
$$
第二个条件指与 $D_1$ 全部格面矩阵逐项对易。给出细节，避免把抽象强逼近误当成格上精确对易。

取 $D_1\Subset W\Subset W'\Subset D_0$，记 $w,e,c$ 分别为 $W,W'\setminus W,(W')^c$ 的面记录。以条件联合密度平方根变换到
$$
    \int^\oplus L^2(\pi(dw\mid e))\otimes
                      L^2(\pi(dc\mid e))\,\pi(de).
$$
因两组正距，密度及逆有界。由平面加性及中间因子稿 (2) 的同一证明，$Z$ 为 $1\otimes Z_e$ 的直积分。确实 $w,e$ 乘法和以 $W'$ 为参考的 $w$ 更新给出第一因子的全部可测矩阵单位。直角片可用有限矩形组合，或用平面加性中先分小片再消缝的同一论证。格面亦有这份表示。底变量乘法与第二因子上按 $e$ 可测的有限秩矩阵，能在强星拓扑以共同界逼近 $Z$。可先用有界片迹柱函数作输入和输出，在每份 $e$ 上取常数投影及两侧乘法，再强闭包。常数投影在原坐标恰为
$$
         r^{-1/2}E[r^{-1/2}\,\cdot\mid w,e],\qquad
            r=\frac{d\pi(dw,dc\mid e)}
                     {d(\pi(dw\mid e)\otimes\pi(dc\mid e))}.
$$
它在计数测度下是按 $e$ 控制的 $c$ 条件平方根向量上的投影，与全部 $w$ 矩阵对易。条件密度 $r$ 用投影稿 (2) 及面核稿 (2)，条件期望用[片迹 (2)][piece]，故这些算子及伴随在强收敛副本上传递。外端 $c$ 可无界，因为只给定有界的 $(w,e)$，$r$ 仍是有界内片相对整个外部的条件比。取范数截断再对角逼近如 07 提升稿，得 (3)。两副本用同一证明。无限外部上只需要局域矩阵的交换子，并未取无限计数测度。

## 仅在切缝的作用支撑内换序

以 $\iota$ 表连续面 Hilbert 空间到格面 Hilbert 超积的强收敛嵌入，记 $P=P_J$ 为切缝稿的作用支撑。对 $A,B$ 分别用 (3) 留足支撑余量，得 $\widehat A,\widehat B$，下文的门和提升均已取格面超积。则
$$
 \begin{gathered}
   [\widehat A,T_-]=0,\quad [\widehat B,T_+]=0,\quad
   [\widehat A,P]=[\widehat B,P]=0,\qquad
   [\widehat A,\widehat B]P=0 .                                     \tag{4}
 \end{gathered}
$$
前两式为逐格对易。对其余各式，$P$ 包含强收敛副本。两提升及其伴随保持这个副本，又都与 $J$ 中任意一致有界格面矩阵列对易，故保持 $P$ 的像。两提升的交换子在强收敛副本为零，在其上乘任一 $J$ 内矩阵列后仍为零，按定义得到最后一式。没有要求格上两提升彼此精确对易。

定义
$$
                  \Phi(A)=\iota^*T_+^* P\widehat A P T_+\iota .
$$
对每个 $B\in\mathcal N'$ 可分别选 (3) 的提升，不要求线性选择。由 (4) 及 $\widehat B\iota=\iota B$ 和伴随等式，$\Phi(A)$ 与所有 $B$ 对易，故在 $\mathcal N$。右腿用[切缝 (1)](slit.md)，在所需配对中去掉两个 $P$ 只付 $C\delta^\nu\|A\|\|F\|$，因为 $P$ 与 $\widehat A$ 对易，只损失 $(1-P)T_+\iota\Omega$。再在两槽同时乘 $T_-$，与 $\widehat A$ 对易。用[两步 (5)–(6)](gate.md#一步操作)，把两槽送回 $\iota(D F(su,v))$ 与 $\iota(D\Omega)$。两次换腿用普通范数，乘子的等距式 $\|D F(su,v)\|=\|F\|$ 支付整个代价，得 (1)。

为得 (2)，先换 $D F(su,v)$ 为 $T_+T_-\iota F$，再换 $\iota F$ 为 $\widehat A\iota\Omega$。由 (4)，
$$
 \begin{aligned}
       \|\widehat B T_+T_-\widehat A\iota\Omega\|
          &=\|\widehat B\widehat A T_-\iota\Omega\|\\
          &\le\|A\|\|\widehat B T_-\iota\Omega\|
                      +2\|A\|\|(1-P)T_-\iota\Omega\|\\
          &\le\|A\|\|B D\Omega\|+C\|A\|\delta^\nu .
 \end{aligned}
$$
首行用 $T_+$ 的酉性和两条格上对易，末行向左补回 $T_+$，用切缝稿及两步式。合并即得。

## 两份输出取同一曲率

固定 $c>0$，取 $C>c$、$d>0$ 使 $c<C/(1+2Cd)$，另取 $q>0$。以下改用
$$
 \begin{aligned}
   W_*&=-d e_u+q R^{-2} e_v+W_{C y^2},\\
   \mathcal N&=\mathcal M(W_{c y^2})\bar\otimes
                                \mathcal M(W_{c y^2}).
 \end{aligned}                                                       \tag{5}
$$
(1)–(4) 仍成立，取固定的较小方块半径 $r$，环宽 $\delta r$。常数可依赖 $C,c,d,q,r$，但不依赖 $R$ 和 $\delta$。在 (1) 中**同一** $\Phi$ 对 $A^*$ 成立且 $\Phi(A^*)=\Phi(A)^*$，因可直接取 $\widehat A^*$。

核对几何。在 $u<-d$，$W_*$ 的下盖
$q/R^2+y^2/(C^{-1}+2d+2u)$ 只在分母为正的段使用，并严格盖住 $y^2/(c^{-1}+2u)$。故仍有代数包含。取 $c<c_1<c_2<C/(1+2Cd)$。取 $r>0$ 足够小使 $2r<d/2$，且在 $|x|,|y|\le 2r$，零时面满足
$$
 \begin{aligned}
      x/\sqrt2>c_1 y^2&\ \Longrightarrow\ (0,x,y)\in W_{c y^2},\\
      x/\sqrt2<q/R^2+c_2y^2&\ \Longrightarrow\ (0,x,y)\in W_*'.
 \end{aligned}
$$
这些不等式来自 $u=-x/\sqrt2$ 后的两个分母。再取 $R$ 足够大。用一条介于两图之间、$0<x<r/4$ 的直角阶梯线，允许竖横接缝，替换薄环稿 (2)。例如在两端 $|y|\simeq r$ 用中间曲率，靠近 $y=\pm r$ 的固定小段取常数，保证横贯端面。其余段对每个固定 $R$ 用有限细分，严格上下余量保证折线仍在两图之间。对 $|y|$ 离零有固定下界的各段，细分及余量可以取成对大 $R$ 一致。在方环上方和下方，左门及控制只需到折线右侧固定小宽度，右门反向同理。因该处余量固定，薄环稿中 $\ell$ 可改成相应的固定正小数。左右竖侧由 $x$ 的符号及 $r$ 的小量直接满足。改变分界时切缝稿固定端段短证中的 $w$ 也可相应缩小。每枚 $R$ 的详细阶梯仅影响该项缝内趋零误差。先固定 $R$ 送格距至零，故 (1)–(2) 的 $C'\delta^\nu$ 仍统一。

[slice]: ../../20261211-ising-c4-07-radial-comparison/cone/slice.md
[kernel]: ../../20261211-ising-c4-07-radial-comparison/massless/kernel.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[projection]: ../../20261211-tangent-uniqueness/fk/projection.md
[piece]: ../../20261211-tangent-uniqueness/fk/subplane.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
