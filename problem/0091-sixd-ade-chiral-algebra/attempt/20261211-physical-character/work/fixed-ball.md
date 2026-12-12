# 固定五维底空间的两步极限

**改进。** [原几何](cone.md)把圆半径和过渡层厚度一起缩小。这里利用指标对截面形状的自由度，先在固定光滑五维底空间上作通常的小圆低能极限，再在已知的弱耦合理论中移去领圈。第一步得到的五维主极点解、能量下界及三重态谱的单调性均有解析公式。该选择取代原来同时缩小两种尺度的做法。

## 参数与光滑性

用 $\lambda\in(0,1/16)$ 作为独立形状参数，$w=kt\in[0,1]$，$\vartheta=\theta_3/k$ 的周期为 $2\pi/k$。将[锥构造](cone.md)中的 $D$ 换成 $d_{k,\lambda}(w)/k^2$，令
$$
d_{k,\lambda}=\lambda(1-w)^2(1-\exp[-(k-1)w/\lambda]),\qquad
A^2=w+d,\qquad b=w(1-w)+d=A^2-w^2 .
$$
此处 $d$ 表示上述函数，$A$ 为正的半径因子。角荷仍按原 $\theta_3$ 计。$d(0)=0,d'(0)=k-1$，$d$ 在另一端至少二阶消失，故原证明的正定条件和面光滑条件成立，$k=1$ 总是原圆球。导数改对 $w$ 取。记 $\eta$ 为单位 Hopf 形式。变形后的截面为
$$
g=\frac{dw^2}{4b}+(1-w)g_{S^3}+w\,d\vartheta^2+d(d\vartheta-\eta)^2.
\tag{1}
$$
在 $w=0$，$b\sim kw$，法向物理距离为 $\sqrt{w/k}$ 到高阶，恰配周期 $2\pi/k$。沿 $\xi=J_{\rm Hopf}+\partial_\vartheta$ 仍有 $|\xi|=1$。记 $U=d'-d/(1-w)$。锥的曲率、共转的 $r$ 连接为
$$
\mathcal S=-4(d''-2d'/(1-w)),\qquad
\mathcal A_{\rm co}=(1+U)d\vartheta-U\eta.
$$
写 $d=\lambda(1-w)^2\psi$，则 $d''-2d'/(1-w)=\lambda(6\psi-6(1-w)\psi'+(1-w)^2\psi'')\le6\lambda$。圆柱上带荷标量曲率质量平方至少 $4-12\lambda$，中性者为 $4$。原有的超荷和能量代数不变。随 $\lambda$ 连续变形也由同一逐荷指数论证控制。

## 第一步，固定 $\lambda$ 缩圆

在 $w>0$，$k\to\infty$ 给
$$
d_\lambda=\lambda(1-w)^2,\quad U_\lambda=-3\lambda(1-w),\quad
\mathcal S_\lambda=-24\lambda.
$$
完成角向平方，
$$
\begin{aligned}
g &=g_B + A^2(d\vartheta+\mathcal B)^2,\qquad
\mathcal B=-d\,\eta/A^2,\\
g_B&=\frac{dw^2}{4b}+(1-w)g_{S^3}+\frac{wd}{A^2}\eta^2,\qquad
\mathcal A_{\rm hor}=\frac{d-wU}{A^2}\eta,\\
d\mathrm{vol}_B &=\frac{1-w}{2A}dw\,d\mathrm{vol}_{S^3}.
\end{aligned} \tag{2}
$$
$g_B$ 在极限中是光滑闭四球的度量，$w=0$ 是三球边界，$w=1$ 是光滑中心。五维时空还带一个时间方向。固定 $\lambda$ 时 $A$ 有正下界。$g_5^2$ 与 $A/k$ 成正比，在**整个极限底空间**趋于零。用周期 $2\pi$ 角时 KK 势为 $k\mathcal B$，但作用量中的规范化场强是 $A\,d\mathcal B$，竖直 $r$ 源为 $(1+U)/A$。这些量在极限底空间上固定光滑。两种尺度间不再有外区几何随 $k$ 逃向无穷的问题。

作为检验，把真实帽心放大。令 $W=kw/\lambda,\ a_0=\sqrt\lambda/k$，沿边界局部用共转平凡化去掉常数连接。对固定 $W$，切向也按 $a_0$ 放大，法向度量除以 $a_0^2$ 后趋于
$$
\frac{dW^2}{4(1-e^{-W})}+(1-e^{-W})\,d\theta_3^2
=ds^2+\tanh^2s\,d\theta_3^2,\qquad
s=\operatorname{arcosh}(e^{W/2}).
$$
极限 $r$ 连接的共转角分量为 $e^{-W}=\operatorname{sech}^2s$，恰为平行旋量扭转。切向 KK 联络的常量可在局部用 $\theta_3\mapsto\theta_3-k\eta(0)\cdot x$ 吸收，曲率在放大尺度下消失。注意在**尖端** $\mathcal B$ 的极限是 $-\eta$，而共转 $r$ 源还要投影到水平部分，不能直接把 $k\mathcal B$ 忽略。中间尺度 $a_0\ll y\ll\sqrt\lambda$ 有标准平直小圆窗。在 $w\gg\lambda\log^2 k/k$ 时，(1) 的系数与极限基底的相应系数之差及任意固定阶导数均比 $k^{-N}$ 小，$N$ 任意固定。这里 $y$ 是到边界的法向距离。

因而第一步只要求**固定底空间、单个标准 cigar 端面**的低能匹配。$k\to\infty$ 的低能理论有一个常数弱耦合参数 $1/k$，没有假定 $k=1$ 的五维理论能捕获完整指数。帽端面的动力学仍要独立说明，参见[异常判据](cap.md)。

## 整个径向区间的非线性平方

以下在第一步的五维两导数理论内，约去共同正常数及 $k$ 因子。$X$ 是 [Córdova–Jafferis (3.7)](https://arxiv.org/html/1305.2886#S3.SS2) 的五维中性三重态，置 $Y=X/A$，$B(Y)_a=\tfrac12\varepsilon_{abc}[Y_b,Y_c]$。所用 $B$ 与不带下标的底空间无关。五维作用量来自该文 (3.19)，取法向、时间和切向协变导数。中性标量从六维圆柱带来 $4Y^2$，四次势重标度为 $A^2|B|^2$，立方项由共转竖直源 $1+U$ 给出。后者在 $d=0$ 时也可由 [AdS 作用量](ads.md)定标。径向和势能的精确被积式为
$$
\int_0^1(1-w)
\left(4b|D_wY|^2+4|Y|^2+A^2|B|^2-\tfrac43(1+U)\langle B,Y\rangle\right)dw.
$$
利用 $b'-b/(1-w)+3w=1+U$ 以及 $\partial_w\langle Y,B\rangle=3\langle D_wY,B\rangle$，上式减去固定极点端项后正好是
$$
\boxed{\quad\mathcal E_Y=
\int_0^1(1-w)\left(4b\left|D_wY+\tfrac12 B\right|^2+
\left|wB-2Y\right|^2\right)dw .\quad} \tag{3}
$$
被配出的端项为 $[4(1-w)b\langle Y,B\rangle/3]_0^1$。在奇端应先作截断并用保持超对称的极点边界项，不能把发散常数当成零。切向梯度另为非负项。

在平直 Nahm 归一化下，取 $[t_a,t_b]=\varepsilon_{abc}t_c$。唯一零能的主边界解模规范为
$$
Y_*=\frac{2t}{w},\qquad X_*=\frac{2A}{w}\,t. \tag{4}
$$
这是因为第二个平方令 $T=wY/2$ 逐点满足 $B(T)=T$，第一个平方令 $D_w T=0$。在固定 $\lambda$ 的边界 $w\sim 2\sqrt\lambda\, y$，$X_*\sim t/y$。对任意固定 $w>0$ 取 $\lambda\to0$，$X_*\to2t/\sqrt w$，乘 $\sqrt w$ 转到 AdS 后就是 $2t$。这直接推出变半径因子二，不再依赖两头渐近解的猜测性拼接。

还可以给出与 $\lambda$ 无关的非线性强制界。置 $G=B(T)-T$，(3) 除以 $16$ 后的径向密度为
$$
(1-w)\left(\frac b{w^2}|D_wT+G/w|^2+\frac1{w^2}|G|^2\right)
\ \ge\ (1-w)\frac b{A^2}|D_w T|^2\ \ge\ (1-w)^2 |D_wT|^2.
$$
第一步对 $G$ 配方。取径向平行标架，$T(0)=t$。由 $-((1-w)^2/w)'=(1-w)(1+w)/w^2$，分部积分和 Cauchy 不等式给出
$$
\int_0^1\frac{1-w}{w^2}|T-t|^2dw
\le 4\int_0^1(1-w)^2|\partial_w T|^2dw.
$$
故 $\mathcal E_Y\ge\int(1-w)|Y-Y_*|^2dw$，右边就是时间动能所用的场范数。这里只是中性三重态对固定主极点的估计。带荷标量有正曲率质量、竖直和交换子正势，规范场的 KK 项一阶于时间导数，移位共轭动量且不抵消磁场能。空间四球的真空域没有连续 Wilson 模。主嵌入无李代数中心化子，故全体玻色零能构型由 (4)、零带荷场、平坦联络给出。

## 第二步的谱比较

只在弱耦合极限中取 $\lambda\downarrow0$。对中性三重态，径向式 (3) 在相同 Hilbert 范数上比 $d=0$ 的式子多出非负项 $4(1-w)d|D_wY+B/2|^2$；二次变分也如此，因为背景在每个平方中为零。这给出了避免边界集中所需的比较。切向 Hopf 系数的相对修正为 $wd/((1-w)A^2)\le\lambda$，故在去掉规范轨道的两个三重态自旋分支上，二次型下界为原型的 $(1+\lambda)^{-1}$ 倍。与规范场的线性交叉只在自旋 $j$ 的 Goldstone 支。正常极点域可嵌入 $d=0$ 的 Friedrichs 域，从紧支撑于 $w>0$ 的正规试函数作闭包即可。反向用任意有限组远离边界的试函数逼近 AdS 正常模，由极小极大原理得到该两支的逐级谱收敛。所用函数在 $w=1$ 按光滑球心条件而非外边界处理。其余场及热谱控制另行列出。

## 逻辑边界

(1)–(4) 是几何与领阶作用量中的等式。极限顺序为固定 $\lambda$ 取 $k\to\infty$，然后在五维弱耦合极限内令 $\lambda\downarrow0$。只要近似值的误差在第二步趋零，便能用于[比值判据](ratio.md)，因为对每个有限 $k$，(1) 的指标系数与 $\lambda$ 无关。这个交换只涉及先取的逐荷指数连续性。它不把真实六维有限温度匹配当成已证的光滑换极限定理。
