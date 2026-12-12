# 接触矩阵退化时的周期源和常面源

**条件定理。** 用[短时接触 (1)–(11)](contact.md)、[正面源 (1)–(9)](profile.md)、[远核分段 (3)–(6)](remote.md)、[定频稿 (2)–(3)](frequency.md)、[标记势 (1)](potential.md)，本端[奇差 (1)–(5)](../mirror/current.md)，t13s [单面重构](../../20261211-tangent-uniqueness/fk/single.md)、[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)，t13t [磁点外估](../../20261211-conformal-locality/local/point.md)及其前提。所有命题都针对一条实际归一切线。$P_s=e^{-sA}$，$\xi$ 为真面磁迹，$V$ 是伸缩修正，$m_{X,H}(x),v_{X,H}(x)$ 是在非负面源 $H$ 倾斜下 $\xi(x),V(x)$ 的均值。无穷面源指按正面源稿耗尽的极限。

## 结论

对 $X$ 假设接触系数 $k_2(X)=h(X)^2$，令 $\lambda=h(X)$。对任意有界非负周期面源 $H$，周期胞记为 $Q$，
$$
 \boxed{\qquad
       \int_Q v_{X,H}(x)\,d^2x=\lambda\int_Q m_{X,H}(x)\,d^2x .
 \qquad}                                                         \tag{1}
$$
可以先取光滑周期函数，也可直接用有界可测周期源，所有趋近都允许按面积零集修改。特别地，用[正面源稿 (8)](profile.md)的常源每面积压强 $p_X$，有
$$
 \boxed{\qquad
     p_X(t)=p_X(1)t^{2/(2-\lambda)}\quad(t>0),\qquad
     g_X(r)\asymp r^{-\lambda}\quad(r>0),\qquad
                  \alpha\le\lambda\le\beta .
 \qquad}                                                         \tag{2}
$$
这只给磁二点的统一可比，并未识别其精确尺度律。式 (1) 测量每个周期源的零次 Fourier 系数。[高阶矩稿 (4)](tail.md)的非固定点见证使用非零频率，故还不能直接接上。

## 固定域内任意强度的源

取充分小的固定圆盘 $B$ 及实光滑紧支 $\chi$，$\chi=1$ 于包含 $B$ 的稍大盘。若 $H\ge0$ 有界且支于 $B$，则
$$
 \boxed{\qquad
       \left|\int\chi(x)[v_{X,H}(x)-\lambda m_{X,H}(x)]\,d^2x\right|
                            \le C_\chi .
 \qquad}                                                         \tag{3}
$$
重要的是右边不依赖源的强度和形状，也不依赖满足假设的实际归一切线。以下证明 (3)。记
$$
 Z=e^{\xi(H)}/E e^{\xi(H)},\qquad
 W=V-\lambda\xi,\qquad B_1=1-P_1 .
$$
$Z$ 是只读 $B$ 内真面记录的非负二次读数，用面积窗逼近及磁指数矩。对固定实光滑紧支 $f$，设 $f_R(x)=R^{-1}f(x/R)$。由[短时接触 (11)](contact.md)，
$$
                         \|B_1^{1/2} W(f_R)\|\longrightarrow0 .
$$
另有
$$
        \sup_{R\ge1}\left\|B_1^{1/2}
                    \int f_R(z)\tau_z Z\,d^2z\right\|<\infty        \tag{4}
$$
对每个固定 $Z$ 成立。确实 $\langle Z,B_1\tau_z Z\rangle$ 对 $z$ 可积。在有界区间用二次范数，$|z|=r\gg1$ 时将两组有界支撑从竖向相同高度改至相差一。以沿 $z$ 的方向作物理时间，在两组各自距支撑 $r/4$ 的两平面切开。两份中心化预测的二次范数均至多 $C g(r)$，因为任一外部记录下归一正似然的均值与一相差 $O(g(r))$，用内外相对表。两切面间还留长度 $\gtrsim r$。原竖向变成横向，平移差的乘子由谱锥乘中间传递给 $C/r$，因为 $|e^{ip_3}-1|\le |p_3|\le a$，$a$ 是新时间谱变量。因此远处核至多 $C g(r)^2/r$，由 $2\alpha>1$ 可积。对非有界 $Z$ 可先在固定 $H$ 时用正截断归一，再按二次收敛传递。卷积行和及 $\|f_R\|_2=\|f\|_2$ 得 (4)。

取 $\|f\|_2=1$，由 Cauchy 和平移协变，
$$
   \lim_{R\to\infty}
     \langle W(\psi(\cdot/R)),B_1 Z\rangle=0,\qquad
             \psi(u)=\int f(w+u)f(w)\,d^2w .                      \tag{5}
$$
$\psi(0)=1$。式 (5) 没有给两份未相减的一次积分各自收敛。要由它得到 (3)，必须在远区作共同扣除。

## 远区的共同主项

写 $M_s(x)=E[X(x,s)Z]$，$L_s(x)=E[V(x)P_s Z]$，$s=0,1$，因此 $M_0=m_{X,H},L_0=v_{X,H}$。$M_s$ 是磁点配对，$L_s$ 先按分布解释。任一上确界至多一、支于 $r\le |x|\le2r$ 的光滑窗 $\theta$，$r\gg1$，满足
$$
 \left|\left\langle L_1+\tfrac12 x\cdot\nabla M_1,\theta\right\rangle\right|
                  \le C(1+\log r) r g(r)^2 .                        \tag{6}
$$
先说明它足够。由[定频稿 (2)–(3)](frequency.md)，$|L_0+x\cdot\nabla M_0/2|\le C g(r)^2/r$，其中只要 $H\ge0$ 且支于固定盘，原证明对 $H$ 一致，因为末项用 $L_0$ 吸收。对磁点在高度 $0\le s\le1$ 取一次高度微分并可再取一次水平微分，分离壳和相对混合给
$$
           |M_1-M_0|+r|\nabla(M_1-M_0)|\le C g(r)^2/r .
$$
故 $L_0-L_1-\lambda(M_0-M_1)$ 在各远环的有界权配对可一致求和。又 $P_1 Z$ 有一致的二次范数上盖。确实 $B$ 取得充分小，在正高度一的源支撑周围取固定半径小于 $1/4$ 的清洁壳，对外部预测后可用有界正代表，代表上界由内外相对表和 $E Z=1$ 给出。同理 $P_{1/2} Z$ 也成立。在固定紧片内，$W$ 对光滑窗的二次上盖统一，见[标量稿 (1)](scalar.md)，故 $P_1 Z$ 的配对可统一控制。$M_0,L_0$ 在避开源支撑固定距离的紧片上由磁点外估及[正源稿 (4)](profile.md)统一有界，后者只取远于固定距离的环带。于是 (5) 先在固定紧区送 $R\to\infty$，再用上述一致远尾，得到 (3)。

## 正高度的二次位置权

证明 (6)。取共同正磁参考，记 $Q_1=M_1^{\rm ref}$、$M=M_2^{\rm ref}$ 为两种标记，$k$ 是同一参考的两点核。下式中 $M$ 不带下标，避免与磁点配对 $M_s$ 混淆。记
$$
         J(x,y)d^2x\,d^2y
                =E[k(x,y)Q_1(dx) M(dy) D_y P_1 Z] .
$$
按刚才的有界壳代表及 07 [全局比较](../../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)，有 $|D_y P_1 Z|\le C D_y u_{A_1^0}$，常数统一。可用正磁窗或由清洁 Harnack 用高度一固定中心处的磁点作上盖。按[远核分段 (4) 和 (6)](remote.md)取 $s=1$，得到以下上盖，$u=1\vee |y|,\ b=|x-y|$，
$$
 \frac{|J(x,y)|}{C g(r)^2}
    \le\begin{cases}
       r^{-2} b^{-3},& b<c r,\\
       r^{-2} u^{-3},& u<c r,\\
       r^{-5},& c r\le b,u\le C_0 r,\\
       r b^{-6},& b,u\gtrsim C_0 r .
    \end{cases}                                                    \tag{7}
$$
只在离开 $x=y$ 后使用密度。上盖是两份正磁端的估计，不对归一正似然求导。由[标记势 (1)](potential.md)，
$$
                         L_1(x)=\int |y-x|^2 J(x,y)\,d^2y.
$$
绝对积分在远环由 (7) 控制。另有一次矩式，作为远区分布，
$$
             \partial_i M_1(x)= 2\sum_d
                   \int_{d\le b<2d}(y_i-x_i)J(x,y)\,d^2y .        \tag{8}
$$
这里各 $d$ 从二幂档中取，**先在每一档内保留符号**。确实由[奇差稿 (1)–(5)](../mirror/current.md)，将入口 $C_i(0,f)$ 与 $D P_1 Z$ 配对，梯度投影给 $D A^{-1}\partial_i\xi(f)$，故配对为 $\langle\partial_i\xi(f),P_1 Z\rangle$。标记端先作用 $S_{1/2}$，再与 $D P_{1/2}Z$ 配对即可，因交织成立。后者范数一致有界，可用 $\|P_{1/4} Z\|_2\le C$ 和谱定理。最初选择 $B$ 时一并保证此高度的正壳代表。由同稿 (4) 和正时间平滑，对任意 $0<\epsilon\le1/4$，式 (8) 中 $d\le\epsilon$ 的和与任意紧支窗 $a$ 的配对绝对值至多
$$
                      C\epsilon^{\eta}\|a\|_2                     \tag{9}
$$
某个 $\eta>0$。这里用的是逐档 $S_{1/2}$ 后的上盖，可先在正磁高度取极限。无需在一次权对角假设绝对可积。

取 $\epsilon$ 为 $r^{-N}$ 附近的二幂，$N$ 固定充分大。由于 $\|x_i\theta\|_2\le C r^2$，(8) 的省略项至多 $C r^2\epsilon^\eta$，可使它小于 $r g(r)^2$。$L_1$ 的同一小档由 (7) 至多 $C\epsilon g(r)^2$。其余各档合并两权，成为 $y\cdot(y-x)$。在 $b<c r$ 的单个剩余档取绝对值，$|y\cdot(y-x)|\le C r b$，按 (7) 支付 $C r g(r)^2$，共有 $O(1+\log r)$ 档。在 $u<c r$ 的单个二幂档用 $C r u$，同样至多 $C r g(r)^2$。两距均与 $r$ 同阶时用 $C r^2$。均远大于 $r$ 时用 $C b^2$ 后对 $b$ 求和。这两部分总费用各至多 $C r g(r)^2$。证明 (6)。

## 扩成任意周期胞

回到 $X$。取 $\epsilon\downarrow0$ 及实际切线 $Y=X_{[1/\epsilon]}$，记 $G=g_Y(\epsilon)=1/g_X(1/\epsilon)\to\infty$，有 $Y_{[\epsilon]}=X$。按[接触稿 (11) 后](contact.md)，$Y$ 仍满足退化条件且系数仍为 $\lambda$。在 $Y$ 上用
$$
             H_\epsilon(x)=
               \frac{\mathbf1_B(x)}{\epsilon^2 G}H(x/\epsilon).
$$
正源稿 (6) 的远源扰动界及长度换元，与[高阶矩稿 (6)](tail.md)相同，给出在 $B$ 的内紧集上一致的
$$
 \begin{split}
     G^{-1}m_{Y,H_\epsilon}(x)&=m_{X,H}(x/\epsilon)+o(1),\\
     G^{-1}v_{Y,H_\epsilon}(x)&=v_{X,H}(x/\epsilon)+o(1).
 \end{split}
$$
在 $\overline B$ 外的紧集，右边主项换为零。两份左侧在全平面一致有界，常数可依赖固定的 $\|H\|_\infty$。如果 $H$ 仅有界可测，有限紧区指数源及双法向配对先按几乎处处的有界逼近和磁指数矩取得，远尾估计与光滑模无关。将 (3) 在 $Y$ 上除以 $G$，去掉任意薄边带后按周期均值公式，得到 $|B|$ 乘 (1) 两侧之差除以 $|Q|$ 为零。故 (1) 成立。

取常数源 $t>0$，则 $\lambda=v_X(t)/m_X(t)$。由[正源稿 (1)](profile.md)，
$$
              \lambda=2(1-p_X(t)/(t p_X'(t)))\in[c,1-c],
$$
积分得 (2) 的压强式。令 $t=1/(r^2 g_X(r))$，则 $p_X(t)\asymp t g_X(r)=r^{-2}$，且 $p_X(1)\asymp1$，解出 $g_X(r)\asymp r^{-\lambda}$。最后用滑动幂在无穷端比较得到所列范围。证毕。
