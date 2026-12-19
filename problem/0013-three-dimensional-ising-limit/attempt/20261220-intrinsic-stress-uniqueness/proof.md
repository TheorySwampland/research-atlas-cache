# 从局域真空向量到径向守恒张量

## 0　命题、约定和输入

固定题设的三维最近邻零场临界 Ising 磁极限。写 $X$ 为欧氏磁场，$\sigma$ 为其实时间场，$\Delta=\Delta_\sigma$。内积对第二槽线性。实时间坐标为 $(t,x,y)$，度规 $\operatorname{diag}(1,-1,-1)$，欧氏坐标为 $(\tau,x,y)$，$t=i\tau$。实时间正平移用 $e^{itH}$，$H\ge0$。$D$ 专指径向能量。从左到右的真空乘积中，虚时间递增。张量一律用下标，重复指标求和。

**定理。** 在以下磁场与已构造应力的输入下，任一满足题设的 $S$ 都有唯一的 $c\in\mathbb R$，使每个紧支光滑张量窗 $f$ 上
$$
 \overline{S(f)|_{\mathcal D_S}}
     =\overline{cT(f)|_{\mathcal D_\infty}},\qquad
 \mathcal D_\infty=\bigcap_{m\ge0}\operatorname{Dom}(1+H)^m .
 \tag{0.1}
$$
这里 $\mathcal D_S$ 指题设含真空的联合不变域，$c=0$ 时右端是全空间的零算子。纯磁场多项式真空域是两边的共同图核。若 $S$ 也归一到单位平移荷，则 $c=1$。只要求矩阵元时可止于引理 10 的前半。

**输入表。** 以下行号以提交 bacc75d7ef13f3b58ed085d159c893bee8aef3c1 为准，路径相对同题的 attempt 目录。这里把指定稿中的候选结论逐项作为输入，未在此重证其全部上游。文中未用任何清单外文件作已核对的定理。

* **M**　磁场的全阶 Möbius 协变、Wick 可积上盖和 OS 与 Wightman 的一致性。用 $0<\Delta<1$，指定稿实际给 $1/2<\Delta<3/4$。见 20261211-conformal-locality/radial/space.md 第 3–13 行、20261211-conformal-locality/escape/current.md 第 3 行以及 20261211-ising-kac-fold/modular/energy.md 第 58–79 行。全阶协变是这些页使用的前件，单凭二点幂律推不出。
* **R**　radial/space.md 第 25–51 行的球面条件独立、反射内积、传递半群及固定正时间有界核。采用其第 53 行的真空唯一性。径向谱离散且有限区间内有限重。采用 20261211-conformal-locality/choice/drift/spectrum.md 第 22–36 行的磁窗生成元计算，下文重述所需的闭包步骤。主证明不用该页的峰列或其 $R^{-3}$ 估计。
* **W**　上述 modular/energy.md 第 25–55、70–101 行的磁场能量界、核和磁场局域网，modular/wedge.md 第 13–57 行的楔实子空间等式。第 2 节给出原磁场网所需的球到楔包含的直接证明。若把局域从属理解为楔交内核增广网，另取 wedge.md 第 69–101 行与 20261211-ising-c4-03-even-channel/ray/fixed.md 第 11–34 行的同心菱形共轭等式。无需该页的纤维生成元。
* **T**　20261211-ising-c4-08-even-spectrum/operator.md 第 3–45、78–100 行的 $T$、图界、从属和严格时间序 Wick 识别，20261211-conformal-locality/local/point.md 第 19–32 行、radial/primary.md 第 19–30 行、radial/coefficient.md 第 18–48 行所给的点代表、非零普通偶应力态及其识别。另取同一尝试 stress/contact.md 第 40–56、71–76 行的单应力磁 Ward 公式和 $\Delta_0=\Delta$ 时分布无迹。单位和符号用该式。只对原来的 $T$ 用这些性质。
* **F**　20261216-stress-observable/fusion.md 第 3–19 行，题面允许采用的翻号偶普通自旋二、能量三初级多重态重数为一。第 17 节另给以严格偶隙代替 F 的推导。
* **L**　只在第 11 节使用题设的格点来源，即在反射对称自由盒穷尽下，由同一正归一化的格点磁窗取得极限律。对固定窗联合矩的收敛在该节处理。若改用已知谱隙，所需替代命题见 gap.md。

M、R、W、T 中未列入许可清单的上游结果均为尚未核对的输入。后面的证明分三层。第 1–8 节给出场到态，第 9–10 节证明态到场，第 11–16 节解决剩余字符。构造映射时，所有共形换元只作用于磁场。

## 1　两个反射空间和一枚阻尼点

**引理 1（Wightman 真空点）。** 设 $A$ 是题设联合场的任一分量。对每个 $s>0$，
$$
 b_s^A(z)=e^{-sH}A(z)\Omega,\qquad z\in\mathbb R^{1+2}
 \tag{1.1}
$$
有强光滑的向量值解释。若 $f_r(z)=r^{-3}f(z/r)$，$f$ 光滑紧支，则
$$
 \lim_{r\downarrow0}e^{-sH}A(f_r)\Omega
       =\left(\int f\right)b_s^A(0)
 \tag{1.2}
$$
为强极限。多个磁场的有序正虚时向量也可逐点取值。每一阶在任一非空开有序实欧氏盒取值，合并所有阶和真空，复张成稠密。

**证明。** $A(\cdot)\Omega$ 是 Hilbert 值温和分布，范数的连续性由二点分布给出。平移协变和谱条件使其 Fourier 支撑在闭前锥，取相位 $e^{ip\cdot z}$。在该锥的邻域插入等于一的光滑截断，在大动量处只留 $p^0>|p|_{\rm Eucl}/3$。乘 $e^{-sp^0+ip\cdot z}$ 后连同一切 $z$ 导数都是 Schwartz 测试。谱演算先在紧能带上验证这正是 (1.1)，再穷尽。由连续性得 (1.2)。多点用首点和相邻差作变量，每个变量均有相同的谱支撑，见 W 中 energy.md 第 60–77 行及 wedge.md 第 32 行。于是有序管内全纯，且有原温和分布作边值。任一向量消去所述各阶开盒，就由开全实片的唯一性消去各阶整管，再消去磁多项式真空域。用此域稠密即可。这里没有估计 $A$ 在任意非真空输入上的范数。$\square$

记 $\theta(\tau,x,y)=(-\tau,x,y)$，$jz=z/|z|^2$。对欧氏 Möbius 映射 $g$ 记长度倍率为 $\omega_g$，磁换元为
$$
 U_g X(z)=\omega_g(z)^\Delta X(gz).
$$
$U_g$ 在概率空间上按乘积延拓。写 $[F]_+$ 为正半空间 OS 向量，$[F]_B$ 为单位球内径向向量。$B$ 为欧氏开单位球。由 M、R，
$$
 \langle[F]_B,[G]_B\rangle
   =\mathbb E[\overline{U_j F}G],\qquad
 [F]_B=\mathbb E[F\mid\mathcal G],\qquad
 [U_r F]_B=r^D[F]_B\quad(0<r\le1).
 \tag{1.3}
$$
$\mathcal G$ 是单位球面所有开薄壳资料之交，径向空间为 $\mathcal H_B=L^2(\mathcal G)$。$U_r$ 在此表示欧氏磁伸缩。以下不会把一个未构造的 $S$ 欧氏随机变量放进 (1.3)。

## 2　将局域实向量送到右楔

取 $W_+=\{x>|t|\}$，$Q=\{|t|+\sqrt{x^2+y^2}<1\}$。写 $\rho$ 为反射 $x$，$R_\alpha$ 在 $(\tau,x)$ 平面作用为
$$
 (\tau\cos\alpha+x\sin\alpha,\ x\cos\alpha-\tau\sin\alpha),
 \qquad R=R_{\pi/2}.
$$
定义
$$
 h(z)=\frac{(2\tau,\,1-|z|^2,\,2y)}{1-2x+|z|^2},\qquad k=Rh .
 \tag{2.1}
$$
$h$ 的倍率是 $2/(1-2x+|z|^2)$。可由以 $e_x$ 为心的反演接正交变换、伸缩及平移直接计算。$h\theta=\theta h$，$hj=\rho h$，$hB=\{x>0\}$，$kB=\{\tau>0\}$，$kj=\theta k$。故
$$
 V_h[F]_+=[U_h F]_+,\qquad V_k[F]_B=[U_k F]_+
 \tag{2.2}
$$
分别是物理空间的酉、从 $\mathcal H_B$ 到物理空间的酉。事实上反射内积相同，逆换元给满射。先用紧支磁窗，边界极点无须取值。磁翻号与两映射交织。

**引理 2（局域包含）。** 对磁场网 $\mathcal W$，
$$
 V_h\,\mathcal W(Q)\,V_h^*\subset\mathcal W(W_+).
 \tag{2.3}
$$
若采用 W 所述增广网，左边的 $\mathcal W(Q)$ 也可换成 $\mathcal A(Q)$。

**证明。** 实时间映射 $h_M$ 是把 (2.1) 中 $\tau$ 换成 $t/i$ 并把输出首坐标乘 $i$。分母 $d=(1-x)^2+y^2-t^2$ 在 $Q$ 内为正，像点的 $x'-|t'|$ 等于 $((1-|t|)^2-x^2-y^2)/d>0$。它保持时向，因共形、$Q$ 连通且在零点保持时向。逆映射的分母为 $(1+x')^2+y'^2-t'^2$，记该分母为 $d'$。若 $x'>|t'|$，则 $d'-2|t'|>0$ 且
$$
 (d'-2|t'|)^2-(x'^2+y'^2-t'^2-1)^2-4y'^2=4d'(x'-|t'|)>0 ,
$$
故逆像在 $Q$ 内，得 $h_M Q=W_+$。

增广网的情形可直接用 W 的菱形共轭。具体地 $h_M^{-1}$ 的空间纵坐标分子为 $x'^2+y'^2-t'^2-1$，时间和横坐标分子为 $2t',2y'$。这就是沿 $x$ 方向的纯空间特殊共形变换 $K(e_x)$，继以二倍伸缩和 $-e_x$ 平移。fixed.md 第 22、26–34 行以零面换元识别该酉，wedge.md 的 (1)、(5) 把右半面和圆盘分别识别为楔和增广菱形。故 $V_h^*\mathcal W(W_+)V_h=\mathcal A(Q)$。此支使用那里的零面重建前件。

下面对题设通常的磁场网给出不经增广网的证明。对任意有限个 $F_i\in C_c^\infty(Q)$，定义
$$
 F_i^h(h_M z)=\omega_{h_M}(z)^{\Delta-3} F_i(z).
$$
则
$$
 V_h\sigma(F_1)\cdots\sigma(F_n)\Omega
    =\sigma(F_1^h)\cdots\sigma(F_n^h)\Omega.
 \tag{2.4}
$$
说明实边界为何可取。将所有实点限制在 $Q$ 内一个含零和各支撑的凸紧集的稍大开邻域，闭包仍在 $Q$ 内。取 $z_i=p_i+i\epsilon c_i e_0$，$c_i>0$ 逐个选得充分大。因 $Dh_M(p)e_0$ 在开前锥一紧集中，可使 $c_1Dh_M(p_1)e_0$ 及每个相邻差 $c_iDh_M(p_i)e_0-c_{i-1}Dh_M(p_{i-1})e_0$ 一致严格在前锥内。固定各 $c_i$ 后取 $\epsilon$ 充分小。变换前后的两组复点均在有序管内，$p_i$ 可沿直线回零。零附近取开纯欧氏片，由 (2.2) 的磁点式得全纯向量等式，再沿上述路径延拓。倍率的幂沿正分母取支。

变换侧以 $q_i=\Re h_M(z_i)$ 换实变量。该换元在有关紧集上 $C^\infty$ 趋于 $h_M$，可分片作换元。首点和相邻差的虚部是 $\epsilon b_j(q,\epsilon)$，$b_j$ 一致在开前锥紧集，任意固定阶导数有界。在相应 Fourier 变量 $\lambda_j$ 上，乘第 1 节的锥截断，略放宽锥时仍有
$$
 \left|\exp(-\epsilon\textstyle\sum_j b_j\cdot\lambda_j)\right|
 \le C\exp(-c\epsilon\textstyle\sum_j|\lambda_j|).
$$
$q$ 导数只多出 $\epsilon\sum|\lambda_j|$ 的多项式。以实差变量分部积分任意次，含任意固定 $\lambda$ 导数的测试 Fourier 变换皆有一致任意阶速降。紧频上各阶导数收敛，再以多一阶速降去尾，得到 Schwartz 收敛。故可对原向量分布取极限，Jacobian 给出 $F_i^h$。这证明 (2.4)。

对任一非空开集 $O$，其中的纯磁多项式真空域 $\mathcal P(O)$ 稠密。为明确这里用的实边界唯一性，可把各阶实点限在开乘积盒，改成首点和相邻差小盒。对其内任一紧支测试作小平移，零边值的卷积沿每一未来类时方向在上半平面全纯且连续到实轴。零区间经 Schwarz 反射给整条直线为零。逐个差变量用三个线性独立的未来类时方向，将开盒延至全空间，再取近似单位。由此恢复该阶的全部实边界。对所有阶同时使用，再用磁场循环性给出所述稠密性。又 $\mathcal P(O)$ 是 $(1+H)^m$ 的图核，对任意 $m\ge0$ 成立。先在 $O'\Subset O$ 取稠密向量，作支撑足够小的光滑时间卷积。卷积从 Hilbert 空间有界到该图空间，平移的有限和在图范数逼近卷积，最后让卷积趋于恒等。这里磁窗向量在 $\mathcal D_\infty$，由 W 保证。

由 W 的磁场能量界 $\|\sigma(F)(1+H)^{-p}\|<\infty$（某个 $p<1$）及在 $\mathcal D_\infty$ 上的本质自伴性，上述域也是实磁窗的核。故 (2.4) 在 $Q$ 和 $h_M Q$ 的两份核上交织实磁窗，闭包和有界谱函数亦交织。得 (2.3)。整个证明没有把 $h_M$ 作用在 $S$ 的分量上。$\square$


## 3　四分之一圈与外磁点

**引理 3（实局域向量的映射）。** 设 $B(s)=e^{isK}$ 实现右楔推进
$(t,x)\mapsto(t\cosh s+x\sinh s,x\cosh s+t\sinh s)$。置
$$
 E=e^{-\pi K/2},\qquad
 \mathfrak R\xi=V_k^{-1}E V_h\xi .
 \tag{3.1}
$$
若 $L$ 为闭对称算子，从属于 $Q$ 的局域代数，且 $\Omega\in\operatorname{Dom}L$，则 $\mathfrak R L\Omega$ 有定义，
$$
 \|\mathfrak R L\Omega\|\le\|L\Omega\|.
 \tag{3.2}
$$
$\mathfrak R$ 在其定义域复线性，但 (3.2) 仅对上述实向量主张。

**证明。** 令 $P_m=\mathbf1_{[0,m]}(|L|)$。$LP_m$ 是局域有界元，$LP_m\Omega\to L\Omega$，$(LP_m)^*\Omega=P_m L^*\Omega\to L\Omega$。故取自伴部分便把 $L\Omega$ 放进自伴局域元真空向量的实闭包。由引理 2 及 W 的右楔等式，$\eta=V_hL\Omega$ 满足
$$
 \eta\in\operatorname{Dom}e^{-\pi K},\qquad
 e^{-\pi K}\eta=J_W\eta ,
$$
$J_W$ 是楔反酉。谱定理给
$\|E\eta\|^2=\langle\eta,e^{-\pi K}\eta\rangle\le\|\eta\|^2$。
没有要求 $L$ 自伴。对复窗分实虚两项适用。$\square$

下面选定一组可同时用于全部内缩的外点。设 $Y=(y_1,\ldots,y_n)$，$y_i=(-a_i,-4,0)$，$2<a_1<\cdots<a_n<3$。各点允许在一个依赖于此组的开邻域内变化。约定 $n=0$ 为真空。记
$$
 V(Y)=\left[\prod_i |y_i|^{-2\Delta} X(jy_i)\right]_B,
 \qquad v(Z)=\left[\prod_i X(z_i)\right]_+
 \tag{3.3}
$$
（后式按正欧氏时间递增）。点向量由小磁窗极限定义。反射后的两组点互离，故由分离核连续性取极限。在这里也可用 (2.2) 化成严格有序的管内点。对球内 $L^2$ 读数 $F$，外部磁点与它的配对定义为外点小窗的极限。由 (1.3) 反演小窗后在径向范数中收敛，该极限恰为 $\langle V(Y),[F]_B\rangle$。这里没有把未涂抹的随机点当作概率 $L^2$ 函数。

**引理 4（只在磁腿上转动）。** 对上述每一阶缩小开邻域后，全部 $0<r\le1$ 及 $Y'=Y/r$ 均有
$$
 V_k V(Y')\in\operatorname{Dom}E,\qquad
 E V_k V(Y')=V_h v(\theta Y').
 \tag{3.4}
$$
特别地，只要 $\xi\in\operatorname{Dom}\mathfrak R$，
$$
 \boxed{\ \langle V(Y'),\mathfrak R\xi\rangle
            =\langle v(\theta Y'),\xi\rangle.\ }
 \tag{3.5}
$$
$V(Y)$ 的复张成在 $\mathcal H_B$ 稠密。

**证明。** 先检验排序。写 $y=(-a,x,b)$、$L=r-x$、$d=L^2+a^2+b^2$。$k j(y/r)=R\rho h(y/r)$ 的前两坐标是
$$
        1-2rL/d,\qquad 2ra/d .
$$
在 $x=-4,b=0,2<a<3$，两者为正，关于 $a$ 的导数为
$4rLa/d^2$ 和 $2r(L^2+b^2-a^2)/d^2$，均严格正。第一坐标减一再除以 $r$、第二坐标除以 $r$ 后在 $0\le r\le1$ 连续，严格的相邻差在紧区间上一致为正。故原先每个有限点组有一个对所有 $r$ 有效的开邻域。沿 $R_\alpha$，$0\le\alpha\le\pi/2$，时间及时间差是这两列的非负线性组合，始终严格为正。$\theta Y'$ 亦正时有序。

若 $Z$ 是前两坐标都正且分别递增的点组，
$$
 E v(Z)=v(RZ).
 \tag{3.6}
$$
事实上，实推进的管内作用由 Poincaré 协变给出。将推进参数取 $s+i\alpha$，作用在 $(i\tau,x,b)$ 上等于先欧氏转 $R_\alpha$ 再实推进 $s$，各虚差在开前锥。于是向量全纯，对固定点组在闭段邻域都有定义。对 $K$ 的有界谱投影 $P$，由实轴的一致性和全纯唯一性，
$P v(R_\alpha Z)=e^{-\alpha K}P v(Z)$。取 $\alpha=\pi/2$ 后让谱窗穷尽，右侧范数有界，谱定理给定义域和 (3.6)。这一步没有对任意未经阻尼的局域向量作复坐标代换。

更具体地，
$$
 V_k V(Y')=\left(\prod_i\omega_{kj}(y'_i)^\Delta\right) v(kjY').
$$
现在 $R k j=R^2\rho h=\theta h=h\theta$。对每枚磁点，(3.3) 中的 $|y_i'|^{-2\Delta}$ 正是 $j$ 的倍率幂。由长度倍率的链式法则，(3.6) 作用后总倍率是 $h\theta$ 的倍率幂。由 (2.2) 得 (3.4)。用 $E$ 自伴即得 (3.5)。最后 $V_k V(Y)$ 是一非零光滑因子乘正时间开点组的 $v$，因为 $kj$ 局部可逆。引理 1 给稠密性。$\square$

## 4　从小窗得到能量三的态

**引理 5（精确伸缩）。** 对题设 $S$ 的每一实分量和任意 $f\in C_c^\infty(Q)$，令
$$
 u(f)=\mathfrak R S(f)\Omega .
$$
对每个 $0<r\le1$，
$$
                        u(f_r)=r^{D-3}u(f).
 \tag{4.1}
$$
若 $\int f=1$，则 $u(f_r)$ 强收敛至一个与 $f$ 无关的 $u\in\ker(D-3)$。对任一 $Y$ 如引理 4、$s$ 严格介于零与 $\theta Y$ 首时间之间，
$$
 \langle V(Y),u\rangle
   =\langle v(\theta Y-s e_0),b_s^S(0)\rangle .
 \tag{4.2}
$$
右边表示把每一枚点都减去 $s e_0$。空积按真空解释。

**证明。** 原物理伸缩记为 $\mathcal U(r)$，约定
$\mathcal U(r) S(z)\mathcal U(r)^*=r^3 S(rz)$。
由磁场伸缩及 $j(y/r)=r j(y)$，
$$
 \mathcal U(r)^*v(\theta Y)=r^{-n\Delta}v(\theta Y/r),
 \qquad V(Y/r)=r^{n\Delta}r^D V(Y).
$$
对固定 $r$ 以 (3.5) 比较，
$$
 \begin{aligned}
 \langle V(Y),u(f_r)\rangle
 &=r^{-3-n\Delta}\langle v(\theta Y/r),S(f)\Omega\rangle\\
 &=r^{-3-n\Delta}\langle V(Y/r),u(f)\rangle\\
 &=\langle V(Y),r^{D-3}u(f)\rangle .
 \end{aligned}
$$
这给出 (4.1)，并无未证的无界算子交换。又
$v(\theta Y)=e^{-sH}v(\theta Y-s e_0)$。固定 $s>0$ 后由引理 1 知左边各配对趋于 (4.2) 右边乘 $\int f$。真空分量同样有界，事实上由伸缩和平移为零。

若 $u(f)$ 有能量低于三的投影，取最低的非零层 $d$。R 的离散性与谱定理给
$r^{3-d}u(f_r)\to\Pi_d u(f)\ne0$。与上面稠密集的配对均趋于零，矛盾。因此 $r^{D-3}u(f)\to\Pi_3u(f)$ 强成立。由 (4.2) 和稠密性知该极限只依赖积分。特别 $\int f=0$ 时极限为零。$\square$

**范围。** 此处的有界量是 $\|E V_h S(f)\Omega\|$。证明只用实局域性给出的模半圈定义域、严格伸缩和固定正虚时间的点极限。既没有给 $S$ 假定点壳代表，也没有将真空矩当作全能带估计。

## 5　径向微分和点代表

**引理 6（有限能域）。** 在 $\mathcal H_B$ 的有限能级代数直和 $\mathcal E$ 上，存在 $P_i,K_i,L_{ij}$ 满足
$$
 \begin{gathered}
 P_i^\dagger=K_i\ \text{（在此域配对）},\quad
 [D,P_i]=P_i,\quad [D,K_i]=-K_i,\quad
 [K_i,P_j]=2\delta_{ij}D+2L_{ij},\\
 [L_{ij},P_k]=\delta_{ik}P_j-\delta_{jk}P_i .
 \end{gathered} \tag{5.1}
$$
这里 $K_i$ 是径向降算子，与右楔的 $K$ 无关。若 $Dw=qw$，在中心 $a$、半径 $s$ 的球上置
$$
                Z_w(a;s)=s^{-q}U_{a,s}w,\qquad U_{a,s}\colon z\mapsto a+sz
 \tag{5.2}
$$
（$U_{a,s}$ 按磁换元理解）。对所有外部测试，缩小 $s$ 不改变配对。固定的有限能态满足 $\|Z_w(a;s)\|_\infty\le C_w s^{-q}$。其分离插入记作 $J_w(a)$，并且
$$
                 \partial_{a_i}J_w(a)=J_{P_iw}(a).
 \tag{5.3}
$$

**证明。** 先在支撑紧含球内且避开中心的光滑磁窗多项式上用平移、$j(z\mapsto z-t e_i)j$ 和旋转的导数。球反射给前两者互为形式伴随，故在商上良定义且可闭。$K_i$ 的单腿向量场是 $2x_i(x\cdot\partial+\Delta)-|x|^2\partial_i$。先对腿平移再变换，减去逆序，系数的微分为
$2\delta_{ij}(x\cdot\partial+\Delta)+2(x_i\partial_j-x_j\partial_i)$，即 (5.1)。旋转使基向量 $e_i$ 向 $e_j$ 转，给最后一式。乘积按 Leibniz 法则，涂抹按换元。记该域为 $\mathcal C$，由 Wick 上盖去掉原点任意小邻域，故稠密。

为说明有限能域的合法性，固定长度上限 $m$。对 $P,K$ 的任一单词 $A$，$\ell=\#P-\#K$，先在 $\mathcal C$ 有
$$
 A p(e^{-D})F=p(e^\ell e^{-D})AF .
$$
取连续紧支 $\varphi$，在 $[-m,\infty]$ 用 $p_n(e^{-x})$ 一致逼近 $\varphi(x)$。从右端最内一个生成元逐次用闭性，得到 $A\varphi(D)F=\varphi(D-\ell)AF$。旋转导数和 $D$ 对 $e^{-D}$ 对易，在 $\mathcal C$ 同样可传极限。选择 $\varphi$ 的支撑孤立目标能级及其有限次移位所需的谱点，结合有限重数和 $\Pi_q\mathcal C=\Pi_q\mathcal H_B$，得 (5.1) 及任意有限长度的共同图逼近。这里用的是 spectrum.md 第 22–36 行的论证。

由 (1.3)，半径 $s$ 到半径 $t>s$ 的外投影给 $s^{-q}(s/t)^q=t^{-q}$，由球面条件独立可对整个球外检验，于是 (5.2) 相容。固定 $\alpha>0$，$w=e^{\alpha q} e^{-\alpha D}w$，R 的有界核给 $L^\infty$ 界。

更具体地，若 $|a|+s<1$，定义
$$
 B_{a,s}[F]_B=[U_{a,s}F]_B.
$$
小球面的条件期望可以替代 $F$，因为大球面严格在其外。故 $B_{a,s}$ 是压缩，且随 $a$ 强连续（先取光滑磁窗）。在 $\mathcal C$ 有
$\partial_{a_i}B_{a,s}[F]_B=s^{-1}B_{a,s}P_i[F]_B$。
由刚才的图逼近和压缩性，将导数等式沿线段积分再取极限，得对 $w\in\mathcal E$ 同式。因此 $s^{-q}B_{a,s}w$ 的导数正好是 $s^{-q-1}B_{a,s}P_iw$。对任一与活动点有正距的外测试，先在中间插一枚固定球面，再换中心和单位，即得 (5.3)。多枚分离点各取互不相交的小球，逐枚换代表。其余固定代表有界，故可重复求导。对外磁点也可先取固定小磁壳，或用积分磁窗。这个论证从 R 推出所需平移微分，没有调用另一个平移正则性假说。$\square$

## 6　旋转型和径向散度

**引理 7（Wick 指标）。** 将引理 5 的实时间分量极限写成 $u_{\mu\nu}$，令 $b_0=i,\ b_1=b_2=1$，设
$$
                      w_{ij}=b_i b_j u_{ij}
                 \quad\text{（此式不求和）}.
$$
则 $Dw_{ij}=3w_{ij}$，并有
$$
 w_{ij}=w_{ji},\quad \sum_i w_{ii}=0,\qquad
 U_O w_{ij}=\sum_{a,b}O_{ai}O_{bj}w_{ab}\quad(O\in SO(3)),
 \qquad \sum_i P_i w_{ij}=0 .
 \tag{6.1}
$$
不预设 $O(3)$ 的延拓字符。这里 $U_O$ 是球面磁资料的自然旋转。

**证明。** 迹为 $-u_{00}+u_{11}+u_{22}=0$。在引理 4 的开外点组上令
$F_{ij}(Y)=\langle V(Y),w_{ij}\rangle$。由 (4.2)，这是最右端为 $S(0)$ 的有序 Wightman 管值乘 $b_i b_j$。左端按相反次序放 $Y$ 的各磁点，虚时间从最负到零严格递增。这个说明仅用联合场的谱条件，不要求已有一份包含 $S$ 的欧氏概率律。

记 $B_0=\operatorname{diag}(i,1,1)$。实 Lorentz 协变在管内成立，令实推进参数在零附近复化，管余量保证全纯。对欧氏小旋转 $O$，$B_0 O B_0^{-1}$ 就是相应的复 Lorentz 元（逐个坐标平面验证）。对下标用换基 $B_0$ 拉回，得到
$$
 F_{ij}(Y)=\sum_{a,b}O_{ai}O_{bj}F_{ab}(OY)
$$
只在 $Y,OY$ 均属于上述开点组时使用。又 $V(OY)=U_OV(Y)$。可对每一阶先把外点开集略缩小，再对小角求导。为避免不同阶允许角度不同，注意 $w_{ij}$ 都在有限维旋转不变的三能级。对每阶原开集的每组点在角度零处求导，稠密性给出整个向量的无穷小等式，沿三个坐标旋转积分得 (6.1)。

若把 $S$ 端点改为欧氏 $z$，在 $z=0$ 的小邻域内相应管值为 $F_{ij}(Y-z)$，由共同平移得到。实散度在管内仍为零，因为在 Fourier 变量上它是多项式恒等式。又 $b_i^2=-\eta^{ii}$，故
$$
 \sum_i\partial_{z_i} F_{ij}(Y-z)|_{z=0}
    =-b_j\,\big\langle \cdots\partial^\mu S_{\mu j}(0)\big\rangle=0 .
$$
另一方面 $F_{ij}(Y)$ 也是外磁点与 $J_{w_{ij}}(0)$ 的配对，由 (1.3)、(3.3)、(5.2) 给出。对 $z$ 小平移，配对仍等于 $F_{ij}(Y-z)$，因为 $Y-z$ 仍在开集。由 (5.3) 求导给 $\langle V(Y),\sum_i P_iw_{ij}\rangle=0$。也可先在该开集内涂抹再用分布导数。用稠密性完成证明。$\square$


## 7　守恒排除全部后裔

**引理 8（在能量三自动初级）。** 凡满足 (6.1) 的复向量组都满足 $K_bw_{ij}=0$。结论不需要给标量或矢量预设额外谱隙。

**证明。** 先给所用的低能表示论。有限维酉 $SO(3)$ 表示分为整数自旋 $l$。在能级 $q$ 内取 $\sum_i P_i\mathcal H_{q-1}$ 的正交补，恰为全部 $K_i$ 的核，称为初级子空间。这里 $\mathcal H_d=\ker(D-d)$。对自旋 $l\ge1$ 的一份初级，一级 Gram 矩阵除二是 $q\delta_{ij}+L_{ij}$，由 (5.1) 得到。在调和多项式变元 $X$ 中 $L_{ij}=X_j\partial_i-X_i\partial_j$。对任一非零 $l-1$ 次调和多项式 $p$，置
$$
 v_j=X_jp-\frac{|X|^2}{2l-1}\partial_jp.
$$
$\nabla^2(X_jp)=2\partial_jp$，$\nabla^2(|X|^2\partial_jp)=(4l-2)\partial_jp$，故各 $v_j$ 调和。且
$$
 \sum_jX_jv_j=\frac{l}{2l-1}|X|^2p,\qquad
 \sum_j\partial_jv_j=\left(l+2-\frac{2(l-1)}{2l-1}\right)p .
$$
将 $\sum_j L_{ij}v_j=\partial_i\sum_j X_jv_j-v_i-X_i\sum_j\partial_jv_j$ 代入，得到 $-(l+1)v_i$。正性给 $q\ge l+1$。这是 20261211-scale-rigidity/mirror/independent.md 第 48–52 行所需部分的展开。真空平移为零。因此能量一只有标量，能量二只有自旋零、一。更一般地，若 $0<d<1$，则 $\mathcal H_d$ 只有标量，$\mathcal H_{d+1}$ 的自旋一部全来自 $P_i\mathcal H_d$。

现在对 $\sum_iP_iw_{ij}=0$ 作用 $K_b$。旋转给
$$
 \sum_i L_{bi}w_{ij}
 =\sum_i(\delta_{bi}w_{ij}-w_{bj}
          +\delta_{bj}w_{ii}-\delta_{ij}w_{ib})=-3w_{bj}.
$$
故对易项与 $D=3$ 抵消，余下
$$
                         \sum_iP_i K_b w_{ij}=0.
 \tag{7.1}
$$
$K_bw_{ij}$ 是 $1\otimes2$ 到能量二的交织，数字指自旋。$1\otimes2=3\oplus2\oplus1$，可由旋转权 $(z+1+z^{-1})\sum_{m=-2}^2z^m=\sum_{l=1}^3\sum_{m=-l}^lz^m$ 验证。只有唯一的矢量耦合能留下，具体为
$$
 K_bw_{ij}=\delta_{bi}v_j+\delta_{bj}v_i-\tfrac23\delta_{ij}v_b .
$$
此式确实非零交织且在 $ij$ 上无迹，任意重数并入 $v$。代入 (7.1) 得
$$
 P_bv_j+\delta_{bj}\sum_iP_iv_i-\tfrac23P_jv_b=0 .
$$
取迹给 $\tfrac{10}{3}\sum_iP_iv_i=0$。交换 $b,j$ 再代回，得 $(1-4/9)P_bv_j=0$。而对每个固定 $b,j$，
$$
       \|P_bv_j\|^2=\|K_bv_j\|^2+4\|v_j\|^2 .
$$
于是 $v=0$。$\square$

**字符分解。** 径向磁资料的翻号 $\iota$ 与中心反演 $I:z\mapsto-z$ 是对易酉对合，均与 $D$、旋转对易。$\iota$ 与 $P_i,K_i$ 对易，$I$ 使二者变号。故在 $w$ 上用
$$
              \tfrac14(1+\epsilon\iota)(1+\pi I),
                 \qquad \epsilon,\pi\in\{+1,-1\}
 \tag{7.2}
$$
保持 (6.1) 与初级性。对秩二，$\pi=+1$ 是普通，$\pi=-1$ 是额外行列式字符，因为 $O(3)=SO(3)\times\{1,I\}$。概率复共轭保持所有实欧氏微分与投影，可再分实部和虚部。这里分解的是已经得到的磁径向向量，无需对不同实时间域取交来定义场的字符投影。

## 8　原应力的标尺

**命题 8a。** 引理 7 的识别把题设 $T$ 送到 T 输入中同一归一化的 $\mathsf T_{ij}$。特别，若其它三个字符为零，F 给 $w_{ij}=c\mathsf T_{ij}$，起初 $c\in\mathbb C$。

**证明。** 在严格有序的外点组上，operator.md 第 11、94–98 行的 Wick 相位是 $(-i)^{\#0}$。乘引理 7 的相位后正好消掉，(4.2) 右端为 $\langle \prod X(y_i)T^E_{ij}(0)\rangle$。radial/primary.md 的点态与这一外测试的配对正是此数，故由引理 4 的稠密性识别。也可直接把此等式作为 $T$ 的检测公式，无需先把 $T$ 的从属加强到原磁场网。其径向态非零，且 $\langle\mathsf T_A,\mathsf T_B\rangle=C_T A:B$ 在实极化上成立，$C_T>0$，见 radial/coefficient.md 第 20–31 行。F 给出实交织的一维性，复化后仍是一维。具体取 $A=e_1e_2^\top+e_2e_1^\top$，唯一系数由这一分量给出，再用旋转张成全部五个极化。$\square$

## 9　态到场的第一步

**引理 9（单边真空检测）。** 假设 $w_{ij}=c\mathsf T_{ij}$。对所有分量及所有紧支光滑窗，
$$
                         S(f)\Omega=cT(f)\Omega .
 \tag{9.1}
$$

**证明。** 固定 $s=1$，先对每个分量撤去相同的 Wick 相位。由 (4.2) 和命题 8a，
$$
 \langle v(\theta Y-e_0), b_1^S(0)-c b_1^T(0)\rangle=0 .
$$
$Y$ 的时间绝对值均大于二，减去一以后每阶仍有非空开有序盒，故由引理 1 得阻尼点向量相同。对任意实时空平移，$e^{-H}$ 与其对易，于是所有平移后的阻尼点相同。乘 $f$ 积分即得 $e^{-H}(S(f)\Omega-cT(f)\Omega)=0$。谱定理给 $e^{-H}$ 单射，完成证明。没有把 $e^H$ 当有界算子。

另一种表述是固定每一阶，开全实片上的分离核决定有序谱管内的全纯函数。在首点和相邻差上插入正虚差，再把它们送零，得到原 Wightman 分布。其唯一性也可逐个在紧频上去阻尼。因此不存在一份在这些管值上不可见、却改变 (9.1) 的接触分布。任意欧氏时间序乘积在碰撞集上的延拓可以有局域自由度，本证明并未断言那些延拓唯一。$\square$

## 10　局域性恢复定义域

**引理 10（矩阵元和共同核）。** 在 (9.1) 下系数为实，(0.1) 成立，且对每个 $f$，纯磁多项式真空域 $\mathcal P$ 是共同图核。

**证明。** 先取实 $f$。写 $L_f=\overline{S(f)|_{\mathcal D_S}}$，$M_f=\overline{T(f)|_{\mathcal D_\infty}}$。取包含支撑的一枚大菱形再取严格包含它的一枚楔 $W$。两闭算子均从属于 $\mathcal W(W)$，对 $T$ 使用 operator.md 第 78–90 行。$\mathcal W(W)'\Omega$ 稠密，由 W 的对楔循环性。对任意 $B'\in\mathcal W(W)'$，从属使 $B'\Omega$ 属于两者定义域，且
$$
                     L_f B'\Omega=cM_f B'\Omega .
$$
这是因为闭图对交换代数的对角作用不变。对 $\xi\in\operatorname{Dom}L_f\cap\operatorname{Dom}M_f$，由对称性，
$$
 \langle B'\Omega,L_f\xi\rangle
    =\langle L_f B'\Omega,\xi\rangle
    =\bar c\,\langle B'\Omega,M_f\xi\rangle .
$$
故交域上 $L_f\xi=\bar c M_f\xi$。取 $\xi=\Omega$ 与 (9.1) 比较。存在实 $f$ 使 $T(f)\Omega\ne0$，否则命题 8a 的检测和非零性矛盾。于是 $c=\bar c$ 且唯一。对复窗在原共同物理域上由线性得结论，亦可用 $\bar f$ 的形式伴随。到此已给出题面要求的矩阵元。

说明图核，避免把真空分离误用为闭扩张唯一。$\mathcal P$ 可取所有紧支磁多项式的线性张成，含于 $\mathcal D_S\cap\mathcal D_\infty$。由引理 2 的图核论证，$\mathcal P$ 在 $(1+H)^3$ 图范数下稠密。T 的图界
$$
                \|T(f)\eta\|\le C p(f)\|(1+H)^3\eta\|
$$
使 $\mathcal P$ 成为 $T(f)|_{\mathcal D_\infty}$ 以及 $cT(f)|_{\mathcal D_\infty}$ 的核。令 $N_f$ 为后者闭包。已得 $N_f\subset L_f$，实复窗均成立。

反包含只需逼近 $\mathcal D_S$ 上的原图。写 $U(t)=e^{itH}$，$f_s(z)=f(z-se_0)$，本段下标表示平移。取 $\xi\in\mathcal D_S$ 和实光滑紧支近似单位 $\chi_\epsilon$，支撑收缩到零。置 $\xi_\epsilon=\int\chi_\epsilon(t)U(t)\xi\,dt\in\mathcal D_\infty$。对每个 $\zeta\in\mathcal D_\infty$，
$$
 \begin{aligned}
 \langle\zeta,cT(f)\xi_\epsilon\rangle
 &=\int\chi_\epsilon(t)
   \langle cT(\bar f_{-t})U(-t)\zeta,\xi\rangle\,dt\\
 &=\int\chi_\epsilon(t)
   \langle\zeta,U(t)S(f_{-t})\xi\rangle\,dt .
 \end{aligned}
$$
第一步用 $T$ 的协变及形式伴随，第二步用已得的 $N_{\bar f_{-t}}\subset L_{\bar f_{-t}}$，且 $L_{\bar f_{-t}}\subset(S(f_{-t})|_{\mathcal D_S})^*$。右端被积向量的强连续性来自算子值分布在共同域上的连续性。若起初只有弱连续，可用 $\|S(g)\xi\|^2=\langle\xi,S(\bar g)S(g)\xi\rangle$ 的联合分布连续性，或用弱连续线性映射的闭图定理。故 $(\xi_\epsilon,cT(f)\xi_\epsilon)\to(\xi,S(f)\xi)$ 强图收敛。闭性给 $L_f\subset N_f$。上述论证也涵盖 $c=0$，不需要 $S(f)$ 或 $T(f)$ 本质自伴。$\square$


## 11　两条只需到能量 $\Delta$ 的格点估计

以下只为排除非普通偶字符。它们不用双镜严格余幂，不用奇最低能级总重数为一。

**引理 11（有限图配对）。** 有限零场铁磁 Ising 自旋记作 $s_i$，对格点标签列 $A$ 写 $s_A=\prod_{i\in A}s_i$，同点允许重复。对任一指定标签 $i\in A$，
$$
 0\le\mathbb E s_A\le
 \sum_{j\in A\setminus\{i\}}\mathbb E(s_i s_j)
                   \mathbb E s_{A\setminus\{i,j\}}
 \quad (|A|\ {\rm 偶}).
 \tag{11.1}
$$
对支撑分离、各有偶数个标签的 $A,B$，
$$
 0\le\operatorname{Cov}(s_A,s_B)\le
 \sum_{i\in A,j\in B}\mathbb E(s_i s_j)
                 \mathbb E s_{(A\setminus i)\cup(B\setminus j)} .
 \tag{11.2}
$$
而当 $A',B'$ 各奇时，$\mathbb E s_{A'\cup B'}$ 也由 (11.2) 的右端（换为 $A',B'$）上盖。

**证明。** $Z_C=\sum_{\partial n=C}\prod_e J_e^{n_e}/n_e!$，$\partial n$ 取奇度顶点，$C$ 只记标签的奇偶集。把指数逐边展开，自旋求和给 $\mathbb E s_C=Z_C/Z_\varnothing$。在 $Z_{C_1}Z_{C_2}$ 固定两色总图 $N$，每条边的 $N_e$ 枚拷贝标号，权为 $\prod_e J_e^{N_e}/N_e!$ 乘第二色子图的选法数。总边界必须为 $C_1\triangle C_2$。指定第二色边界可行当且仅当它在每一连通分支含偶数个顶点，必要性由握手公式，充分性由分支内成对连路径取模二和。可行时选法数相同，因对称差给双射。

在 $(A,\varnothing)$ 总图上，含 $i$ 的分支中必有另一标签 $j$。同点重复亦可取零长路径。按这些 $j$ 作联合上盖，对第二色改用边界 $\{i,j\}$，即 (11.1)。在 $(A\triangle B,\varnothing)$ 总图上减去 $(A,B)$，所余恰为 $B$ 不可行的部分。必有一分支含 $A,B$ 各奇数个标签。选跨端的 $i,j$ 同法换色即得 (11.2)。当两端各奇时至少有一个这样的分支，不必先减去乘积。$\square$

**矩收敛。** 对固定非负窗，以正权求和，迭代 (11.1) 得 $\mathbb E Z^{2m}\le (2m-1)!!(\mathbb E Z^2)^m$。若格距趋零方差无界，由 Cauchy–Schwarz，
$\mathbb P(Z^2\ge\mathbb E Z^2/2)\ge1/12$，与给定的律收敛所蕴含的紧性矛盾。故各固定阶矩一致可积。一般实窗用非负光滑窗作差，有限个混合矩用 Hölder。先在固定格距取自由盒极限，随后取格距极限。以下在每个固定 $r$ 完成这两个极限，最后才让 $r\downarrow0$。

**引理 12（低能字符）。** 在磁径向空间中有
$$
 \begin{aligned}
 &\mathcal H_\Delta\cap\ker(\iota-1)=0,\\
 &\mathcal H_\Delta\cap\ker(U_\rho+1)=0 .
 \end{aligned} \tag{11.3}
$$
第二式只需一张过原点、与格点对齐的镜面。特别不存在能量 $\Delta$ 的赝标量。

**第一式的证明。** 取球内避开原点的翻号偶磁窗多项式 $F$，减去均值。近端为 $U_r F$，远端为 $\overline{U_j F}$。对每一对单项式，先按 (11.2) 取一个跨端配对，再对余下各奇的两端取第二个。其余由 (11.1) 配对。空间窗展开为非负窗的有限线性组合。传到极限后，同端配对有界，每个跨端配对至多
$$
 r^\Delta\iint f(z)g(y)|rz-y|^{-2\Delta}\,dz\,dy
       \le C_{f,g}r^\Delta ,
$$
因为两端原窗固定且远端避开零。故
$$
 0\le\langle[F]_B,r^D[F]_B\rangle\le C_F r^{2\Delta}.
$$
正性给左边至少为 $r^\Delta\|\Pi_\Delta[F]_B\|^2$，故投影为零。这样的中心化多项式在偶部去常数后稠密，常数本来就在零能级。这一证明只得排除 $0<q<2\Delta$，没有声称严格大于 $2\Delta$。

**第二式的证明。** 先取球内、避开镜面及原点的镜奇实磁多项式 $F$。该选择在镜奇部稠密。具体地，先截掉磁窗支撑中越来越薄的镜带和小球，由可积 Wick 上盖及支配收敛取极限，最后作奇投影。对 $x>0$ 的一对格点定义
$$
             a_i=(s_i+s_{\rho i})/2,\qquad b_i=(s_i-s_{\rho i})/2.
$$
恰有一个非零，非零值为 $\pm1$。以过格点的镜面和对称自由盒为例，给定每个轨道的非零颜色，则 $a,b$ 的符号各自为零场铁磁 Ising，且条件独立。因为同侧一对镜像边的作用为
$2J(a_i a_j+b_i b_j)$，到固定面自旋 $s_k$ 的边为 $2J a_i s_k$，面内边保留且归 $a$ 色。最近邻保证没有其它跨面耦合。若用穿键镜面，穿镜键只增加占位常数。此论证对给定颜色后的零值点按零权处理。

在两个端点将窗分别折到正半边，取和差后展开为非负窗的 $a,b$ 单项式的有限线性组合。每一端都含奇数枚 $b$，因为 $j$ 与伸缩均和镜反射对易。给定颜色，对 $b$ 用引理 11 的奇端估计，必有一枚 $b$ 跨端二点。对余项及 $a$ 迭代 (11.1)。若某色总数奇则相应条件期望本来为零。由此只需估计非负条件二点的乘积 $\mathbb E[C_1\cdots C_m]$，其中 $C_1$ 是该跨端二点。各 $C_l$ 均已按窗求和。设 $\mathcal A$ 为占位资料，$Z,Z'$ 为相应颜色窗，则
$$
 \|C_l\|_p=\|\mathbb E[ZZ'\mid\mathcal A]\|_p
      \le\|Z\|_{2p}\|Z'\|_{2p}.
$$
颜色窗是原磁窗和反射窗的半和或半差。对这些范数先取自由盒穷尽的上极限，再取格距趋零的上极限。右边由固定窗矩收敛及极限的精确伸缩得到与 $r$ 无关的上盖。这里不要求各条件二点自身收敛。另一方面，先解除占位条件，原磁二点给出
$$
 \lim_{\rm 格距\to0}\mathbb E C_1
  =\tfrac12 r^\Delta\iint f(z)g(y)
     \big(|rz-y|^{-2\Delta}-|r\rho z-y|^{-2\Delta}\big)\,dz\,dy
  =O(r^{\Delta+1}).
$$
最后一步由远端正距和均值定理。若 $m>1$，Hölder 与插值给
$$
 \mathbb E[C_1\cdots C_m]
 \le \|C_1\|_1^{1/2}\|C_1\|_2^{1/2}
             \prod_{l=2}^m\|C_l\|_{4(m-1)} .
$$
$m=1$ 直接用均值。以上均只在有限格上条件化，无须构造连续占位场。取极限得到
$$
 0\le\langle[F]_B,r^D[F]_B\rangle
       \le C_F r^{(\Delta+1)/2}.
$$
由于 $(\Delta+1)/2>\Delta$，再用径向正性和稠密性得第二式。复情形取实虚部分。$\square$

## 12　单磁点上的三种通量

以下按 20261211-conformal-locality/escape/current.md 第 19–43、85–136 行所提示的荷比较方法，单独证明自旋二的版本。该页的高自旋结论没有直接用于自旋二。

**引理 13（字符逐项排除小球荷）。** 设 $w_{ij}$ 是 (6.1) 的一组实向量，有固定字符 $(\epsilon,\pi)$。记 $J_{ij}=J_{w_{ij}}$。设 $y$ 是一枚磁点，$v(x)$ 依次为
$$
              b,\qquad A(x-y)\ (A^\top=-A),\qquad x-y .
$$
对任意外部正距磁检验，若 $(\epsilon,\pi)\ne(+,+)$，则
$$
             \Phi_v(y)=
  \int_{|x-y|=s} n_i J_{ij}(x)v_j(x)X(y)\,dS_x=0
 \tag{12.1}
$$
作为对外部的插入恒等式成立。这里 $n=(x-y)/s$，$s$ 小到隔开其它插入。

**证明。** 由引理 6 和 (6.1)，分离处 $J$ 的散度为零，且对称无迹。三种 $v$ 的导数分别是零、反对称、恒等，因此 $\partial_i(J_{ij}v_j)=0$。球环上散度定理给半径无关性。为说明 (12.1) 对应哪个能级，平移令 $y=0$，取任意外球半径 $R$，先在 $s=R/2$ 取积，$X$ 和 $J$ 用半径 $R/10$ 小球的代表。磁点可由 M、R 的原点磁态或 local/point.md 第 27–32 行取得。具体地，原点概率窗在径向范数 Cauchy，由反射二点核 $(1-2x\cdot y+|x|^2|y|^2)^{-\Delta}$。极限 $x_\sigma$ 满足 $Dx_\sigma=\Delta x_\sigma$，范数一，(5.2) 给代表。积分可取 $L^2$ Bochner 积分，因各代表有界、平移强连续。其对外球面条件投影在拉回单位球后记为 $a_R$。

若 $v$ 的齐次次数为 $m=0,1$，直接缩放给
$$
 a_R=R^{2+m-3-\Delta}a_1,\qquad
 a_{R'}=(R/R')^D a_R\quad(R'>R).
$$
第二式先用外磁窗的散度定理改变积分球，再用球面 Markov 性。外端稠密和有界代表使等式延至所有外测试。因此 $a_1$ 的能量为 $\Delta+1-m$ 或向量为零。翻号字符为 $-\epsilon$。旋转对常向量给自旋一，对反对称矩阵共轭也给自旋一，对扩张给标量。常向量和扩张的额外镜字符均为 $\pi$，因法向量与极向量做了通常的正交收缩。

* 若 $\epsilon=-1$，无论 $\pi$ 如何，线性速度的输出在翻号偶 $\mathcal H_\Delta$，由 (11.3) 第一式为零。常量速度的输出是翻号偶 $\mathcal H_{\Delta+1}$ 的自旋一。引理 8 的低能分解要求它来自偶 $\mathcal H_\Delta$ 的一级平移，也为零。
* 若 $\epsilon=+1,\ \pi=-1$，旋转输出在 $\mathcal H_\Delta$ 而自旋为一，故为零。扩张输出是 $\mathcal H_\Delta$ 的赝标量，由 (11.3) 第二式为零。常量输出是自旋一的轴矢量，能量 $\Delta+1<2$，只能来自 $\mathcal H_\Delta$ 的赝标量。因 $P_i$ 按极向量变换，普通标量的导数不能贡献。故也为零。

这说明常量、旋转、扩张三类通量逐个为零，没有把 $J$ 的特殊共形变换律放进证明。$\square$

## 13　由磁窗推广到两端有限能态

**引理 14（零通量的连续延拓）。** 对引理 13 的三个非普通偶字符，取以零为心任意球面，$v_j=B_{aj}x_a$，其中 $B$ 是标量矩阵或反对称矩阵。对球内、球外任意隔开该球面的磁读数，乃至内端 $T_{kl}(0)$ 与外端任意有限能态，均有
$$
                         \int n_i J_{ij}(x)B_{aj}x_a\,dS_x=0
 \tag{13.1}
$$
的配对恒等式。

**证明。** 先取分离磁点。去掉每一内磁点的小球，散度定理把积分写为围各点之和。每个点 $y$ 处将速度拆为 $B^\top y+B^\top(x-y)$，引理 13 消去两项。选定球面与内外端的固定正缓冲，沿球面用固定小半径 $J$ 代表。于是对内外函数 $F,G$ 有
$$
 \left|\int n_i v_j(x)\mathbb E[G\,Z_{w_{ij}}(x;s)F]\,dS_x\right|
              \le C_{s,v}\|G\|_2\|F\|_2 .
 \tag{13.2}
$$
先对互离磁窗积分。一般多项式可切成细块，去掉存在两腿相邻的项。其 $L^2$ 误差由平方展开的 Wick 可积上盖和坏构形指示趋零得到。再由磁窗多项式的 $L^2$ 稠密性延拓。原应力用内球面上的 (5.2)，外态用更大球面上的代表，均是相应区域内的 $L^2$ 读数。$\square$

**无穷远记号。** 对 $Dz=qz$ 和紧支在 $B_R$ 内的 $F$，定义
$$
             I_z(F)=R^q\mathbb E[\overline{U_R z}F]
                   =R^q\langle z,[U_{1/R}F]_B\rangle .
 \tag{13.3}
$$
传递给出与 $R$ 无关。它满足 $I_z(U_s F)=s^q I_z(F)$。若 $K_i z=0$，还满足 $I_z(U_a F)=I_z(F)$，此处 $U_a$ 表平移。事实上对光滑磁窗多项式，沿有限平移线段固定一个足够大的 $R$，导数为
$$
 R^{q-1}\langle z,P_i[U_{1/R}U_a F]_B\rangle
          =R^{q-1}\langle K_i z,[U_{1/R}U_a F]_B\rangle=0 .
$$
若有窗过球心，在该位置先以半径 $\eta$ 截去中心，函数与一阶导数的误差分别为 $O(\eta^{3-\Delta})$、$O(\eta^{2-\Delta})$，由 Wick 上盖和截断导数的 $\eta^{-1}$ 得到。因此伴随式仍有效。再以 $L^2$ 稠密性延至所有固定支撑读数。记 $I_z$ 为在无穷远放 $z$，无需先定义一个无穷远实时间场。


## 14　原应力在环带实现伸缩

**引理 15（固定缓冲的 Ward 式）。** 令 $\chi(x)=\chi_0(|x|)$ 光滑，在 $B_1$ 内为一，在 $B_2$ 外为零。实速度取 $\chi(x)x$。若 $Du=du$、$Dz=qz$，则
$$
 \int x_l\partial_k\chi(x)\,
       I_z\big(T_{kl}(x)J_u(0)\big)\,d^3x
                       =\langle z,Du\rangle .
 \tag{14.1}
$$
这里只在分离点上用 $T^E$，省略上标。

**证明。** 先在内端取支于 $B_{1/2}$ 的光滑磁窗积 $F$，外端取支在 $B_3$ 外的磁窗积 $G$。T 的 stress/contact.md 式 (3) 以 $\Delta_0=\Delta$ 使用，$T_\Delta$ 连同接触均无迹，所以 $\chi\delta_{kl}$ 项精确消失。余下对称梯度与对称 $T$ 收缩即是 $x_l\partial_k\chi$。右端只对内磁窗 $f$ 逐腿替换为
$$
                  -\operatorname{div}(x f)+\Delta f .
$$
这就是 $\left.\frac{d}{dt}U_{e^t}F\right|_{t=0}$ 的逐窗公式。两端先固定再求导。外端用 $R^q\overline{U_R z}$，$R>3$，由外磁多项式在稍宽区域中的 $L^2$ 稠密性延拓。左端用 (13.2) 的 $T$ 版本，右端的导数仍是平方可积磁窗积的有限和。由 (13.3)，所得右端为 $\langle z,D[F]_B\rangle$。

为延至任意内态，固定 $0<r<1/2$。取球内光滑磁窗积的线性组合 $F_n$，使 $[F_n]_B\to r^{-d}u$。在 Ward 等式中放 $U_r F_n$。有
$$
   [U_rF_n]_B=r^D[F_n]_B\longrightarrow u,\qquad
   D r^D[F_n]_B\longrightarrow Du ,
$$
因为 $\sup_{\lambda\ge0}\lambda r^\lambda<\infty$。左边的 $U_r F_n$ 可替换为 $U_r[F_n]_B$，由小球条件独立，所有其它代表都在该球外。替换后在概率 $L^2$ 中收敛至 $r^{-d}U_r u$，正是 $J_u(0)$ 的代表。由固定缓冲估计得 (14.1)。这里没有将 $S$ 或 $J$ 当作原接触公式可直接微分的磁窗。$\square$

## 15　双散度的环域恒等式

**引理 16（线性荷检测）。** 若一组实 $w_{ij}$ 满足 (6.1) 和 (13.1)，则全为零。

**证明。** 假定 $w_{i_0j_0}\ne0$，令 $z=w_{i_0j_0}$。引理 8 给 $K_bz=0$。定义
$$
              C_{ij;kl}(x)=I_z\big(J_{ij}(x)T_{kl}(0)\big),
                      \quad x\ne0 .
$$
所有配对按 (5.2)、(13.3) 在分离的小球上做。$C$ 光滑，两对指标各自对称无迹。伸缩给 $C(sx)=s^{3-3-3}C(x)=s^{-3}C(x)$。由 (13.3) 的平移不变性，
$I_z(J_{ij}(x)T_{kl}(y))=C_{ij;kl}(x-y)$。分离守恒于是给
$$
                \partial_i C_{ij;kl}=0,\qquad
                \partial_k C_{ij;kl}=0 .
 \tag{15.1}
$$
第二式是先对 $y$ 求导再令 $y=0$。

在单位球面定义两个普通积分
$$
 L_{a;j;kl}=\int n_a n_i C_{ij;kl}(n)\,dS,\qquad
 N_{a;ij;l}=\int n_a n_k C_{ij;kl}(n)\,dS .
$$
(13.1) 给出对每个 $k,l$，$L_{a;j;kl}$ 在 $a,j$ 上对称无迹，因为它与反对称矩阵及单位矩阵均正交。它在 $k,l$ 上本已对称无迹。

固定 $j,l$，取任意实对称矩阵 $M$，令
$\varphi(x)=\tfrac12 M_{ab}x_ax_b\chi(x)$。在 $|x|>\varepsilon$，$0<\varepsilon<1$，考察
$$
            \int C_{ij;kl}(x)\partial_i\partial_k\varphi(x)\,d^3x .
$$
先对 $i$ 分部，由 (15.1) 仅余内边界 $-\sum_{a,k}M_{ak} L_{a;j;kl}$。因 $\partial_k\varphi(\varepsilon n)=\varepsilon M_{ak}n_a$，面积给 $\varepsilon^2$，核给 $\varepsilon^{-3}$。先对 $k$ 分部则得 $-\sum_{a,i}M_{ai}N_{a;ij;l}$。不必取 $\varepsilon\downarrow0$。由 $M$ 任意且对称，张量
$$
                H_{a;ij;l}=N_{a;ij;l}-L_{i;j;al}
$$
在 $a,i$ 上反对称。由 $L$ 的前两位对称，它又在 $i,j$ 上对称。省去 $l$ 写为
$$
 H_{aij}=-H_{iaj}=-H_{ija}=H_{jia}=H_{jai}=-H_{aji}=-H_{aij}.
$$
故 $H=0$，于是
$$
                 \sum_l N_{l;ij;l}=\sum_l L_{i;j;ll}=0.
$$
最后用径向积分，
$$
 \int x_l\partial_k\chi(x) C_{ij;kl}(x)\,d^3x
     =\left(\int_0^\infty\chi_0'(s)\,ds\right)\sum_lN_{l;ij;l}=0 .
 \tag{15.2}
$$
将两内点同时平移 $-x$ 再换积分变量 $x\mapsto-x$，权 $x_l\partial_k\chi$ 不变。引理 15 说左端等于 $3\langle z,w_{ij}\rangle$。取 $i=i_0,j=j_0$，得 $3\|z\|^2=0$，矛盾。$\square$

这个比较只用穿孔环域的普通分部积分。它同时避免给齐次 $-3$ 核选主值和假设两类张量的三点结构对换对称。

## 16　合并与荷归一化

把引理 7 得到的 $w$ 按 (7.2) 投影，并分成实部、虚部。对 $(-,+),(-,-)$，引理 12 的偶估计、引理 13–16 给零。对 $(+,-)$，引理 12 的单镜估计、引理 13–16 给零。对 $(+,+)$，引理 8、命题 8a 与 F 给出同一系数的 $\mathsf T$。引理 9、10 给实数 $c$ 及 (0.1)。

平移荷只需在一个非零响应上比较。取 $x\ne y$ 及 $b=x-y$，则
$$
 b\cdot\partial_x |x-y|^{-2\Delta}
                 =-2\Delta |x-y|^{-2\Delta}\ne0 .
$$
T 的单位平移 Ward 响应等于此数。用支在与两磁点分离的环带上的平移截断检验，$cT$ 的响应为其 $c$ 倍。若用实时间荷定义，则先比较每个紧支的荷近似在磁多项式域上的交换子，再在给定单位荷定义中取极限，亦只是乘 $c$。原平移表示非平凡，由同一二点函数可知。故 $S$ 也有单位平移荷时 $c=1$。这里没有以单位平移荷预设所有无荷局域改进项为零。


## 17　以严格偶隙代替 F 的独立推导

本节是独立替代论证。保留 M、R、W、T、L，放弃 F，改取 radial/space.md 第 53 行的前半结论
$$
   \mathcal H_{2\Delta}\cap\ker(\iota-1)=0 .
 \tag{17.1}
$$
该页给出更强的偶部指数 $2\Delta+\epsilon_*$，其上游未核对。引理 12 的非严格上盖不提供 (17.1)。这里只对普通实标量使用正的二点型。

**引理 17a（有限能初级的分离换元）。** 设 $u$ 为实、普通、能量 $d$ 的初级标量或初级无迹对称张量多重态。第 5 节的点插入在分离配对中按维数 $d$ 和相应的正交表示换元。特别对两枚同能量普通实初级标量 $u,v$，
$$
 \mathbb E[J_u(x)J_v(y)]=|x-y|^{-2d}\langle u,v\rangle .
 \tag{17.2}
$$

**证明。** 仿射相似变换由 (5.2) 直接得到。对固定零点且一阶为恒等的特殊共形变换 $g_b=j(z\mapsto z-b)j$，先取外磁窗积 $G$。在单位球外，
$$
 \mathbb E[J_u(0)G]=\langle u,[U_jG]_B\rangle
$$
（实读数）。$G$ 换为 $U_{g_{tb}}G$ 后，右端的导数为与 $-P_b$ 作用于反演后磁窗的配对，由 $K_bu=0$ 为零。只需局部小参数。若外窗距原点小，先用相似变换把外窗送出单位球。对分离磁点可在各自固定邻域先涂抹，沿参数路径逐段积分再取小窗极限。对有限个非零点，被禁止的参数仅为各点被送到极点的有限集合，取避开它们的紧路径，再选足够小的测试邻域。于是得到对所有允许参数的换元。

一般 Möbius 换元先在点的源和像处作平移，再除掉其一阶相似变换。剩余变换经 $j$ 共轭固定无穷远且线性部为恒等，故是平移。因而每一原点插入换元时得到 $\omega_g^d$ 和正交微分 $Q_g=Dg/\omega_g$ 作用在极化上。对小球外部一般磁资料，先在源和像避开极点，按引理 14 的去相邻格块论证及外磁多项式稠密性逼近。(5.2) 的有界性和磁换元等距允许过极限。极点可用 Wick 上盖删掉。故每个小球代表经换元后，相对于像小球外的读数就是相应插入的代表。互离小球逐个应用，即得多插入版本。此处的初级性已经由径向生成元给出。

对 $0<|a|<1$，在单位球内放 $J_u(a)$ 和 $J_v(0)$ 两个径向向量作内积。第一个反演后得到
$|a|^{-2d}\mathbb E[J_u(ja)J_v(0)]$，因为普通标量的反射号为正。随 $a\to0$ 内积趋 $\langle u,v\rangle$，可用同一固定小半径的 (5.2) 和平移强连续性。按平移、旋转和伸缩，反演后的式子本来是与 $a$ 无关的常数，即得 (17.2)。$\square$

**引理 17b（荷的有限维矩阵）。** 令 $E_\Delta$ 为能量 $\Delta$ 的实、翻号奇、普通标量空间，含 $x_\sigma$。设 $J$ 为任一实普通偶的 (6.1) 插入。存在一个实自伴线性映射 $A:E_\Delta\to E_\Delta$，使对每个 $v\in E_\Delta$，
$$
       \int_{|x-y|=s} n_iJ_{ij}(x)J_v(y)\,dS_x
                        =\partial_j J_{Av}(y)
 \tag{17.3}
$$
作为任意分离外测下的恒等式成立。

**证明。** 把引理 13 的中心点换为 $J_v(y)$。先选介于积分球和外测支撑之间的外球，取小壳时保留正余距，再由球环守恒把积分球移至外球的半径一半处。常量荷给翻号奇、普通矢量、能量 $\Delta+1$。引理 8 的低能分解及旋转交织说明它只能为 $P_j Av$。因 $K_jv=0$ 及 $\|P_jv\|^2=2\Delta\|v\|^2$（固定 $j$），$Av$ 唯一，随 $v$ 线性。用 (5.3) 得 (17.3)。

在互离的 $J_{v_p}(y_p)$ 外取大球，对 $J$ 的常量通量使用散度定理。半径 $R$ 充分大时，沿球用半径 $R/4$ 的 $J$ 代表，内端各用固定小球代表，通量至多 $C R^2R^{-3}$。故
$$
       \sum_p\partial_{y_p^j}
       \mathbb E\!\left[J_{Av_p}(y_p)\prod_{i\ne p}J_{v_i}(y_i)\right]=0.
 \tag{17.4}
$$
取两点，用 (17.2) 得
$(\langle Av_1,v_2\rangle-\langle v_1,Av_2\rangle)\partial_j|y_1-y_2|^{-2\Delta}=0$。
选非零导数即得自伴性。$\square$

**引理 17c（两个不同特征值会产生偶态）。** 若 $A$ 有两个不同的特征值 $\alpha,\beta$，则有非零的翻号偶能量 $2\Delta$ 态。

**证明。** 取对应的实单位特征向量 $u,v$。在 $J_u(x_1)J_u(x_2)J_v(y_1)J_v(y_2)$ 的四点核中，写 $D_x=\partial_{x_1}+\partial_{x_2}$、$D_y=\partial_{y_1}+\partial_{y_2}$。由 (17.4) 和总平移不变性，该核同时被 $\alpha D_x+\beta D_y$、$D_x+D_y$ 消去。因此两组可分别平移。选一条使 $x$ 组在移向无穷远时不碰 $y$ 组的射线。两组各取固定小球代表，平移后范数不变。以固定球包住静止组，向半径为组间距离一半的球面传递，$r^D$ 在去真空后随 $r\downarrow0$ 强趋零。由 Cauchy–Schwarz，配对趋到两组均值之积。故在每个分离构形上精确有
$$
 \mathbb E[J_u(x_1)J_u(x_2)J_v(y_1)J_v(y_2)]
         =|x_1-x_2|^{-2\Delta}|y_1-y_2|^{-2\Delta}.
$$
对球内非零互异 $a,b$ 定义 $p(a,b)=[J_u(a)J_v(b)]_B$。用引理 17a 将左端反演，得
$$
 \langle p(a,b),p(a',b')\rangle=
 \big(1-2a\cdot a'+|a|^2|a'|^2\big)^{-\Delta}
 \big(1-2b\cdot b'+|b|^2|b'|^2\big)^{-\Delta}.
$$
取 $a=t e_1,b=-t e_1$，内积随两侧参数分别趋零而趋一，故向量有范数一的强极限 $p_0$。它翻号偶。固定 $0<r<1$，
$r^D p(a,b)=r^{2\Delta}p(ra,rb)$，先固定 $r$ 再取 $t\downarrow0$，得 $Dp_0=2\Delta p_0$。$\square$

**结论。** 由 (17.1)，$A$ 只有一个特征值，故 $A=a\,\mathrm{id}$。T 输入的平移 Ward 式对 $b\chi$ 给 $\int n_iT_{ij}X\,dS=-\partial_j X$，负号来自截断函数从一降至零。因此 $\widetilde J=J+aT$ 的常量通量在每枚磁点为零，对任意内外分离磁点也为零。

为得到线性通量，用引理 17a 对 $\widetilde J$ 及磁点同时作 $g_{tc}$ 换元。取足够小的 $t$ 使极点远离积分球及各点。在像球面上常量通量仍为零，拉回后的权是 $\omega^{-1}Q^\top b$，因为面元给 $\omega^2$，张量给 $\omega^{-3}$，法向量的正交因子抵消一腿。变换速度为 $2(c\cdot x)x-|x|^2c$。对权在零点求参数导数，除以二得
$$
        -(c\cdot x)b+c(x\cdot b)-x(c\cdot b).
$$
取 $c=b$ 为单位向量得到 $-x$，取正交坐标向量得到全部反对称线性权。外磁点的共同倍率可先除去。故 (13.1) 对 $\widetilde J$ 成立，依引理 14–16 得 $\widetilde J=0$。这给出了不用 F 的普通偶结论。此支专用的 (17.1) 没有进入第 16 节的主证明。

