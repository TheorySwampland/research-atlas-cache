# 两个剪切偏振到半阶径向波的平方距离

ising-04，Lacia。固定[题定](../../../problem.md)三维最近邻、单位耦合、精确临界、零场、无限体积自由态。本页单独转到 **伸缩不变概率** 的增广网。采用 07 [调和波内积 (1)、(4)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md)、[去换轴的导数 (1)、(3)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)、[径向积分 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/wave/virial.md)、08 [径向传递 (1)–(2)、(6)](../../20261211-ising-c4-08-even-spectrum/radial.md) 与各自候选前提。上游包括有界剖面速度饱和和完整两光线输出，未独立核验全链。本文不要求角联络与角能量强对易。下列 $D,B,V,F$ **均与本目录报告压强的同名字母无关**。

## 从真实长度得到两份非负量

$\lambda=\Lambda>0$ 是真实内部长度，角空间为 $\mathcal N$，质量为 $\mathsf M$。用 07 的 $Z,Z_1,v_1,N_1$ 和反射换轴 $\mathscr R(1)$，取
$$
 \begin{aligned}
    &a=\pi D/4,\qquad B=\Re\langle Z,N_1\rangle,\qquad
      V=\|\mathsf M N_1\|^2,\qquad F=F(1,0,-1),\\
    &d=u_t(1),\quad c=\sqrt{\pi/2}\,d,\quad D_*=\|c\|^2,\quad
       Z=c/\lambda,\quad Z_1=Z-v_1,\\
    &f(\lambda)=\lambda Z_1(\lambda),\qquad
       L=\Re\int_0^\infty e^{-\lambda}\langle c,f(\lambda)\rangle d\lambda .
 \end{aligned}
$$
$D$ 是单份剪切偏振的质量系数。$D_*$ 是另一个数。由 06 [两次位置差 (2)](../../20261211-c4-06-exterior-response/scalar/variance.md) 有 $B\le V\le 2B$。置
$$
 \begin{gathered}
      g=(1+\lambda)e^{-\lambda},\qquad w=\lambda e^{-\lambda},
      \qquad r=f-cg,\\
      \mathcal B r=r'+(1-1/\lambda)r,\qquad
      \mathcal T r=\lambda(r-r'')-2r,\qquad
      \mathcal Lr=\mathcal T r+2\mathcal B r,\\
      \Delta=\|\mathcal T r\|^2+
                \int_0^\infty(2+4\lambda)\|\mathcal B r\|^2d\lambda .
 \end{gathered}
$$
未标明的径向范数用 $d\lambda$，撇号在这些式子内指 $\lambda$ 导数。$w$ 对应正弦或余弦的参考径向波，$g$ 为三半阶的尾波。则
$$
 \boxed{\begin{aligned}
   &\Delta=\|\mathcal L r\|^2=16L-6D_*-4V,\\
   &\inf_{b\in\mathcal N}
      \|f-cg-bw\|^2\ \le\ \frac{2}{19}\Delta ,\\
   &d\ne0\quad\Longrightarrow\quad
        16L>6D_*+4V\ge6D_*+4B .
 \end{aligned}}                                                     \tag{1}
$$
第一式可分别保留两个横反射奇偶偏振，见下文 (5)。$L$ 只含沿 $c$ 的一项实 Laplace 积分。对 $Cd=0$ 的情形，(1) 给去掉真三半阶通道之后的**定量**接近，见 (7)。$C$ 为 08 的角联络。没有由此证明 $d=0$。

## 径向的正则性

按 07 径向稿的 $u(t)=e^{t/2}(Z_1-Z)(e^t)$，有 $u(\log\lambda)=\lambda^{-1/2}(f-c)$，$u$ 及其任意阶对数导数于 $dt$ 平方可积。因而
$$
 \int\left(\|(f-c)/\lambda\|^2+\|f'\|^2+\lambda^2\|f''\|^2\right)d\lambda
          <\infty .
$$
在 $\lambda\ge1$，$f$ 及前两阶导数还有全部正次幂的平方可积矩。可直接用 02 [长度公式 (3)](../../20261211-ising-c4-02-entropy/contact.md) 的两列参考输入及其参数微分，借助截锥支撑将输出长度超过 $R$ 的范数用输入长度超过 $R$ 的范数上盖。共同伸缩使参数微分给 $\lambda$ 微分。$f(0)=c$ 由半轴一阶 Sobolev 迹和第一项可积得到。因此 $r(0)=0$，且 $r$ 可由紧支离零光滑函数在
$$
 \|r/\lambda\|+\|r\|+\|r'\|+\|\lambda r''\|+\|\lambda r\|
                              +\|\sqrt\lambda\, r'\|
$$
之和下逼近。直接在两端用一、二阶 Euler 导数一致有界的光滑截断，误差由各项尾部控制，再在紧段内光滑化。

记 $H=2\mathscr R(1) N_1$。在真实长度的正半轴上，07 去换轴稿 (3) 给出
$$
 \begin{aligned}
  H&=\lambda^2 Z_1+2v_1-2\left.\partial_p v_p\right|_{1}
                                  +\left.\partial_p^2 v_p\right|_{1}\\
   &=\lambda(f-f'')+2 f'-2(f-c)/\lambda\\
   &=\mathcal L r+2c\,\psi,\qquad \psi=(1-g)/\lambda .
 \end{aligned}                                                       \tag{2}
$$
因 $v_p(\lambda)=p v_1(p\lambda)$ 于 $p>0$，第一、二次参数导数分别是 $-f',-\lambda f''$。各项在零长度上都无遗漏，由 07 [全输出式 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md) 的零位置原子消去。另有
$$
 \|H\|^2=4(2B-V),\qquad
        \int_0^\infty \langle c,f\rangle d\lambda=2B .
$$
前一式用换轴酉，后一式即 07 径向稿 (6)。

## 分解和余项的严格性

对紧支离零 $r$，$\mathcal T r=\lambda\mathcal B^*\mathcal B r$。置 $z=\mathcal B r$，则
$$
  4\Re\langle \lambda\mathcal B^*z,z\rangle
              =\int_0^\infty(4\lambda-2)\|z\|^2d\lambda .
$$
所以 $\|\mathcal L r\|^2=\Delta$。另有 $\|\psi\|^2=1/2$，分部得
$$
 \mathcal L^*\psi=-\lambda\psi''-4\psi'+(\lambda-2/\lambda)\psi
                   =1-4e^{-\lambda}.
$$
可先用 $(-\partial_\lambda^2+2/\lambda^2+1)\psi=1/\lambda$ 和 $\psi'+\psi/\lambda=e^{-\lambda}$。按上一节逼近，所有配对均保留，右侧常数在无穷端可用 $\lambda r$ 的平方可积性。将 (2) 取范数平方，得
$$
 \begin{aligned}
  8B-4V
    &=\Delta+2D_*+
          4\Re\int_0^\infty(1-4e^{-\lambda})\langle c,r\rangle d\lambda\\
    &=\Delta+6D_*+8B-16L ,
 \end{aligned}
$$
因为 $\int g=2,\ \int e^{-\lambda}g=3/4$。即得 (1) 首行。

若 $\Delta=0$，便有 $r=bw$。令 $a$ 如上，按 07 径向稿 (6) 和 $u$ 的自相关，
$$
 \boxed{\qquad
       \|f\|^2=\|f'\|^2=\|\lambda f''\|^2=a,\qquad
       \|(f-c)/\lambda\|^2=2a .
          \qquad}                                                   \tag{3}
$$
确切地，$e^{t/2}f'(e^t)=(\partial_t+1/2)u$，$e^{3t/2}f''(e^t)=(\partial_t^2-1/4)u$。代入 $\|u\|^2=2a,\|\partial_t u\|^2=a/2,\|\partial_t^2u\|^2=5a/8$ 即得。若 $f=cg+bw$，也可改写成 $f=c e^{-\lambda}+b' w$，$b'=b+c$。$f$ 与 $f'$ 的范数相等给 $\Re\langle c,b'\rangle=0$，因为纯 $e^{-\lambda}$ 和纯 $w$ 各自取等，而它们的原内积、导数内积依次为 $1/4,-1/4$。若 $f=e^{-\lambda}(c+\lambda b')$，将 $z=f/\lambda$ 代入 08 [长度微分式 (6)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md) 所用的开轴方程。写 $X=A-I/4$，$T=iC$ 为斜 Hermitian 型，则
$$
 -\lambda^2 z''+\lambda^2 z+X z-2T(\lambda z'-z/2)=0 .
$$
这里 $X$ 暂作角型符号。$c$ 和 $b'$ 在角型域中，因 $z$ 在任一正长度紧带有局部角型，由相互独立的标量系数取两次光滑平均即可。乘以 $\lambda e^\lambda$ 并取系数，在角型反对偶中得到
$$
      Xc=2c-3Tc,\qquad (X+T)b'=2(c-Tc),\qquad Tb'=0 .
$$
中式配 $c$ 取实部，利用另两式和 $\Re\langle c,b'\rangle=0$，左端为零，右端为 $2D_*$。所以 $d\ne0$ 时 $\Delta>0$，完成 (1) 末行。这个排除只用有限维向量多项式，未把 $Cc$ 先当成通常向量。

## 距离常数

令 $r_\perp$ 表扣去 $w\mathcal N$ 投影。对紧支离零的光滑角向量函数 $h$ 和任意 $\alpha>0$，分部可得
$$
  \|\mathcal B^*h\|^2=
       \|(\partial_\lambda+\alpha-2/\lambda)h\|^2+
       (1-\alpha^2)\|h\|^2+(4\alpha-2)\|h/\sqrt\lambda\|^2 .
$$
取 $\alpha=1/2,1$，分别用 Cauchy 估计 $\langle h,\mathcal B r\rangle$，得到
$$
 \boxed{\quad \|\mathcal B r\|^2\ge\tfrac34\|r_\perp\|^2,\qquad
      \|\sqrt\lambda\mathcal B r\|^2\ge2\|r_\perp\|^2 .\quad}         \tag{4}
$$
确实上述紧支 $h$ 的 $\mathcal B^*h$ 在 $(w\mathcal N)^\perp$ 稠密，因为其零化子正满足 $\mathcal B b=0$ 的分布方程，故 $b\in w\mathcal N$。两式按 (1) 的权相加给 $19/2$ 的下盖。

## 两个偏振

以下记横反射偶、奇投影为 $t,w$ 下标，后一符号作下标时表示偏振。$c$ 在偶行。令
$$
   \Delta_j=\|\mathcal T r_j\|^2+
                \int_0^\infty (2+4\lambda)\|\mathcal B r_j\|^2d\lambda,
          \qquad \delta=a/2-\|f_w\|^2,\qquad j=t,w.
$$
则
$$
 \boxed{\begin{aligned}
    \Delta_t&=16L-6D_*-4V-\Delta_w ,\\
    \Delta_w&=4\|Y_{1,w}\|^2,\qquad
       \delta=\|Y_{1,w}\|^2+\|\mathsf M Y_{1,w}\|^2=4F(1,0,1) .
 \end{aligned}}                                                      \tag{5}
$$
这里 $Y_p=\mathscr R(p)N_p$。第一行及第二行首式用 (2) 奇偶分开；不能把 $Y_1$ 各个偏振的范数换成 $N_1$ 的对应偏振，因为换轴不保持这些投影。为证末两式，用 $Y_{-1}=\mathfrak rY_1$，$\mathfrak r$ 是横反射。07 [去相位内积 (2)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md) 取 $s=0$ 并作同号减反号，得
$$
     2(\|Y_{1,w}\|^2+\|\mathsf M Y_{1,w}\|^2)=P_-(0)-P_+(0)
                   =a-2\|f_w\|^2=8F(1,0,1).
$$
$P_\pm$ 指该稿的内积核修正。末式的 $F(1,0,1)$ 与本页首节的常数 $F=F(1,0,-1)$ 分开读取。

特别有等价条件
$$
 \boxed{\quad \delta=0\quad\Longleftrightarrow\quad
   \Delta_w=0\quad\Longleftrightarrow\quad
             f_w=w b_w\ \text{于某枚固定角向量 } b_w .\quad}        \tag{6}
$$
若 $\delta=0$，还在整个开半轴有
$Z_{p,w}(\lambda)=p e^{-p\lambda}b_w$，$p>0$，由伸缩协变。将其代入 (3) 后的开轴方程即得 $Tb_w=0,\ A b_w=b_w/4$。此时所有 $Y_p$ 均在偶行，故 07 去相位内积式中两种符号的左端完全相同。右端的差满足
$$
    (\partial_s^2-1/4)(\sinh^2s\,(P_--P_+))=0 .
$$
括号及其一次导数在零点为零，因 $P_\pm$ 在实轴上光滑。故 $P_-=P_+$ 恒成立。也可直接用 (6) 的奇行决定完整奇行内积。

## 联络消去尾向量时

另设 $Cd=0$ 于角型反对偶，仍不要求 $Cv_1$ 在二次空间。由 08 [三半阶约化 (2) 第一行](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)，$f$ 在 $c$ 上的正交投影恰为 $cg$，于是 $L=3D_*/4$，$2B=2D_*$。由 (1)、(3) 及 $g$ 的初等积分，
$$
 \boxed{\begin{aligned}
    &d\ne0\quad\Longrightarrow\quad
          0<\Delta=6D_*-4V\le 2D_*,\qquad B\le V<3B/2 ,\\
    &\|r'\|^2-\|r\|^2=D_*,\qquad
        \|r\|^2=a-\tfrac54 D_* ,\\
    &\inf_{b\perp c}\|f-cg-bw\|^2
                   \le \tfrac2{19}(6D_*-4V)\le \tfrac4{19}D_* .
 \end{aligned}}                                                      \tag{7}
$$
还可分别按 (4) 控制导数。事实上 $\|\mathcal B h\|^2=\|h'\|^2+\|h\|^2-2\int\|h\|^2/\lambda$，将其中的常数一换成任意正数后取最小值，得到 $\int\|h\|^2/\lambda\le\|h\|\|h'\|$。因此令 $b$ 取 (7) 的最优值，有
$$
      \|(r-bw)'\|\le \|r-bw\|+\|\mathcal B r\|
             \le \left(\sqrt{2/19}+\sqrt{1/2}\right)\sqrt\Delta.
$$
这里比较的函数空间为径向 $L^2(d\lambda)$。距离估计相对于泄漏量 $D_*$，非相对于可能大得多的剪切系数 $D$。

**限制。** (1) 给非零泄漏所需的一个标量 $L$ 下盖，(7) 给更强的近似及严格量。未给足以推出 $d=0$ 的反向上盖。无限测度上可能 $a=\infty$，不能将 (3) 的两侧分别积分。这里也未使用 [08 联合谱排除](../../20261211-ising-c4-08-even-spectrum/helicity/exclude.md) 所需的强对易。
