# 伸缩速度与三种局部系数的线性独立性

**输入。** 固定一枚高斯窗 $f$ 方差一的实际磁切线 $Z$。沿用 t13s 的[远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md)、[短点对自平均 (4)](../../20261211-tangent-uniqueness/entropy/recovery.md)、[三近一远四点 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)与所用全部候选输入。只用真实伸缩及换常数单位，不假设尺度律。

**结论。** $w$ 遍历紧支实光滑窗，记
$$
 \begin{aligned}
   P(w)&=\log E e^{Z(w)},\qquad I(w)=\int w,\qquad
   L(w)=e^{-P(w)}\mathcal L_Z(e^{Z(w)}),\\
   Z_t(x)&=Z(e^t x)/N(t),\quad N(t)=\|Z(e^t\cdot)(f)\|_2,\qquad
   \dot L(w)=\left.\frac d{dt}\right|_0 L_{Z_t}(w).
 \end{aligned}
$$
$\mathcal L_Z$ 为作用在局部随机变量上的线性远端泛函，满足 $\mathcal L_Z(Z(w))=I(w)$。在原点附近的全部形式系数上，
$$
                    L(w),\qquad DL(w)[w],\qquad I(w)                \tag{1}
$$
线性独立。若 $Z$ 没有尺度律，则加入 $\dot L(w)$ 后四者仍线性独立。

前三者的独立性直接得到。取一枚非零非负 $w$。$L(tw)$ 实解析，在全实线上有界，因为远端泛函对固定支撑有 $|\mathcal L_Z(H)|\le C E|H|$。线性系数为 $I(w)>0$，三次系数由三近一远四点严格负，且依有界性，至少另有一个更高的非零系数。以三种不同次数比对即可。

若四者相关，由 $\dot L$ 线性项为零，存在实数 $A,B$ 使
$$
              \dot L=A(L-I)+B\big(DL[w]-L\big).
$$
将路径改成 $\widetilde Z_t=e^{-Bt}Z_t$。用 $L_{cZ}(w)=c^{-1}L_Z(cw)$，以下点号均取改后路径在零的速度，因而
$$
                              \dot L=A(L-I).                       \tag{2}
$$
下面证明 $A=B=0$，继而推出尺度律。

## 接触恒等式的微分

写 $m(w)=DP(w)$、$s(w)=DL(w)$，均按空间密度记。以下等式逐阶取 $w$ 的系数即可。对任意紧支实光滑测试 $b$，令 $w_{h,x}=\rho_{h,x}$ 为固定非负偶光滑概率核，则
$$
 \begin{aligned}
   \int b(x)D^2 L(w)[w_{h,x},w_{h,x}]\,dx
                    &\longrightarrow -2\int b\,s(w)m(w),\\
   \int b(x)D^2 \dot L(w)[w_{h,x},w_{h,x}]\,dx
                    &\longrightarrow -2\int b\,(\dot s(w)m(w)+s(w)\dot m(w)).
 \end{aligned}                                                      \tag{3}
$$
首式是[远端稿 (5)](../../20261211-tangent-uniqueness/transport/charge.md)的逐阶形式。核对微分时先说明各逐阶密度的正则性。固定一个系数并留一枚测试 $g$，其余槽全插入固定光滑窗。所得分布在紧支 $g$ 上由 $C\|g\|_\infty$ 上盖，来自 Wick、二点行和与远端泛函的局部一阶范数界。对 $g$ 的每个空间偏导可按共同平移不变性转移到其余窗，故该分布的所有阶导数也是局部有限测度。用紧支截断后取 Fourier 变换，得到任意幂衰减，因而密度光滑。改后路径形如 $\widetilde Z_t(x)=a(t)Z(e^t x)$，其中 $a(t)=e^{-Bt}/N(t)$。在
$$
  L_{\widetilde Z_t}(w)=a(t)^{-1}L_Z(a(t)T_t w),\qquad
                  T_t w=e^{-3t}w(e^{-t}\cdot)
$$
及 $P_{\widetilde Z_t}(w)=P_Z(a(t)T_t w)$ 中作有限次求导，仍有同样的局部光滑性和局部一致界。前一变换式直接由远端比值及 $T_t$ 保持测试积分得到。

为验证第二式，设
$$
    U_h(t)=\int b(x)\big[\widetilde Z_t(w_{h,x})^2
                     - E\widetilde Z_t(w_{h,x})^2\big]\,dx .
$$
对 $\mathcal L_{\widetilde Z_t}(e^{\widetilde Z_t(w)})=e^{P_t(w)}L_t(w)$ 求两次源导数，减去共同常数平方项后，得到
$$
 \begin{aligned}
 &\int b(x)\left[D^2 L_t(w)[w_{h,x},w_{h,x}]
                  +2 DL_t(w)[w_{h,x}] DP_t(w)[w_{h,x}]\right]dx\\
 &\quad=e^{-P_t(w)}
 \left[\mathcal L_{\widetilde Z_t}(e^{\widetilde Z_t(w)}U_h(t))
                -L_t(w)E[e^{\widetilde Z_t(w)}U_h(t)]\right].
 \end{aligned}
$$
右侧每个固定系数在 $|t|\le1/4$ 上至多 $C h^\xi$，$\xi>0$，由短点对自平均、远端泛函界与 Cauchy。其任一固定 $r$ 阶 $t$ 导数至多 $C_r h^{-2b_*}$，其中 $b_*<3/4$ 为磁上指数。确实把中心换成 $y=e^t x$，微观窗只作宽度 $he^t$ 的对数微分，每窗至多支付 $C_r h^{-b_*}$。余下宏观窗在固定支撑内光滑变化，远端泛函按 $a(t)^{-1}\mathcal L_Z$ 处理。用步长 $h^{\xi/2}$ 的 $r$ 点一阶差分，一阶导数至多
$$
                C_r(h^{\xi/2}+h^{(r-1)\xi/2-2b_*})=o(1)
$$
只须 $r$ 充分大。其余两密度及导数由局部光滑性直接磨光收敛，故 (3) 成立。

在 (3) 中代入 (2)，有 $\dot s=A(s-1)$。于是逐阶且逐点
$$
                             s\,\dot m=A m.                         \tag{4}
$$

## 三次系数的偏导对称性

设 $A\ne0$。因 $s(0)=1$，按形式级数 (4) 意味 $m/s$ 是一个源泛函的梯度。记 $K$ 为 $Z$ 的二点，$L_3=D^3 L(0)$。$m$ 自身也是梯度，且
$$
     \frac{m(tw)}{s(tw)}
       =m(tw)-\frac{t^3}{2}(Kw)L_3(\,\cdot\,,w,w)+O(t^5).
$$
故映射 $w\mapsto (Kw)L_3(\cdot,w,w)$ 的一阶偏导对称。代入两枚测试 $g,k$，得到
$$
 \begin{aligned}
 0={}&L_3(g\,Kk,w,w)-L_3(k\,Kg,w,w)\\
     &+2L_3(g\,Kw,k,w)-2L_3(g,k\,Kw,w).
 \end{aligned}                                                       \tag{5}
$$
这里 $Kk$ 表 $x\mapsto\int K(x,y)k(y)\,dy$，由上面的平移论证光滑。

在三个互离小球中分别取 $g,k,c$ 非负非零，设它们的变量为 $x,y,z$，使
$$
                   K(x,z)>K(y,z)
$$
在相应支撑乘积上的差有严格正下界。实际二点在分离处连续，靠近零发散，在固定正距离有界，故可如此选择。把 (5) 中的 $w$ 取成 $\rho_{h,z}$，再用 $c(z)$ 积分。由 (3) 第一式的一次项，首行极限为
$$
       -2\iiint g(x)k(y)c(z)K(x,y)[K(x,z)-K(y,z)]\,dx\,dy\,dz<0 .
$$
第二行在 $h$ 充分小时非正。确实 $L_3$ 在三枚非负测试上非正，它等于三近一远四阶累积量除以远腿二点的极限，Lebowitz 即给符号。对每个 $z$，$Kw$ 在 $g$ 支撑上的最小值大于在 $k$ 支撑上的最大值，在两者之间取一个常数，分别从两个 $Kw$ 中减去它，常数项抵消，即得该符号。故 (5) 矛盾，$A=0$。

## 结论与使用范围

(4) 给 $\dot m=0$，故 $\dot P=0$，全部矩的改后伸缩速度为零。用紧支窗逼近高斯窗 $f$，改后路径的 $f$ 方差为 $e^{-2Bt}$，故 $B=0$。恢复原路径后按[伸缩稿末节](../variation/dilation.md)的常系数微分方程，得到全部伸缩的尺度律。这就证明了所称四者线性独立性。

上述三次对称性论证也适用于任意一阶速度，只要 $P,L$ 的速度存在、(3) 第二式沿该速度成立、源偏导保留对称性。此时若 $\dot L$ 在 (1) 的张成中，则扣除振幅变化后必有 $\dot P=0$。一般割线是否满足接触恒等式的速度版本须另证。
