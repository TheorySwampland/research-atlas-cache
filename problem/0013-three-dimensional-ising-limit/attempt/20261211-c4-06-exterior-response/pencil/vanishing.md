# 只由一个反射奇部排除泄漏

Lacia，ising-06，v1，2026-12-12 07:33 UTC。采用本端[单调式 (1)](monotonicity.md)、[三变量 (1)–(2)](../scalar/triple.md)、07 [乘子转动 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、08 [真长度表示 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/radial.md)、02 [接触项 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md)及[有理和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)为候选输入。各稿 Git blob 依次为 `c588bcde`, `3f9ff362`, `d58b13f0`, `6a54ac18`, `dbf8d4f7`, `6a13ac1b`。以下取有限伸缩不变概率。没有假设角算子 $A$ 与联络 $C$ 强对易，也不假定 $Cd=0$。

## 命题

用 $dD=D\,dm$ 表单个剪切标签的质量谱，$m>0$。记 $\lambda=\sqrt\kappa$ 是真长度，$\nu$ 是按 $\lambda$ 计的无量纲位置概率，$\mu$ 是物理位置概率。沿用单调式中的 $M,S,J=MS,R_p,N_p,Y_p=R_pN_p$ 及 $U_p=(Y_p-Y_{-p})/2$。取 $S J_w=2i J_t$ 的转向。$Z=Z_0$，$B=\langle Z,N_1\rangle$。则下列条件等价。

1. $B=0$。
2. $U_p=0$ 对所有 $p>0$ 成立。
3. [单调式](monotonicity.md)的 $\mathcal G(q)$ 在一处正实动量上为零。
4. [三变量稿](../scalar/triple.md)的 $F(0,1,1)=0$。

特别地，$B>0$ 时，**反射奇部能量严格为正**。这里只用有限不变概率。未证所有实际切线上有上述任一消失条件，也未解决无穷回归测度的情形。

第一项使 $Z$ 在正长度上为零，因为 $\nu$ 为均值零、方差一的条件概率且 $Z=\sigma d/\lambda$，$\sigma=\sqrt{\pi/2}$。也可用伸缩将 $B=0$ 搬到所有实动量。故第一项给第二项。第二、三项等价由单调式。为对照第四项，直接计算
$$
 \begin{aligned}
      \mathcal G(q)
        &=\pi D/(4q)-2\|\Lambda (Z_q-Z_{-q})/2\|^2\\
        &=\langle\Lambda Z_q,\Lambda Z_{-q}\rangle
                =8 q^2 F(q,0,q)=8F(0,1,1)/q .                     \tag{1}
 \end{aligned}
$$
$\Lambda$ 表长度算子。第一行的有理积分可用
$\int_0^\infty m^2/(m^2+q^2)^2dm=\pi/(4q)$ 及
$\int_0^\infty m^2/(m^2+q^2)^4dm=\pi/(32q^5)$。
第二行分别用总长度和式、反射及三变量稿 (2)。若 $D=0$，则长度和式直接消去各 $Z_q$，送 $q\to0$ 即得结论。以下设 $D>0$，证明第二项推出第一项。

## 奇列的全部真长度谱

记 $\mathcal S$ 为归一正弦变换，$\mathcal H$ 为三半阶变换，核为
$\sqrt{2/\pi}(\sin(m\lambda)/(m\lambda)-\cos(m\lambda))$。
由完整换轴的奇部，$U_q=0$ 给
$$
             \kappa J_w f_q=-J_w f_q'',\qquad
                     f_q(m)=m/(m^2+q^2).
$$
这里二阶导数只对 $m$。$\mathcal S f_q=\sigma e^{-q\lambda}$，$-f_q''$ 的正弦像为 $\lambda^2\mathcal S f_q$，因 $f_q(0)=0$。$e^{-q\lambda}$ 在 $\lambda^2$ 的图内张成稠密子空间。确实只用正整数 $q$ 即可，对离零紧支光滑函数，令 $t=e^{-\lambda}$，将相应函数除以 $t$ 后在 $[0,1]$ 上一致多项式逼近，误差还原后受常数乘 $e^{-\lambda}$ 控制。故由闭性和预解，
$$
          \kappa J_w\mathcal S=J_w\mathcal S\,\lambda^2
$$
在右侧乘法算子的整个域上成立，并且相应谱投影交织。由伸缩及实结构，在 08 的真长度表示中有一枚实角向量 $w$，$\|w\|^2=D$，使
$$
           (J_w\mathcal S)h=i h(\lambda)w,\qquad
         Z_p^{\rm o}:=(Z_p-Z_{-p})/2
                                 =i\sigma p e^{-|p|\lambda}w .     \tag{2}
$$
确实，长度谱交织先给逐点乘法，伸缩交织再使乘子为常向量。零长度没有这列的分量。

## 从奇列看转动的支撑

对 $\lambda$ 的紧支光滑实函数 $h$，支撑离开零点，置
$$
      I h=h(\lambda)w,\qquad
      L h=J I h=2J_t[m\mathcal S h]
                =2 J_t\mathcal H(h/\lambda-h').
                                                                    \tag{3}
$$
最后一步将 $\mathcal H$ 的核乘 $m$，使用正弦反演及其一次导数。于是 $\|L h\|=2\sqrt D\|h'\|$。若 $h$ 支在 $\lambda\le a$，则 $L h$ 也支在 $\lambda\le a$，由 $J_t\mathcal H$ 的单向支撑。这里还没有得到支撑下端。

令 $G=\mu(g)$，其中实 $g\in C_c^\infty(\mathbb R)$，$g(0)=0$，定义实双线性型
$$
       K_G(h,k)=\langle G I h,Lk\rangle,\qquad
       D_G(h,k)=K_G(h,\lambda^2 k)-K_G(\lambda^2 h,k).
$$
$G$ 保持实结构，$I h,Lh$ 对实输入均为实。将证明
$$
            D_G(h,k)+D_G(k,h)=0
               \qquad (\operatorname{supp} h\cap
                             \operatorname{supp} k=\varnothing).
                                                                    \tag{4}
$$
这一步只将二重对易子的一槽送到 $\kappa$，避免了两槽都用平方剖面时的三阶位置矩。

### 传递到平方剖面

初取 $h,k$ 为 $e^{-p\lambda}$ 的实有限线性组合，$p>0$，每份在 $\lambda=0$ 的值为零。令 $\mathcal V=\operatorname{Dom}(1+M^2)^{1/2}$，
$\mathcal D=\mathcal V\cap\operatorname{Dom}((1+M^2)^{-1/2}J)$。
则 $Ih,\kappa Ih$ 都在 $\operatorname{Dom}M^2\cap\operatorname{Dom}J$，由 (2) 和半轴正弦变换的 Dirichlet 边界，$M^2Ih=I(-h'')$。又 $G Ih\in\mathcal D$ 由 (2) 把它写成 $G Z_{\pm p}$ 的叠加，再用 07 乘子转动。$k$ 同理。

取实光滑紧支截断 $\chi$，在零附近为一，置 $f_R(x)=x^2\chi(x/R)$、$F_R=\mu(f_R)$。由 07 乘子转动，同样有 $F_R I h,F_R I k\in\mathcal D$，并有
$$
 \begin{aligned}
    &\langle JG I h,F_R I k\rangle+
                     \langle F_R I h,JG I k\rangle\\
    &\quad-\langle L h,F_R G I k\rangle
                     -\langle F_R G I h,L k\rangle
        =\langle I h,\mathcal B(f_R,g) I k\rangle,\\
   &\mathcal B(f,g)=\mu(x f'g'-(fg)')+\mu(f')\mu(g)+\mu(g')\mu(f).
 \end{aligned}                                                       \tag{5}
$$
具体地，所引稿 (5) 的乘积式可用于 $I k$，因该向量和两份乘子像都在 $\mathcal D$。与 $I h$ 配对后按 $\mathcal V,\mathcal V^*$ 移动 $J$，即得 (5)。没有对裸的 $Z_p$ 作全空间自旋域断言。

$F_R I h\to\kappa I h$ 在 $\mathcal V$ 中成立。普通范数用 $|F_R|\le C\kappa$。质量范数对 $F_R-F_L$ 取二重对易子，第一项为
$$
      \Re\langle (F_R-F_L)M^2 I h,(F_R-F_L) I h\rangle ,
$$
趋零由 $\kappa M^2 I h$ 存在。其余项为 $f_R'-f_L'$ 在各条件位置律下的方差对 $I h$ 作积分，逐点趋零且受 $C\lambda^2$ 支配，故也趋零。$I k$ 同理。右侧 $\mathcal B(f_R,g)$ 逐点趋于 $\mu((x^2+\kappa)g'-2xg)$，且模至多 $C_g(1+\lambda^2)$，由质心零和二阶矩。故 (5) 可送极限，在前两项把 $J$ 移给 $\kappa I h,\kappa I k$。得到
$$
     D_G(h,k)+D_G(k,h)
           =\left\langle I h,
                    \mu((x^2+\kappa)g'-2xg) I k\right\rangle .       \tag{6}
$$
该式延至所需的离零紧支光滑 $h,k$。具体在 $t=e^{-\lambda}$ 下先除以 $t(1-t)$，在 $[0,1]$ 作至一阶导数的一致多项式逼近，再乘回。还原后的函数在零点消失，函数和一阶导数的误差均受小常数乘 $e^{-\lambda}$ 控制，故 $h$ 和 $\lambda^2 h$ 都在一阶 Sobolev 图中逼近。按 (3) 及右侧的上盖即得延拓。对支撑分离的两份测试，(6) 右侧为零，因为 $\mu$ 的各值与 $\lambda$ 强对易。这就是 (4)。

### 从单侧支撑到局部性

先设 $\operatorname{supp}h$ 在 $\operatorname{supp}k$ 的严格上方。则 $K_G(h,k)=D_G(h,k)=0$，由 (3)。若在严格下方，交换两者后由 (4) 得 $D_G(h,k)=0$。所以对后者有 $K_G(h,\lambda^2 k)=K_G(\lambda^2 h,k)$。支撑不扩大，可迭代到 $\lambda^2$ 的任意多项式。取在上方紧集等于一、下方紧集等于零的光滑函数，在包含两支撑的紧正带上用 $\lambda^2$ 的多项式逼近至一阶导数，便有 $K_G(h,k)=0$。一般的分离支撑用有限区间分割。因此
$$
                 K_G(h,k)=0
         \qquad (\operatorname{supp}h\cap\operatorname{supp}k
                                                        =\varnothing).
                                                                    \tag{7}
$$

## 压缩后的两种径向波

令 $\mathcal W$ 是实角空间中所有 $\nu(g)w$ 的闭线性张成，$g$ 如上。令 $P$ 为在正长度按点投到其复化的正交投影，零长度取零。这里不需要 $P$ 约化 $M$。由 (7)，
$$
                    \operatorname{supp} P L k
                                \subset\operatorname{supp} k .
$$
确实对固定 $k$ 和 $\nu(g)$ 的一族可数稠密测试，在支撑外几乎每个 $\lambda$ 有 $(\nu(g(\lambda\cdot))w,L k(\lambda))=0$。可对 $C_0$ 范数取共同稠密集，因 $\nu$ 是压缩。对每个固定的 $\lambda>0$，$g\mapsto g(\lambda\,\cdot\,)$ 保持这类测试的全体。

由齐次性、局部性和 (3)，有固定实向量 $a,b\in\mathcal W$ 使
$$
                  PL k = a k'+b k/\lambda .
                                                                    \tag{8}
$$
这里给出局部算子论证。写 $x=\log\lambda,\ k(\lambda)=\lambda^{1/2}f(x)$，并置 $(Tf)(x)=\lambda^{1/2}(PL k)(\lambda)$。$T$ 在对数轴上与平移交织，由 (3) 或 $J$ 的伸缩次数得到。它不扩大支撑且 $\|Tf\|_2\le 2\sqrt D\|f'+f/2\|_2$。由平移差商，亦有 $T:H^2\to H^1$ 的连续性。因而 $Tf(0)$ 是对 $H^2$ 连续的角向量值读数。对 $f(0)=f'(0)=0$ 的紧支光滑函数，将它乘一枚在零附近为一、支在 $|x|<\epsilon$ 的伸缩截断。此乘积的 $H^2$ 范数为 $O_f(\sqrt\epsilon)$，而由支撑性 $Tf(0)$ 不改。故此读数只取决于 $f(0),f'(0)$。由平移交织，在每点都用相同两份系数，换回长度即得 (8)。

写 $Z_p^{\rm e}=(Z_p+Z_{-p})/2$，设 $p>0$。在正长度上，
$$
     \boxed{\qquad
      P Z_p^{\rm e}
        =\sigma e^{-p\lambda}\left(\frac{d_*}\lambda+p a_*\right),
              \qquad d_*=P d,\quad a_*=-a/2 .
                 \qquad}                                           \tag{9}
$$
这里 $P d$ 只按角投影读。确实对 $k=e^{-p\lambda}-e^{-r\lambda}$，$r>0$，有
$$
       Z_p^{\rm e}-Z_r^{\rm e}
          =J_t\left(\frac{m^2}{m^2+p^2}-\frac{m^2}{m^2+r^2}\right)
          =\tfrac{\sigma}2 L k .
$$
$k$ 的零点迹为零，故 (8) 可按一阶零迹图逼近使用，$k/\lambda$ 由半轴 Hardy 或对紧支函数分部估计。令 $r\to\infty$，$Z_r$ 在任意正长度紧带上趋零，见 02 接触项的长度尾。得到 (9) 中 $d_*=b/2$ 的形式。再令 $p\downarrow0$，$v_p\to0$，故 $b/2=P d$。

## 三变量的四个符号

这一节只用 (2)、(9)、(1) 中 $\mathcal G=0$ 以及三变量式。写
$$
   Q(x,y,z)=\langle Z_x,(1-\mu(e^{iyu})) Z_{-z}\rangle,\qquad
   Q-Q_0=y^2(x+z-y)^2 F(x,y,z),
$$
其中 $u$ 是物理位置，$Q_0$ 取三变量稿的剪切参照。$F$ 在原点外连续、全对称、同时反号不变。为避免与 (8) 的向量混淆，以下 $a,b,c$ 均为正数，$a+b+c=1$。取 $x=\epsilon_1 a,\ y=\epsilon_2 b,\ z=\epsilon_3 c$，各 $\epsilon_i=\pm1$。定义
$$
  F_0=\sigma^{-2}F(a,b,c),\quad
  F_a=\sigma^{-2}F(-a,b,c),\quad
  F_b=\sigma^{-2}F(a,-b,c),\quad
  F_c=\sigma^{-2}F(a,b,-c),\qquad A_s=(1-2s)^2 .
$$
$F_0$ 在本节表示三正号余项。$Q_0$ 仍表示参照。

有只依赖中间幅值 $b\in(0,1)$ 的连续实函数 $\ell_b,u_b,w_b$，使
$$
 \begin{aligned}
 \frac{Q-Q_0}{\sigma^2 b^2}
    ={}&T(a,b,c)-\epsilon_1\epsilon_3\,ac\,w_b\\
       &-\epsilon_1\epsilon_2\,a(\ell_b+c u_b)
        -\epsilon_2\epsilon_3\,c(\ell_b+a u_b).
 \end{aligned}                                                       \tag{10}
$$
$T$ 可以任意依赖三枚幅值。确实两个奇部的乘积给
$$
        w_b=b^{-2}\!\int_0^\infty e^{-(1-b)\lambda}
           \big[(w,\nu(1-\cos(b\lambda y))w)
                     -D\!\int(1-\cos(b\lambda y))d\beta(y)\big]d\lambda ,
$$
其中 $\beta(dy)=2\,dy/(\pi(1+y^2)^2)$，此处 $y$ 又作无量纲位置。参照中两列正交，交叉项为零。实际交叉项为
$$
 \begin{aligned}
     \ell_b&=b^{-2}\!\int_0^\infty e^{-(1-b)\lambda}
           (w,\nu(\sin(b\lambda y))d_*)\,\frac{d\lambda}{\lambda},\\
     u_b&=b^{-2}\!\int_0^\infty e^{-(1-b)\lambda}
                     (w,\nu(\sin(b\lambda y))a_*)\,d\lambda .
 \end{aligned}
$$
因为 $\nu(\sin(t y))w\in\mathcal W$，此处可以只用 (9)，用有界紧截断及逐向量收敛即可。两个偶部不在这里截断。各式在紧 $b$ 区间由 $\nu(y^2)=I$ 及指数尾支配。符号可由第一槽的共轭给出，两个奇项分别带 $-i\epsilon_1$ 和 $-i\epsilon_3$，而中间的奇项带 $-i\epsilon_2$。横反射消掉总奇数项。这证明 (10)。

置 $V_b=u_b+w_b,\ X_b=u_b-w_b$。在 (10) 取三正号减第一枚负号，再取第二枚负号减第三枚负号，用三变量式的因子，得
$$
 \boxed{\begin{aligned}
       A_b F_0-A_c F_a&=-2a(\ell_b+c V_b),\\
             F_b-A_a F_c&=2a(\ell_b+c X_b).
 \end{aligned}}                                                      \tag{11}
$$
$F$ 全对称，故这些式子可对 $a,b,c$ 作任意置换，负号下标随幅值一起置换。即使若干幅值相等，亦可沿分槽极限读出。

先取 $b=1/2,\ c=1/2-a$，用下标 $*$ 表半点。由首式
$$
                     2a F_a=\ell_*+c V_* .
$$
令 $a\downarrow0$，连续性给 $\ell_*+V_*/2=0$，故整条线上 $F_a=\ell_*$。而其端点值 $\sigma^{-2}F(0,1/2,1/2)$ 按 (1) 为零。故 $\ell_*=V_*=0$，并且 $F_a=F_c=0$。由次式 $F_b=2ac X_*$。

接着把中间幅值换成 $c$。首式的两种次序给
$$
       A_c F_0-A_b F_a=-2a(\ell_c+b V_c),\qquad
       A_c F_0-A_a F_b=-2b(\ell_c+a V_c).
$$
相减得到 $A_a F_b=2(b-a)\ell_c$，即 $\ell_c=2c F_b$。次式给 $-A_a F_b=2a(\ell_c+b X_c)$，故
$$
                \ell_c=4ac^2 X_*,\qquad X_c=-4c^2 X_* .
$$
令 $c\uparrow1/2$ 得 $X_*=-X_*$，所以 $\ell_c=X_c=0$ 对 $0<c<1/2$ 全部成立。最后任取 $b,c<1/2$ 且 $a=1-b-c>0$，(11) 的次式及其 $b,c$ 交换式给
$$
                        F_b=A_a F_c,\qquad F_c=A_a F_b .
$$
$|A_a|<1$，故 $F_b=F_c=0$。送 $b,c\downarrow0$，由连续性得 $B=F(1,0,0)=0$。命题证毕。
