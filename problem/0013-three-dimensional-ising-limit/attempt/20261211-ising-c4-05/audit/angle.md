# 单枚磁窗在总位移空间上的投影内积

**ising-05，Lacia，候选条件证明。** 这是另一条识别全律的判据，不预设正壁容量相同、位移矩相同或任一条待比切线有尺度律。用[正壁锚与平面分隔](linear.md)中除 (D)、(S) 之外的输入，[水平推进与单侧条件期望](horizontal.md)和 t13s [单面重建](../../20261211-tangent-uniqueness/fk/single.md)。逆向另用[两份共形正壁](product.md)。未证明所需的等号。

## 判据

后续[固定高度权](profile.md)和[单切片](line.md)已将下文 (2) 放宽到只需当前一对的 $J=1/2$。本页仍保留同步伸缩版本，它不使用三窗融合。

任取两条实际磁切线 $X_1,X_2$，无壁轴距一二点均为一。两份全正壁独立，$z>0$ 为离壁高度，$(x,\tau)$ 沿壁，$\tau$ 是欧氏时间。以 $\mathcal V$ 为真空及总位移 $D=D^{(1)}+D^{(2)}$ 在全部严格正欧氏时间分离点乘积向量的闭张成，$P$ 为正交投影。每份位移采用同一个原格第一内层自旋单位，定义见[分离核 (1)](boundary.md)。令 $M_i(\alpha,f)$ 为第 $i$ 份在零时片上以密度 $\alpha(x) f(z)$ 积分的中心化磁窗。固定**一枚**非零实光滑紧支水平窗 $\alpha\ge0$。设
$$
      U_i=\frac{M_i(\alpha,e^{-z})}
                   {\|M_i(\alpha,e^{-z})\|_2},\qquad
      J(X_1,X_2)=\langle U_1,P U_2\rangle .
$$
允许高度不截断，按[高度稿 (1)](linear.md)在中心化后以二次极限定义，分母由正壁二点严格为正。$J$ 是两条场律的函数，因正壁由无壁磁切线确定，位移由内磁窗及实际容量标定得到。对所有这样的对都有
$$
       \frac12-J(X_1,X_2)
       =\frac14\left(\|(I-P)(U_1+U_2)\|^2
                          +\|P(U_1-U_2)\|^2\right)\ge0 .            \tag{1}
$$
这是正交投影和两份独立性的直接展开。

记 $\sigma_h X=X(h\,\cdot)/g_X(h)$，$h>0$，$g_X(h)^2$ 为无壁轴距 $h$ 的磁二点。每条实际切线的同步伸缩仍是实际切线。则
$$
 \boxed{\qquad
       J(\sigma_h X_1,\sigma_h X_2)=1/2\quad\text{对所有 }h>0
                 \quad\Longrightarrow\quad X_1=X_2 .
       \qquad}                                                     \tag{2}
$$
只需 $h$ 属于任意固定稠密子集。若只在有内点的一个区间假设等号，以下证明也给同律。特别在所列前提下，Comparator C 等价于对每一对实际切线都有 $J=1/2$。若再采用 07 端的[有限阶共轭稿](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，则只需对每个实际 $X$ 比较 $J(X,\sigma_2 X)$ 和 $J(X,\sigma_3 X)$。

## 同步伸缩与水平平移

直接从共同原格序列 $R\to\infty$ 和 $hR\to\infty$ 看，$\sigma_h X$ 的正壁场是 $X^+(h\,\cdot)/g_X(h)$，位移则是 $h^3 D^{(X)}(h\,\cdot)$。前者按[内部正壁极限](mouth.md)，后者对分离内积和各有限格窗配对按[反向投影 (3)](../obstacle/pair.md)传递。更具体地，用同一小内磁窗缩到壁点，先以 $R^{-3}\chi$ 标定，再按 $(hR)^{-3}\chi$ 标定，两份磁单位的比在窗与标定中消去，只留下 $h^3$。此论证只把同一列切线换读数宽度，不要求它自己伸缩不变。因此同步伸缩后，$\mathcal V$ 和 $P$ 对应于原空间的同一子空间和投影。

置 $\alpha_h(x)=h^{-1}\alpha(x/h)$，$\phi_c(z)=e^{-cz}$，$c=1/h$，并令
$$
              n_i(h)=\|M_i(\alpha_h,\phi_{1/h})\|_2.
$$
将 (1) 的等号换回原两份片空间，可知
$$
    \begin{aligned}
       M_1(\beta,\phi_{1/h})/n_1(h)+M_2(\beta,\phi_{1/h})/n_2(h)
                                      &\in\mathcal V,\\
       M_1(\beta,\phi_{1/h})/n_1(h)-M_2(\beta,\phi_{1/h})/n_2(h)
                                      &\perp\mathcal V
    \end{aligned}                                                  \tag{3}
$$
起初 $\beta=\alpha_h$，随后可取任意水平光滑紧支测试。说明后一步。$P$ 与水平平移对易，故两侧性质保持于所有水平平移。对任一固定 $f=\phi_c$，水平零时二点
$$
      x\longmapsto \int f(z) K_{i,|x|}(z,w) f(w)\,dz\,dw
$$
在实轴绝对可积。小距离用 $C\|f\|_2^2 |x|g_{X_i}(|x|)^2$，大距离用 $C\|f\|_1^2g_{X_i}(|x|)^2$。于是 $\beta\mapsto M_i(\beta,f)$ 对普通水平 $L^2$ 连续。$\widehat\alpha_h$ 为非零整函数，实轴零集测度零，故平移张成在水平 $L^2$ 稠密。确实若正交，一维 Fourier 变换后与 $\overline{\widehat\alpha_h}$ 乘积的逆变换恒零，该一次可积乘积必零。这样得到 (3)。

## 壁点消去归一化

将 (3) 第二行与一枚总位移 $D(0,s)$ 配对，$s>0$。只用该向量属于 $\mathcal V$，不要求单份位移对 $\mathcal V$ 有指定的投影。令 $\beta$ 缩到零点，按[正壁锚 (B)](linear.md)，得
$$
     \frac{n_1(h)}{n_2(h)}
      =\frac{B_1(s,1/h)}{B_2(s,1/h)},\qquad
     B_i(s,c)=\int_0^\infty e^{-cz} b_{i,s}(0,z)\,dz .              \tag{4}
$$
$B_i(s,c)>0$。对同一份的任意 $c,c'>0$，
$$
       \lim_{s\downarrow0}\frac{B_i(s,c)}{B_i(s,c')}=1 .
$$
确实 $s<z<2s$ 的积分至少为 $C_c^{-1}s^{-2}g_{X_i}(s)$，随 $s\downarrow0$ 发散。对 $z\ge\delta>0$ 的两份尾积分则一致有界，仍由 (B)。$0<z<\delta$ 上两个指数权之比一致趋一。故 (4) 对所有给定 $h$ 都是同一常数 $d>0$。这里只比较同一份内部两种高度权，无需假定两条切线的磁单位在短距可比。

于是 (3) 乘 $n_1(h)$ 后，对任一实 $f\in L^2(0,\infty)$ 及任一光滑紧支 $\beta$ 都有
$$
   M_1(\beta,f)+d M_2(\beta,f)\in\mathcal V,\qquad
   M_1(\beta,f)-d M_2(\beta,f)\perp\mathcal V .                    \tag{5}
$$
因为 $\{\phi_{1/h}\}$ 在高度 $L^2$ 的闭张成为整空间，只须参数集在正轴上有聚点。对任一正交函数，其 Laplace 变换在开右半平面全纯，在指定参数集为零。解析唯一性和正实部固定的竖线上 Fourier 唯一性即得函数为零。用[高度估计 (1)](linear.md)传递这一稠密性。这里乃至下节可只保留有界紧支高度 $f$。

## 从和与差到整场

对任意零时紧支窗，记相应的两份中心化和、差为 $M_+,M_- $，权如 (5)。有
$$
           P M_+ G=M_+G,\qquad P M_- G=0
                    \qquad(G\in\mathcal V\cap L^4).                \tag{6}
$$
为避免循环，明确指出只用[单侧条件期望](horizontal.md)，不需要 (M)、(S) 或 (L)。将该窗支撑放在某右楔中，截断对应乘法为 $A_n$，将其单侧期望写为 $B_n$。$B_n$ 保持自伴，$B_n\Omega\to M_+\Omega$ 或 $0$。对任一对侧循环代数中有界 $C$，
$$
      B_n C\Omega=C B_n\Omega\longrightarrow
                    M_+ C\Omega\ \text{或}\ 0 ,
$$
使用了 $M_+$ 的谱投影也和 $C$ 对易。又 $B_n G=P A_n G\to P M_\pm G$，因为磁窗有四次矩。由伴随性和 $C\Omega$ 的稠密性得 (6)。一般紧支窗先取可分窗有限和，再由相应的片迹绝对窗矩界逼近。

因此零时片上含恰一枚差、其余为和的乘积期望为零，所求子积含差时亦然。由累积量分区和两份独立性，对任意 $n\ge2$，
$$
       \kappa_{n,1}^+(F_1,\ldots,F_n)
                    =d^n\kappa_{n,2}^+(F_1,\ldots,F_n).
$$
将各窗一起沿正高度移到无穷，得到无壁面同一关系。这里可先用非负窗的指数矩和全正臂控制正壁影响，再极化。无壁面二点在轴距一相等，故 $d=1$。无壁奇一次矩都为零，整份面律由指数矩确定。采用 t13s [单面重建](../../20261211-tangent-uniqueness/fk/single.md)得 (2)。

若所有切线对的 (1) 取等，实际切线族对共同伸缩封闭，故由 (2) 得同一归一律，再按[量词换算](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得全正实格距、全部混合矩和任意正单位下的非零弱切线结论。反向若 C 成立，归一磁切线唯一，伸缩换单位给该条切线自身的尺度律。对两份同律的正壁用[双份正壁 (5)](product.md)及所引共形输入，投影每份磁窗恰为两份和的一半，故 (1) 取等。最后若只比较二倍和三倍的轨道对，先在每条轨道上用 (2)，得到每条切线在两种倍率下各自不变。由 $\log 2,\log 3$ 的无理比和伸缩连续性得到全部正倍率，再按 07 [排慢漂移的条件稿](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)得 C。此最后版本另承担该稿的全部待审前件。
