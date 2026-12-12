# 两个垂直镜面给出的横向谱上界

ising-04，Lacia。沿用 [结构因子 (1)–(4)](structure.md)、[相对位移谱 (1)–(7)](relative/spectrum.md) 和 [对称移位 (1)–(2)](difference.md) 的题定模型、任一实际磁切线 $X$、正剂量 $t$ 及上游候选前提。两层取同一切线和单位。本页以一个镜面分离偶、奇自旋，再以垂直的另一个镜面使用反射正性。不预设压强 $P(t)$ 可微。

## 不等式

设 $H(r)$ 是 [占据协方差](structure.md) 离开对角的密度，$E=tP'_-(t)$。写
$$
     F_j(r)=\frac1{4\pi r}
                \int_{(0,\infty)}m^2e^{-mr}\,d\chi_j(m)
                        \quad(j=E,P),\qquad
     T(r)=F_E(r)-r F'_P(r).
$$
两份 $\chi$ 是相对位移谱，$e,p$ 是各自的总质量。对每个 $r>0$，
$$
     \boxed{\qquad
       0\le -T'(r)\le -H'(r),\qquad
       0\le T(r)\le H(r).
            \qquad}                                                \tag{1}
$$
特别，任意 $L>0$ 有
$$
 \begin{aligned}
   \int_{|x|\ge L} H(|x|)\,d^3x
      &\ge 4\pi L^3 F_P(L)
                  +\int_{|x|\ge L}(F_E+3F_P)(|x|)\,d^3x,\\
     S(0)-E=\int_{\mathbb R^3} H(|x|)\,d^3x
      &\ge e+3p.
 \end{aligned}                                                      \tag{2}
$$
在 $b(u)=e^u P'_-(e^u)$ 可微点，$V=b'(\log t)$，所以 $e+3p\le V-E$。这里横谱出现系数三。

## 有限间距的折叠

以 $x=(c,z)$ 表第一坐标和其它两个坐标，写 $x^\pm=(c\pm h/2,z)$。两层依次记 $X_1,X_2$。先按格胞式相乘，定义
$$
 \begin{aligned}
   \Delta_h(c,z)
      &=\frac th\big(X_1(x^+)X_2(x^+)-X_1(x^-)X_2(x^-)\big),\\
   J_h(c,z)
      &=\frac th\big(X_1(x^+)X_2(x^-)-X_1(x^-)X_2(x^+)\big).
 \end{aligned}                                                      \tag{3}
$$
只使用下述积分，不在连续场上给单点乘积赋值。取 $f$ 为 $z=(x_2,x_3)$ 平面中支于 $x_3>0$ 的非负光滑紧支测试。取 $\rho$ 为 $(0,\infty)$ 上光滑紧支概率密度，记
$$
       J_{\rho,c}(f)=\int_0^\infty\int_{\mathbb R^2}
                \rho(h) f(z) J_h(c,z)\,d^2z\,dh ,
$$
$\Delta_{\rho,c}(f)$ 同理。令 $\theta$ 反射第三轴坐标。

这些积分是两份场在不同层的双线性读数。用 $u=c+h/2$ 换元，$J_{\rho,c}(f)$ 是在第一轴镜像对应位置上以有界权相乘并对体积积分，$\Delta_{\rho,c}(f)$ 是同位竖键的有界权积分。在有界作用域 $D$ 上取两层以 $t\int_D X_1X_2$ 耦合的归一期望。读数的定义和任意有限阶混合矩的传递同 [重叠积分](relative/continuity.md#有界域和自由耗尽)，在一份独立场上先作等距反射与有界乘法即可。任意固定有限组这类读数的指数绝对矩可由独立配分在加大剂量的上盖和 Hölder 控制，此处可依赖 $D$。

在第一轴以 $c$ 为镜面、第三轴以零为镜面的对称立方中有
$$
   0\le \langle J_{\rho,c}(f)J_{\rho,c}(\theta f)\rangle_{D,t}
       \le \langle \Delta_{\rho,c}(f)\Delta_{\rho,c}(\theta f)
                                                   \rangle_{D,t}.    \tag{4}
$$
第一式来自第三坐标方向的反射正性。第二式用
$$
 \begin{aligned}
    \Delta_h+J_h&=\frac th(X_1^+-X_1^-)(X_2^++X_2^-),\\
    \Delta_h-J_h&=\frac th(X_2^+-X_2^-)(X_1^++X_1^-).
 \end{aligned}
$$
一边取首项，一边取次项，乘积的期望非负。确实，在每层分别对第一坐标镜面折叠，置 $S=(\sigma^++\sigma^-)/2$、$T_0=(\sigma^+-\sigma^-)/2$。同侧边及镜边之和只给出 $S S'$ 和 $T_0 T'_0$ 的非负耦合，竖键也如此。取穿过格隙的镜面，跨面的单边只依赖该站属于 $S$ 还是 $T_0$。给定全体这些二值标签后，非零符号在各自子图上都是无外场铁磁 Ising 自旋。因此任何 $S,T_0$ 的乘积期望非负。两层交换又使 $\Delta$ 与 $J$ 的交叉期望为零，得 (4)。可先在对称有限自由格上把镜面对准格隙中心，格胞原点可平移半格。传向原格无限自由态再传固定域切线即可。整个步骤中，$\rho$ 的支撑均与零分离。

## 从一张切面传到整段法向平均

对任意固定有限组不同的 $c$ 和测试，上述二次期望均有自由耗尽极限，与耗尽中心无关。证明时把有号权拆开。各非负项为两层磁乘积的非负积分，按 GKS 单调。对上盖，格上用 [层间和同层二点](gradient/layer.md#全部格宽共用的层间二点界) 加 Wick。不同层二点有界，各同层二点在固定域上由 $C(1+|x-y|^{-2\beta})$ 控制。两个同层因子的乘积用 Cauchy，因反射保持体积且 $4\beta<3$，有一致可积上盖，对 $c$ 在紧段内也一致。故逐项有极限。取含所有读数的同一增长盒，关于第三坐标反射对称，反射正性使
$$
     (c,d)\longmapsto
          \langle J_{\rho,c}(f)J_{\rho,d}(\theta f)\rangle_t
$$
为正半定核。上述证明允许对任一中心取极限，且整空间期望共同平移不变。因此各对角值相同，并可分别用 (4)。Cauchy 给对任意光滑紧支概率密度 $\varphi$，
$$
 \begin{aligned}
 0\le \langle J_\rho(v)J_\rho(\theta v)\rangle_t
             &\le\langle\Delta_{\rho,0}(f)
                                \Delta_{\rho,0}(\theta f)\rangle_t,\\
 v(c,z)&=\varphi(c)f(z),\qquad
 J_\rho(v)=\int\varphi(c)J_{\rho,c}(f)\,dc .
 \end{aligned}                                                     \tag{5}
$$
Fubini 用上段的一致上盖。也可始终在有限格上先积分，再逐项过极限。第二个镜面在这里的作用是先扩大法向测试范围，避免先行对分布核在一张切面取迹。

## 识别相对位移

在有界盒上，$J_h(v)=\int v(x)J_h(c,z)\,d^3x$ 等于 $-2t\langle X_1,B_{h,v}X_2\rangle$，其中 $B_{h,v}$ 是 [移位算子](difference.md)。这里内积仍按独立层的双线性读数定义。若 $v,w$ 的支撑沿第三轴方向分离，则
$$
       \langle J_h(v)J_k(w)\rangle_{D,t}
                  = -4 E_{Q_D} U_{D,h}(v)U_{D,k}(w) .              \tag{6}
$$
验证时在耦合指数中以 $I+\lambda B_{h,v}+\mu B_{k,w}$ 代替恒等。对应的配分在单层报告密度 $p_D$ 的左右配对中，作用为各磁矩核槽上的同一线性算子。取 $\lambda\mu$ 系数，两个算子必在不同槽。因支撑分离，同槽复合为零，故该系数也是两个 $d\Gamma$ 的乘积配对。将一个反自伴算子移到另一边给负号。系数及其传递可先用有限秩投影，再用每阶算子范数和更大剂量下的自配分级数。两份 $-2$ 给常数四。以 $\rho$ 分别平均两步长也成立。

令 $\rho$ 的支撑趋于零。用 [移位极限 (2)](difference.md)，(5) 左边趋于 $-4M(vn,(\theta v)n)$。右边只用异侧的同位竖键，常均值项由符号消去。按 [计数式 (2)](particle.md) 和 [结构因子 (1)](structure.md)，在正分离处的核就是 $H$。它在该处光滑，故右边趋于
$$
   \iint f(z) f(z')\,
          \frac{-H'(|z-\theta z'|)}{|z-\theta z'|}
                                                  \,d^2z\,d^2z'.
$$
再取 $\varphi$ 趋于零点单位质量，$f$ 趋于 $(0,r/2)$ 处的单位质量。谱公式给 $M$ 在非零距离的光滑核，于是
$$
          0\le -4M_{11}(r e_3)\le -H'(r)/r .                       \tag{7}
$$

## 径向计算

在原点以外，[相对谱 (1)](relative/spectrum.md) 给
$$
       4 M_{ij}(x)=-\delta_{ij}\Delta F_P(x)
                               +\partial_{ij}(F_P+F_E)(x).
$$
接触多项式 $E k_i k_j$ 在此没有贡献。代入 $x=r e_3$，
$$
       4 M_{11}(r e_3)
           =-F_P''(r)+\frac{F_E'(r)-F_P'(r)}r
           =T'(r)/r .
$$
(7) 即 (1) 第一组。两核皆趋零，沿半径向外积分得第二组。球坐标再分部积分得 (2)，因为两份 $F$ 的总积分各为相应谱质量，且 $r^3 F_P(r)$ 在零和无穷都趋零，后者由有限谱质量与 $(rm)^2 e^{-rm}$ 的支配收敛。

**范围。** 上式只控制横谱和纵谱的一个上界。[严格平均 (1)](relative/average.md) 需要控制 $e+4p/3$ 的下界。即便再假设 $S(0)=V$，两者之间仍有差额。
