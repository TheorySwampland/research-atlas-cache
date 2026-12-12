# 同号实核在真空腿的楔交换

本端 ising-c2-08，Lacia。逐枚题定模型的实际磁切线。与 t16x 的对楔两项展开相接。采用[低虚度 (1)](below.md)、06 [法向截宽 (1)–(4)][slit]、t16x [正切口][cut]、[楔对偶 (1)–(3)][wedge]、t16w [磁点 (1)–(5)][point]、08 [剖面 (2)][profile]的逐切线版本及其候选输入。对楔口留法向余量的有界测试，剖面荷共轭后未必保留这一余量。以下只让**未共轭**的测试与磁型交换，利用对楔代数、半圈和推进平均补上真空腿。

## 规格

$W_\pm=\{\mp u>0,\ \pm v>0\}$，$U_s$ 使 $v$ 乘 $e^s$，$u$ 乘 $e^{-s}$，$J$ 是模共轭。记 $E=1+a+b$，$\mathcal D=\operatorname{Dom}E^{1/2}(1+b)^{1/2}$。$q\to\infty$。取 $g=\cos(qy)$ 或 $\sin(qy)$，$H=H_g$。令 $T^\pm$ 为[低虚度稿](below.md)中**未截**法向的同号磁型，先取实横窗，允许有界支撑有限实测度，以下其全变差至多一。容许密度 $\chi_q$ 如[截宽稿][slit]，支于固定 $I\Subset(0,1)$。令
$$
        P^\sigma=i[H,T^\sigma],\qquad
        U_s P^\sigma U_{-s}=e^s P^\sigma .
$$
横向复调制用实展开后求和，(1)–(5) 不需横窗导数。横窗与剖面频率配对的要求只在引用[两岸差 (1)](below.md)时另加。磁型本身推进不变，$JT^\pm J=T^\mp$，$J H J=H$。这些由动量乘子、实剖面和楔反射直接得到。原型的 $E^{-m_0}$ 两槽上盖为 $C q^{B_0}$，$m_0,B_0$ 固定。

令 $C$ 为右楔平移光滑有界元，支撑在 $u<-4/q,\ v>0$，两处都可先取严格余量。用 $p_m(C)$ 表至 $m$ 阶全部实平移交换子的算子范数之和，含零阶。置
$$
     R(C)=C P^+\Omega-P^+ C\Omega .
$$
对任意 $A>0$ 有固定整数 $m$ 使下式对所有 $\xi\in\operatorname{Dom} S_-$ 且 $\xi,S_-\xi\in\operatorname{Dom}E^m$ 成立，$S_-=J U_{-i\pi}$ 是左楔 Tomita 算子，
$$
 \boxed{\quad
    |\langle\xi,R(C)\rangle|
       \le C_A q^{-A}p_m(C)
          \big(\|E^m\xi\|+\|E^m S_-\xi\|\big).
       \quad}                                                        \tag{1}
$$
交换两侧取 $C$ 在左楔、$P^-$、$S_+$ 也成立。这里没有对任意单腿只用普通能量图给出同式。末段说明何时可以去掉 $S_-$ 的费用。

## 从磁型截断到两项

取左楔有界平移光滑元 $D$，留 $u>4/q,\ v<0$。按[截宽 (1)–(3)][slit]用 $T^\sigma_{\rm cut}$ 表核乘 $\psi(qu)$ 的磁型，$\psi$ 实偶、近零一、支在 $[-2,2]$。$T^+_{\rm cut}$ 的 $v$ 支撑非正，$T^-_{\rm cut}$ 的 $v$ 支撑非负，故
$$
     [C,T^+_{\rm cut}]=[D^*,T^-_{\rm cut}]=0
$$
按 $\mathcal D$ 图配对成立。可先用小卷积落进开楔，再截尾及取有界磁场截断，按[实核 (5)][real]的矩形上盖去掉卷积。此处$C,D$ 都未作剖面共轭。另一方面
$$
                         [[H,C],D]=0
$$
在平移光滑向量间严格成立。由[剖面 (2)][profile]，小实参数共轭 $C$ 保持右楔，仍留 $v$ 正余量，因此与 $D$ 对易，求导即得。$H$ 与 $b$ 强交换且按 $\mathcal D$ 保图时多付 $C(1+q)(1+b)$。$C,D$ 的平移光滑性保证它们在这些图上有界，如[磁点稿][point]。所以导数等式对涉及的 $\mathcal D$ 向量也可按型转置使用。

先省去整体 $i$。有
$$
 \begin{aligned}
   \langle D\Omega,C H T^+\Omega\rangle
     &=\langle H D\Omega,C T^+\Omega\rangle
                  -\langle D\Omega,[H,C] T^+\Omega\rangle\\
     &=\langle H D\Omega,T^+ C\Omega\rangle
             +\langle H C^*\Omega,T^- D^*\Omega\rangle+\mathcal R,\\
   |\mathcal R|&\le C_A q^{-A} p_m(C)
          \big(\|E^mD\Omega\|+\|E^mD^*\Omega\|\big).
 \end{aligned}                                                       \tag{2}
$$
第一项先用截型交换再撤截。第二项**先**将 $T^+\Omega$ 换成 $T^-_{\rm cut}\Omega$，误差见下一段。再用
$$
    -\langle D\Omega,[H,C]T^-_{\rm cut}\Omega\rangle
        =\langle H C^*\Omega,D^* T^-_{\rm cut}\Omega\rangle .
$$
等式可先对普通平移光滑向量代替最后一腿，按 $[[H,C],D^*]=0$ 和 $H\Omega=0$ 展开，两边在 $\mathcal D^*$ 上连续，再代回。于是直接把 $D^*$ 移过磁型，最后撤截。凡涉及截型与同侧未截型之差，由[截宽 (3)][slit]保持 $\mathcal D$ 并加高 $b$ 权，或直接用其 $H D,D H$ 版本，误差如 (2)。没有让 $D$ 本身的算子范数乘在截断误差前。

## 真空差与横动量间隔

还需说明
$$
   \left|\langle D\Omega,[H,C](T^+-T^-)\Omega\rangle\right|
                  \le C_A q^{-A}p_m(C)\|E^mD\Omega\|.                \tag{3}
$$
写 $V=(T^+-T^-)\Omega$。$C H V$ 直接用[截宽 (4)][slit]及 $C^*$ 保图。$H C V$ 不能只用 $V$ 的普通负图，因为 $H D\Omega$ 未必有高阶法向图。此时未截的 $V$ 支在 $2ab/q^2\in1-I$，故 $|k|\le\sqrt{1-\inf I}\ q$。其 $\mathcal D^*$ 上盖仅为固定 $q$ 幂。把 $D\Omega$ 平滑截到 $|k|\le c_I q$，取 $2c_I<1-\sqrt{1-\inf I}$，余下在任意固定能量图可由更高图付任意逆幂。所保留部分乘 $H$ 后横动量距 $\operatorname{supp} V$ 至少 $c_I q$。故在 $\langle C^* H D\Omega,V\rangle$ 中可将 $C^*$ 换成其横向高通，按横平移取截止为 $1-\varphi(\Delta k/(c_I q))$，$\varphi$ 近零一、支在 $(-1,1)$。此高通在 $\mathcal D$ 上的范数至多 $C_j q^{-j}p_{j+2}(C)$，对低通卷积用 Taylor 余项及全部正阶矩为零即可。最后 $H$ 仅付一次 $q$，得 (3)。对光滑紧支的未调制横窗与相反横调制也可直接用 $V$ 的横频快降。

## 半圈的号

考察
$$
                G(z)=\langle H U_{\bar z}C^*\Omega,\,
                                  T^- U_z D^*\Omega\rangle ,
                         \qquad -\pi\le\Im z\le0 .
$$
两腿在对应半圈内按固定任意阶能量图全纯，边界图连续。可对各平移导数作楔半圈延拓，再按[整楔条带][strip]中的能量截断和三线论证。$H$ 与磁型的图界因而足用。实轴上 $G(s)=e^{-s}G(0)$，由边界唯一性延至带内。$U_{i\pi}C^*\Omega=J C\Omega$，$U_{-i\pi}D^*\Omega=J D\Omega$，故
$$
    \langle H C^*\Omega,T^- D^*\Omega\rangle
        =-G(-i\pi)
        =-\langle D\Omega,T^+ H C\Omega\rangle .                     \tag{4}
$$
(2) 即给 $\xi=D\Omega$ 时的结论。此处必须使用**未截**的 $T^-$ 过半圈。

## 对楔图核与撤余量

任取 (1) 所列 $\xi$。由 Tomita 图核，有左楔 $D_j$ 使 $D_j\Omega\to\xi$ 且 $D_j^*\Omega\to S_-\xi$。向左楔内部作小的实平移光滑卷积，在固定卷积宽度下两收敛升至任意固定平移图。再送宽度到零，两目标均在 $E^m$ 图收敛。要给 $D_j$ 留出所需的 $u$ 余量，另对每枚取左向 $u$ 平移 $6l/q$ 的固定实线性组合 $l=1,\dots,j_0$，系数和一并消去前 $j_0-1$ 阶正矩。用同一组合处理两个目标，实平移不增加各阶图。对被配对的 $\xi$，与原向量在 $E^{m_0}$ 图中的差至多 $C_{j_0}q^{-j_0}\|E^{m_0+j_0}\xi\|$。$R(C)$ 在该图的反对偶至多 $C q^{B_0}p_{m_0+2}(C)$，可先取 $j_0>A+B_0$ 再增大 $m$。对 $S_-\xi$ 只用移位和的有界性。固定 $q$ 先去掉近似列，便得 (1)。

## 推进磨光

取 $N=\log q$，$q\ge 2$，$g_N(s)=\sqrt{N/\pi}\exp(-Ns^2)$，也可乘以 $\sqrt N s$ 的任一固定次实多项式。对任意 $\xi_0\in\operatorname{Dom} E^m$，置 $\xi=\int g_N(s)U_s\xi_0\,ds$。沿实轴平移高斯核再延拓到 $-i\pi$，由谱截断及 $\|E^m U_s E^{-m}\|\le C_m e^{m|s|}$ 得
$$
        \|E^m\xi\|+\|E^m S_-\xi\|
             \le C_m (1+N)^{C}q^{\pi^2}\|E^m\xi_0\|.
$$
因此 (1) 取大些的 $A$，对任意预定 $J_0$ 都有
$$
 \boxed{\quad
        \left\|E^{-m}\int g_N(s)e^{-s}
                       R(\operatorname{Ad} U_{-s} C)\,ds\right\|
            \le C_{J_0} q^{-J_0}p_m(C).
       \quad}                                                        \tag{5}
$$
这是 $U_{-s} R(C)=e^{-s}R(\operatorname{Ad} U_{-s} C)$ 的结果。若要所用测试始终有严格余量，可将积分截至充分大固定 $|s|\le S$，由粗图和 Gaussian 尾付任意指定幂，$S$ 先按该粗界和精度选。高斯加有限 Hermite 项可使低阶正矩为零。$m$ 可依赖 $J_0$，故若测试磨光宽度是 $q^{-\lambda}$，应先定 $J_0$ 后定足够小的 $\lambda$。

**范围。** (5) 只给磨光后的真空交换。要在整个单位球上得到未磨光的代数估计，仍须在态或能带测试上撤推进磨光。用普通能量图替代所有推进图会漏掉高静止自旋。

[slit]: ../../20261211-c4-06-exterior-response/jet/slit.md
[cut]: ../../20261211-ising-kac-fold/generator/cut.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[point]: ../../20261211-conformal-locality/shellflux/point.md
[profile]: ../ward/algebra.md
[real]: ../../20261211-ising-kac-fold/mirror/real.md
[strip]: ../../20261211-tangent-uniqueness/harnack/rotation/wedge.md
