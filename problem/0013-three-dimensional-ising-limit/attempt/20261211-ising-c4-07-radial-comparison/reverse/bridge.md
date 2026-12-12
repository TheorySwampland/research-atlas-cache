# 整个内部空间上的解析收缩与逆时配对

Lacia，ising-c4-07。取[有符号质量支撑 (1)](shape.md)、[内部模伸缩的型域 (1)–(4)](dissipation.md)及各自的候选输入。以 $2ab=M^2+k^2$ 为单位。在正质量偶空间取伸缩不变平均。$E$ 为整锥标准投影，内部空间 $\mathcal K$ 上 $H=M^2,\ \kappa=\Lambda^2$。在 $dM$ 的几何标架上写 $P=-i(M\partial_M+1/2)$，在 $E\mathcal K$ 上 $Q=P+L$，$L=D_+-D_{\rm g}$。$C_W,C_+$ 是[有符号轴 (3)](../nulljump/reverse.md#从长度向质量再回到长度)的反酉。$C_W$ 作用于源，$C_+$ 只在标准目标上，二者不假定相同。

## 结论

存在从 $\mathcal K$ 到 $E\mathcal K$ 的上半平面算子值全纯收缩 $F$，在非零实轴有强连续边值，其伴随也强连续。对 $x>0$，
$$
 \boxed{\quad
     F(x)=e^{ixH/2}\,x^{iQ}E\,e^{ix\kappa/2},\qquad
     F(-x)=-i C_+ F(x) C_W,\qquad F(\pm x)F(\pm x)^*=I_{E\mathcal K}.
       \quad}                                                       \tag{1}
$$
此处的三因子积只用于正实边界，不在复 $x$ 处直接乘无界算子。设 $\sigma$ 为内部位置谱点，$\tau$ 为静止天球谱点，$M\tau$ 表位置乘 $M$。对二阶矩有限实轴概率中的任意 Borel 集 $A,B$，记 $d=\inf_{\sigma'\in A,\tau'\in B}W_2(\sigma',\tau')$，有
$$
 \boxed{\quad
     \|\mathbf1_{\{M\tau\in B\}} F(z)\mathbf1_{\{\sigma\in A\}}\|
                       \le \exp(-d^2\Im z/2),\qquad \Im z>0 .
       \quad}                                                       \tag{2}
$$
不同于[长度 Mellin 收缩 (2)](shape.md)，这里两端都保留尺度。

以下 $v,w$ 是 $E\mathcal K$ 中属于
$\operatorname{Dom}M\cap\operatorname{Dom}\Lambda
  \cap\operatorname{Dom}|Q|^{1/2}$
的任意波。记
$$
 \begin{aligned}
        W_t&=t^{-iP}e^{-i\kappa/(2t)}e^{-itH/2},\\
      \delta_t(v)&=\int_t^\infty
               \|M e^{-i\kappa/(2s)}e^{-isH/2}v\|^2ds
           =t^{-1}\|\Lambda e^{-itH/2}v\|^2
                         -t\|Mv\|^2+2\langle v,Qv\rangle .
 \end{aligned}
$$
$t>0$，$W_t$ 为全空间酉，$\delta_t(v)\downarrow0$ 由[耗散 (2)–(3)](dissipation.md#结论)。有
$$
 \boxed{\begin{aligned}
  \frac{t}{\pi}\int_\mathbb R
       \frac{\|(F(r)^*-F(t)^*)\,t^{iL}v\|^2}{(r-t)^2}\,dr
       &=\delta_t(v),\\
  \|F(z)^*t^{iL}v-W_t v\|^2+\|v\|^2-\|F(z)^*t^{iL}v\|^2
       &\le \frac{|z-t|^2}{t\Im z}\,\delta_t(v)\qquad(\Im z>0).
 \end{aligned}}                                                     \tag{3}
$$
特别对任意 $s,t>0$，同号与反号边界分别给
$$
 \boxed{\begin{aligned}
   |\langle W_t v,W_s w\rangle
          -\langle v,(s/t)^{iL}w\rangle|
        &\le\frac{|t-s|}{2\sqrt{ts}}
                           \sqrt{\delta_t(v)\delta_s(w)},\\
   |\langle W_t v,i C_W W_s w\rangle
          -\langle v,(s/t)^{iL} C_+ w\rangle|
        &\le\frac{t+s}{2\sqrt{ts}}
                           \sqrt{\delta_t(v)\delta_s(w)} .
 \end{aligned}}                                                     \tag{4}
$$
内积右线性。末式不要求 $C_+w\in\operatorname{Dom}\Lambda$。两份输入都是[固定单迹波](motion.md#单迹的对数宽度)且有三迹反交换频率式时，$s/t$ 在固定正紧段下，(4) 两行误差均为 $O_{v,w}(\log t/t)$。这里直接由每端 $\delta_t=O(\log t/t)$ 得到。

## 从有符号质量到带真实尺度的支撑

按[形状稿 (1)](shape.md#结论)，置
$$
   \widehat U v(m)=2^{-1/2}m^{iL}Ev(m),\qquad
   \widehat U v(-m)=-2^{-1/2}m^{iL} C_+ E C_W v(m)
                  \qquad(m>0).
$$
对 $v$ 的源位置在 $A$、输出天球在 $B'$ 时，$\widehat U v$ 用核 $e^{-ipm}$ 变换后的支撑在
$p\ge-\sup_{\sigma\in A,\tau\in B'}c(\sigma,\tau)$，其中
$c(\sigma,\tau)=\int_0^1 Q_\sigma Q_\tau$ 为同序分位协方差。

先用 (1) 定义实轴上的 $F$。它在非零实轴上强连续，伴随亦然。因 $E$ 为投影，$x^{iQ}$ 为标准部分上的酉，故两半轴上都有所写满射性质。正实轴上将 $x^{iP}$ 写成质量函数的伸缩。对固定 $v$，先在 $e^{ix\kappa/2}$ 位置把 $\kappa$ 按源谱小片换成常数 $l$。用 $r>0$ 作目标质量变量。该源片的波记为 $v'$，则对应表达式在正负两边统一为
$$
      \sqrt2\, r^{-iL}e^{ix(r^2+l)/2}
              e^{i\pi/4}(-ix)^{1/2}(\widehat U v')(xr).             \tag{5}
$$
确实 $x>0$ 时 $e^{i\pi/4}(-ix)^{1/2}=\sqrt x$，$x<0$ 时为 $i\sqrt{|x|}$，后者再乘负轴的负号。$C_+$ 与 $x^{iL}$ 在正实参数下交换，$C_W$ 保持源位置谱，故正是 (1) 的另一半。各端实轴取值在 $L^2(d r)$ 意义下，代入 $xr$ 可用共同可测代表。

固定小片的 $r$ 在正紧段上。按 $x$ 用 $e^{-ipx}$ 变换，(5) 投到天球 $B'$ 时，支撑下界为
$$
           (r^2+l)/2-r\sup c(\sigma,\tau).
$$
$r^{-iL}$ 不改变天球片。乘 $(-ix)^{1/2}$ 时，可先用
$(-ix)(\epsilon-i x)^{-1/2}$，其第二因子是正半轴可积核的正号 Fourier 变换，第一因子只作微分。对二次可积波在温和分布中取极限即可。上述断言对每个 $r$ 是先伸缩整份 $m$ 的波再读其天球分量。因为正紧 $r$ 上 $\int\|\widehat U v'(xr)\|^2 dx$ 一致有界，可用 Fubini 和迅降测试转到 $r$ 的二次空间。

先取二阶矩有界的源紧集 $A$ 和目标紧集 $B$，在目标处另截正紧质量段。以步长 $h$ 分割源二阶矩 $\Lambda^2$ 和目标质量 $r$。在对应的两片上，$l$ 取该源段的代表值，$B'$ 取存在同目标小段内的 $r'$ 使 $r'\tau\in B$ 的所有天球形状。小段可先闭包，$\tau$ 取质心零、方差一的实轴概率。此集合可从 $B$ 的有界正尺度子集连续归一化得到，故可取紧集。对这些谱点，
$$
        r^2+l-2r c(\sigma,\tau)
           \ge W_2^2(\sigma,r\tau)-h
           \ge (d-h)_+^2-h ,
$$
因为 $W_2(r\tau,r'\tau)=|r-r'|$。逐小片使用 (5)，再投到该片中实际的 $r\tau\in B$，得到共同支撑下界 $((d-h)_+^2-h)/2$。分割求和时实轴上的近似误差算子范数至多 $\min(2,|x|h/2)$，因整个源侧只把 $\kappa$ 的相位换成了阶梯相位。令 $h\downarrow0$。对任一对源与目标测试，可先按各自有限谱测度在 $W_2$ 拓扑取紧内逼近，再去掉目标质量截断，故对一般 Borel 集仍得 $p\ge d^2/2$。

为明确解析性，从 $L^\infty(\mathbb R)$ 边值的每个矩阵元开始。变换支在 $p\ge0$ 时，其 Poisson 延拓全纯且范数不增。确实先在边值乘以 $(1-i\epsilon x)^{-1}$， Fourier 侧与正半轴核卷积，得二次可积且仍为正谱。也可先在正时间用光滑紧支核逼近该指数核，卷积支撑不变。二次可积时 Poisson 公式就是正谱乘 $e^{-p\Im z}$，给全纯函数，再用支配收敛送 $\epsilon\downarrow0$。矩阵元拼成算子值全纯收缩，局部一致的算子界和 Cauchy 公式给范数全纯。非零实点的强边界连续性直接按 Poisson 公式用于固定向量及固定伴随向量。对谱片先乘 $e^{-ix d^2/2}$ 再作同样的收缩延拓，最后乘回内因子。由有界全纯函数边界唯一性得 (2)。

## 实轴的导数只需一阶绝对矩

置 $f_t=t^{iL}v$，由 $t^{iP}\kappa t^{-iP}=t^{-2}\kappa$ 得
$$
                     F(t)^* f_t=W_t v .
$$
考虑标量函数 $g(z)=\langle f_t,F(z)F(t)^* f_t\rangle$，其模至多 $\|v\|^2$，且 $g(t)=\|v\|^2$。对实 $h\to0$，
$$
 \begin{split}
     g(t+h)&=g(t)+i h\,a_t(v)+o(h),\\
     a_t(v)&=\tfrac12\|Mv\|^2+
          \tfrac1t(\langle v,Qv\rangle-t\|Mv\|^2)
                      +\tfrac1{2t^2}\|\Lambda e^{-itH/2}v\|^2
           =\delta_t(v)/(2t).
 \end{split}                                                        \tag{6}
$$
从左到右对 (1) 三因子分别取实参数增量。第一份由 $M$ 的型和 $L$ 与 $H$ 的对易。第二份因 $e^{-itH/2} f_t$ 的 $Q$ 期望较 $v$ 少 $t\|Mv\|^2$，见[同一输入 (4)](weight.md#由运动式回到同一输入)的半阶图换相位，且 $L$ 与 $Q$ 强交换。末份用 $F(t)^*f_t=W_t v$，其真长度二阶矩是 $t^{-2}\|\Lambda v_t\|^2$。每份的实参数差作用于相应固定波时，底空间范数均为 $o(\sqrt{|h|})$，直接由一阶绝对矩和谱支配得到。把乘积完全展开，含两份以上差的项把最左最右的差分别移到两槽，中间各因子有统一范数界，故为 $o(h)$。所以只用上述三处型值。对负边界 $-t$，以 $C_+f_t$ 取代 $f_t$，标量函数变成 $\overline{g(-\bar z)}$，导数仍为 $i a_t(v)$。

## 边界恒等与两点比较

对一般有界全纯标量 $g$ 满足 $|g|\le b$ 且 $g(t+h)=b+i a h+o(h)$，$b,a$ 实，置 $u(r)=b-\Re g(r)$。有
$$
        \frac1\pi\int_\mathbb R \frac{u(r)}{(r-t)^2}\,dr=a .       \tag{7}
$$
说明仅实边界导数为何足够。由 Poisson 公式及调和共轭，$\Im g(x)$ 在实轴上按分布是常数加
$$
    \frac1\pi \int u(r)
       \left(\operatorname{pv}\frac1{r-x}-\frac{r}{1+r^2}\right)dr .
$$
可先在上半平面把 $x$ 换为 $z$，取实部再取边界。对 $\Im g$ 的导数用以 $t$ 为中心、支在 $|x-t|\le h$ 的光滑非负近似单位 $\phi_h$ 平均，左边趋于 $a$。右侧内核为
$-\int\phi_h'(x)\operatorname{pv}(r-x)^{-1}dx$。在 $|r-t|\le2h$ 由伸缩和光滑度是 $O(h^{-2})$，而 $u(r)=o(h)$ 一致，故此段贡献趋零。外段内核是 $\int\phi_h(x)/(r-x)^2 dx$，非负且至多 $4/(r-t)^2$。先 Fatou 得 (7) 的左边有限，再支配收敛得到等式。

用于 (6)，由 (1) 两边满射，$2u(r)=\|(F(r)^*-F(t)^*)f_t\|^2$，即得 (3) 首行。第二行的左边正好是 $2(\|v\|^2-\Re g(z))$。将 Poisson 核的分母用
$$
            (r-t)^2/|r-z|^2\le |z-t|^2/(\Im z)^2
$$
比较后即得。尤其对 $z=t+i y$，$y>0$，有
$$
          \frac{\|f_t\|^2-\|F(z)^*f_t\|^2}{2y}
                                         \le a_t(v) .
$$
负边界上也有相同上盖。

最后，全纯收缩给出正定算子核
$$
               \frac{I-F(z)F(w)^*}{-i(z-\bar w)} ,
$$
因为在上半平面向量 Hardy 二次空间中，乘 $F$ 为收缩，可在再生核的有限张成计算伴随。对该核使用两点 Cauchy，分别在 $z=t+i y$ 和 $w=\pm s+i y$ 处取向量 $f_t$ 和 $s^{iL}w_0$ 或 $C_+s^{iL}w_0$，$w_0$ 是待比较的第二枚波。对角按上一段，非对角送 $y\downarrow0$。因
$$
 F(-s)^* C_+ s^{iL}w_0=i C_W W_s w_0,\qquad
                    C_+s^{iL}=s^{iL}C_+ ,
$$
即得 (4)。此处 $-i$ 在取伴随时变为 $i$，没有将 $C_+EC_W$ 当成自伴算子。

## 位置投影的一个后果

对 $A\subset\mathcal P_2$ Borel，$A^d$ 为开 $d$ 邻域，由 (2) 和 (3) 在 $z=it$ 得
$$
  \|\mathbf1_{\{\sigma/t\in A\}}e^{-itH/2}v\|
       \le \|\mathbf1_{\{M\tau\in A^d\}}v\|
                   +e^{-td^2/2}\|v\|+\sqrt{2\delta_t(v)}.           \tag{8}
$$
确实 $W_t$ 中的相位与位置对易，$t^{-iP}$ 将站在原波处的 $\sigma$ 换成 $\sigma/t$。应用 (3) 时只需对 $f_t$ 整体估计一次，再对 $F(it)^* f_t$ 用 (2) 分离两块。$L$ 强交换 $M,\tau$。故未要求天球投影后的波具有任何真长度矩。[位置运输 (2)](motion.md#结论)给另一种估计，有更小尺度的二次费用，(3)–(4) 则直接比较向量及逆时配对。

以上结论不识别 $L$ 与 $C_W L C_W$，也没有把 $W_t$ 的两时刻配对收敛当成 $W_t$ 本身的强收敛。
