# 在首个交叉接点附近给出振幅的联合表示

使用[两种次序的双跃 (1)–(4)](cross-jump.md)、[角矩扣除 (3)–(4)](cross-moment.md)与 t13y 的[有限围道](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#a-finite-contour)（research-task@65b7b49）的候选前提。$A(s,t)$ 是[无量纲振幅](symmetric.md)，$u=1-s-t$。在 $(2,8)$ 的一枚复双盘，存在同一份全纯函数 $H(s,t)$ 使
$$
 \boxed{\begin{aligned}
     A(s,t)={}&H(s,t)
         +\frac1\pi\int\frac{\chi_\ell(x)R_\ell(x,t)}{x-s}\,dx
         +\frac1\pi\int\frac{\chi_h(w)R_h(w,s)}{w-t}\,dw\\
       &+\frac1\pi\iint
             \frac{\chi_\ell(x)\chi_h(w)\rho(x,w)}
                                 {(x-s)(w-t)}\,dx\,dw .
 \end{aligned}}
 \tag{1}
$$
其中 $\chi_\ell,\chi_h$ 是二、八旁的光滑紧截断，在所读双盘实部附近为一。$\rho$ 是[正密度 (1)](cross-density.md)。$R_\ell,R_h$ 按[双跃稿 (3)–(4)](cross-jump.md)的定义，但在相应 Cauchy 积分内也用这里的 $\chi_h,\chi_\ell$。可把删去的尾移入各自余项。第三项的积分允许按 $w$ 分布取值。式 (1) 在 $s,t$ 均非实时给四份从原振幅来的全纯分支。边缘按实变量分布取，因而两次 $[\,\cdot\,]$ 跃度确实相等且都为 $\pi\rho$。本页是局部表示，没有预设或推广到整个 Mandelstam 平面。

## 外圆给出的整项

仍用 $S=s+t,\ z=F(s,t)=st+\varepsilon(S-10)^2$，$\varepsilon=10^{-8}$。对解 $F(v,\tau)=z$ 的小支写 $X(v,z)=v+\tau$，并对实段 $I$ 取[交叉稿的三切口积分](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#cancellation-on-the-circle)
$$
          G_I(S,z)=\frac1\pi\int_I
           \left(\frac{X_v D(v,\tau)}{X-S}
                              +\frac{D_u(v,z)}{v-1+S}\right)\,dv.
$$
这里 $D_u$ 由 $s+t=1-v$ 及 $st=z-\varepsilon(1-v-10)^2$ 代入 $u$ 通道的对称角级数得到。第三通道在 $0\le z\le16$ 附近有共同内域。外圆上 $A-G_{[64,256]}$ 按先消去有可能遇到的切口后取值。令
$$
      H_0(S,z)=\frac1{2\pi i}\int_{|\zeta|=128}
         \frac{(A-G_{[64,256]})(\zeta,z)}{\zeta-S}\,d\zeta .
$$
它在 $|S|<128$、$z$ 近实段 $[0,16]$ 全纯。$z$ 近零时，对 $S$ 作 Cauchy 公式给
$$
                 H_0=A-G_{[1,256]} .
 \tag{2}
$$
确实 $A-G_{[1,256]}$ 在整圆中全纯，而 $G_{[1,64]}$ 对外圆 Cauchy 投影给零，它的两份分母的极点都在里面，且在无穷远衰减。故在 $S=10$ 旁使用
$$
      H_1(S,z)=H_0(S,z)+G_{[64,256]}(S,z),\qquad
                     A=H_1+G_{[1,64]} .
 \tag{3}
$$
在此小片，所加积分的分母离零且该段角参数有严格余量，因此 (3) 仍在 $z$ 近 $[0,16]$ 全纯。

对 $z<16$ 的紧内段，$G_{[1,64]}$ 的角级数仍有严格余量，因 $F(v,\tau)=z$ 及 $a(v)\ge16/v$，低端另有共同控制。在 $S$ 近十的片中，只须避开实 $s,t$ 的能量极点。可从 $s$ 近零、$t$ 近十的片开始，沿
$$
                   s=\sigma+i\eta_1,\qquad
                   t=10-\sigma+i\eta_2 ,
$$
到 $\sigma=2-\delta_1$，其中 $\delta_1>0$ 足够小而固定，$\eta_i$ 各自非零且实，可取任意符号，模充分小。实投影的 $z$ 路径只到严格小于十六的位置，因 $(2-\delta_1)(8+\delta_1)<16$。端点最后取到所需双盘内。$u$ 在负实段旁。若 $X(v,z)=S$ 则 $v$ 等于 $s,t$ 之一，故分母不为零。由此四种符号的延拓都从 $|s|<1$ 的原单切口公式到达。

## 只剩两个实际分母

在 $S,z$ 近 $(10,16)$，$D_u$ 的项全纯。对 $v$ 离开二、八的两小段，第一项也全纯，由[严格内域](production-moment.md#两侧的首项必须抵消)，且 $X-S$ 离零。可插入 $\chi_\ell,\chi_h$ 后舍去余下的全纯项。取两段够小，使 (3)–(4) 型分解在相应 $\tau(v,z)$ 附近都适用，解释如下。先用较大的双谱矩形及其 $R_\ell,R_h$，它们在各自实小段和另一变量复小段上无极点。再用小截断。在 $\tau$ 可能遇到另一份截断的变动区时，所补的密度分母仍离零。事实上在配对的支撑内 $F(x,w)\ge16$ 且等号唯一，离开任意固定小邻域就有严格余量。因此对这些尾项可在 $z$ 的较小复域作解析代入，并在最终较小的双盘内定义所述补尾后的 $R_\ell,R_h$。

先处理两份余项。在 $x$ 近二有
$$
       \frac{X_v(x,z)}{X(x,z)-S}\,R_\ell(x,\tau(x,z))
                     -\frac{R_\ell(x,t)}{x-s}
$$
对 $s,t$ 全纯，因 $X(s,z)=S$，$X_v$ 非零，$x=s$ 处的参数代入正是 $t$。交换 $w,t$ 和 $x,s$ 同理。若 $R_h$ 的第一变量仅为分布，用解析差商作用在**第二变量**，例如
$$
       \frac{R_h(w,\tau(w,z))-R_h(w,s)}{w-t}
          =\frac{\tau(w,z)-s}{w-t}
             \int_0^1\!\partial_2 R_h(w,s+u'(\tau(w,z)-s))\,du'.
$$
此式先对未改截断的解析余项使用，复参数路径在同一小盘，$w$ 方向导数只打在光滑测试和位移因子上，Taylor 级数可逐项配对。对补回的密度尾，两个分母在靠近可能的 $w=t$ 时均有严格余量，可在该局部用同一差商，其余位置直接用分母离零。这样得 (1) 的两份单积分。

## 去掉交叉项的两个极点

对双谱部分，只须在 $(x,w)$ 近 $(2,8)$ 核实下式全纯且有共同上盖，
$$
   \frac{X_v(x,z)}{(X(x,z)-S)(w-\tau(x,z))}
       +\frac{X_v(w,z)}{(X(w,z)-S)(x-\tau(w,z))}
       -\frac1{(x-s)(w-t)} .
 \tag{4}
$$
可能的分母因子只有 $x-s,w-t,F(x,w)-z$，各只一次。对第三因子，在它为零且 $x\ne s,w\ne t$ 时，前两项的分子如[角矩相消 (4)](cross-moment.md)正好为
$(x-w)/(x+w-S)$ 与相反数。在 $s=x$ 且 $t\ne w$ 时，第一项的 $1/(x-s)$ 系数为 $1/(w-t)$，恰与最后一项相消。另一侧相同。将三因子通分后，在每个因子的光滑零集上分子分别为零，因而能逐个解析相除。具体可先按 $s=x$、后按 $t=w$ 用差商，再将 $F(x,w)-z$ 作新坐标，前两次相除未使这张零集上稠密开片的消失失效。所有系数对 $x,w$ 也局部解析，可在共同双盘缩小后取统一上盖。

乘上 $\chi_\ell(x)\chi_h(w)\rho(x,w)/\pi$ 积分，得到 (1) 的最后一项与全纯余项。上述分解先在 (2)–(3) 已可由原积分到达的一小开集核实，余项对整个双盘延拓，故在四份符号域都成立。由于两份 Cauchy 核分别作用在不同变量，分布边缘的相继取值可用张量积核计算，给出所称的双跃。
