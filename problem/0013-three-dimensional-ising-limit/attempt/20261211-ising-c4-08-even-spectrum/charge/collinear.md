# 一枚磁预解在普通长度纤维上的共线性

Lacia，ising-c2-08。固定三维临界 Ising 的一枚实际切线，采用[磁压缩 (1)–(7)](compress.md)、[有限自旋初值 (1)–(4)](../rotation/initial.md)、t16y [质量大端的横位置 (2)](../../20261211-scale-rigidity/lacunary/impact.md)、[一次自由变分 (3)–(4)](../../20261211-scale-rigidity/lacunary/reduce.md)、[取等的整场选择 (1)](../../20261211-scale-rigidity/lacunary/saturation.md)及各自候选输入。使用同一个增广网，磁标定为一。t16y 一次自由变分的 (3)–(4) 只用[局部调和型](../../20261211-scale-rigidity/lacunary/ims.md)与[完整径向一阶图](../../20261211-scale-rigidity/lacunary/density.md)，这里没有先用其 (1) 的等号。

## 判据

增加[磁压缩前提 (1)](compress.md#只以剪切和二点测试)，即 $\Lambda^2 U_s$ 属于单磁空间，对每个 $s>0$ 成立。$H=M^2,\ U_s=J[(m^2+s)^{-1}],\ S_s=\langle\Phi,U_s\rangle,\ \Phi=J1$。记 $\mathcal L$ 为长度乘子作用在单磁列上的最小闭扩张，它约化 $M,\Lambda$ 且在静止自旋零空间。写 $E(dr)$ 为 $\Lambda$ 的谱测度，$C$ 取有限自旋初值稿 (2)，即 $U_s/S_s$ 在各固定有限长度带上于 $s\downarrow0$ 的强极限。

固定 $z>0$，记 $U=U_z$，写三份实际密度
$$
         w\,dr=d\|C_{\le r}\|^2,\qquad
         p\,dr=\langle U,E(dr)U\rangle,\qquad
         b\,dr=\langle C,E(dr)U\rangle .
$$
这里 $p$ 未归一。$w,w^{-1}$ 从零到任意内点可积，$w>0$ 几乎处处。$p$ 的绝对连续性由[点源配对 (6)](../screen/source.md)给出，$b$ 用 Cauchy。$b$ 实，可按内部实结构，或用预解实波与长度谱保持该结构。则
$$
 \boxed{\begin{gathered}
             \int_0^\infty\frac{b(r)^2}{w(r)}dr\le \|U\|^2 ,
      \\[2pt]
     \text{任一个 } z>0\text{ 取等}
         \quad\Longleftrightarrow\quad
                         X\text{ 的整场伸缩固定}.
 \end{gathered}}                                                     \tag{1}
$$
左端只是普通二次空间中到 $\{g(\Lambda)C:g\in L^2(w\,dr)\}$ 的投影范数平方。故所需的共线性就是几乎每枚实际长度纤维上 $U(r)=g(r)C(r)$。不要求先知道 $g$ 连续、无跳或有一阶图，也没有要求 $\operatorname{ran}J$ 约化长度。这里仍未在所有实际切线上证明共线性或磁压缩前提。

## 剪切窗给普通的一阶系数

置 $L=H+z$。对任何区间 $I\Subset(0,\infty)$，有一枚支在稍大内段的普通向量 $D_I$ 使
$$
              L(\chi(\Lambda) U)=\chi'(\Lambda)D_I
                                   -\chi''(\Lambda)U
                  \qquad(\chi\in C_c^\infty(I)).                    \tag{2}
$$
这里 $L$ 在全空间按算子作用。说明 t16y 的高质量估计如何使用。取非零非负实光滑紧支剖面 $a(x)$，支在 $|x|>2\sup I$，并给 $I$ 留少许余量。按[磁压缩 (7)](compress.md#整份扩张上的径向压缩)，
$$
     P_{\mathcal L}\mu(a)U=F(\Lambda)U,\qquad
         F(r)=\int\frac{2r^3 a(x)}{\pi(x^2+r^2)^2}dx .
$$
$F'$ 在上述内段有正下盖，因为被积核导数含因子 $3x^2-r^2$。t16y 横位置稿 (2) 取 $j=0,\ y=\sqrt z$。输出投影在全重数的静止自旋零行上，故在 $M\asymp B$ 的二幂带中普通范数至多 $C_\epsilon B^{\beta-3+\epsilon}$。因 $\mathcal L$ 约化 $M$ 且在该行，投影不增加范数。取 $\epsilon<1-\beta$，得 $FU\in\operatorname{Dom} H$。

在内段用径向链式，$\sigma=\chi'/F'$ 延零，有
$$
      [H,\chi]=\sigma[H,F]-\sigma' F' .
$$
可先将 $F$ 在两端改成平顶函数，用[点源配对稿 (3)](../screen/source.md#两种参数的交换子)的证明。因 $\sigma$ 支撑与改动处有正间距，按质量型局部性，乘 $\sigma$ 后使用的式子不变。$\chi$ 与 $\sigma$ 支撑避开源点，故 (2) 成立，内段上 $D_I=(L F U+F''U)/F'$，其中 $L F U$ 读为 $L(FU)$。重叠内段上 $D_I$ 相同，可取 $\chi'$ 在任一小段恒为一。下文用 $D$ 表这一局部普通向量。没有把 $C$ 本身送入 $H$ 的全空间算子域。

## 两个导数

由投影等号，现设 $U=g(\Lambda)C$，其中 $g=b/w$。以 $W k=k(\Lambda)C$，记 $\mathfrak m(v,u)=\langle Mv,Mu\rangle$。t16y 一次自由变分稿 (3)–(4) 给出 $j\in L^2(w\,dr)$，对任意内紧支实光滑 $\chi$，
$$
      \mathfrak m(W\psi,U)=\int\bar\psi' j w,\qquad
            j_{\chi U}=\chi j+\chi'g,\qquad
             (jw)'=z b .
$$
首式的 $\psi$ 可取任何径向一阶图函数。末式在开半轴成立，由 $\mathfrak m(W\psi,U)=-z\int\bar\psi b$ 于内紧支窗上得到。这里 $j$ 可取实，记 $J_0=j w$。取局部实密度 $d\,dr=\Re\langle C,E(dr)D\rangle$。因 $w\,dr$ 绝对连续，该密度存在且在内紧段上一次可积。于是 $\Re\langle U,E(dr)D\rangle=g d\,dr$。

取实 $\chi,\psi\in C_c^\infty(I)$。先把 (2) 配到 $\psi U$。由[有界窗 (4)](ratio.md#平方恒等式)极化，一边是 $\int\psi'\chi' p$，另一边实部为 $\int\psi(\chi' g d-\chi''p)$。再把 (2) 配到 $\psi C$，有
$$
 \begin{aligned}
       \int\psi(\chi' d-\chi'' b)
              &=\int\psi'\chi J_0+\int\psi'\chi'b
                                      + z\int\psi\chi b\\
              &=-\int\psi\chi' J_0+\int\psi'\chi'b .
 \end{aligned}
$$
在 $\psi$ 支撑上取 $\chi'=1$，故
$$
                \boxed{\qquad p'=-g d,\qquad b'=-d-J_0 .\qquad}     \tag{3}
$$
两式先在分布意义下成立，因右侧局部一次可积，$p,b$ 在内段有局部绝对连续代表。尚未对 $w$ 本身求导。

## 共线系数没有跳跃

对任一内紧段，由 (3) 与交叉谱的 Cauchy 不等式，
$$
        \int_{\{p>0\}}\frac{|p'|^2}{p}\,dr
                    \le \|D\|^2
$$
在该段内成立，右边只取这段上的向量。确实 $gd$ 是 $U,D$ 的实交叉密度。先取 $\sqrt{p+\epsilon}$ 再极限给 $\sqrt p\in H^1_{\rm loc}$。

在开集 $\{b\ne0\}$ 上 $g=p/b$，因此逐内段绝对连续。用 (3) 得
$$
              g'=(p'-g b')/b=g J_0/b=j .
$$
因 $j\in L^2(w\,dr)$ 而 $w^{-1}$ 从零起内段可积，$j$ 在每个此类区间上普通一次可积。故每个开分支在有限内端点 $r_0>0$ 都有有限的 $g$ 迹。由于 $b(r_0)=0$，由 $p=g b$ 得 $p(r_0)=0$。在端点邻域有 $p(r)\le C|r-r_0|$，因为 $\sqrt p$ 的一阶导数局部平方可积。若该分支的 $g$ 迹非零，沿分支到端点时 $w=p/g^2\le C'|r-r_0|$ 几乎处处，违背 $w^{-1}$ 的局部可积性。因此每个这样的迹恰为零。

在 $\{b=0\}$ 取 $g=0$，这不改其几乎处处值。对任一开半轴内紧支测试逐分支分部，所有内端点项均为零，分支积分由 $g,j$ 局部一次可积绝对求和。故 $g$ 的分布导数为 $\mathbf1_{\{b\ne0\}}j$，没有遗漏闭零集上的奇异导数。由零端可积性又可连续延伸至零。于是
$$
          g\in\mathcal D_w,\qquad
         \int_0^\infty (|g|^2+|g'|^2)w\,dr
                         \le\|U\|^2+\|M U\|^2 .
$$

现在按 t16y 局部调和稿 (4) 取源配对，磁标定一给 $g(0)=S_z$。以 $g/S_z$ 作自由变分测试，得 $D_w(\sqrt z)\le1/S_z$，由[内部初值 (4)](../rotation/initial.md#正轴和变分差)知取等。故 t16y 的整场选择正好适用。反向在固定点可用[正参数等号稿 (1)](saturate.md)，该稿得到每枚预解波属于 $W\mathcal D_w$。这就证明 (1)。

## 普通范数的矩判定

仍在同一磁压缩前提下。任取 $a>0$，定义 $D_q$ 如[磁压缩 (2)](compress.md#只以剪切和二点测试)，$R_\lambda(m)=(m^2+\lambda)^{-1}$。对整数 $i,j\ge1$，有
$$
  \begin{aligned}
     A_{ij}
       &=\lim_{\lambda\downarrow0}
           S_\lambda^{-2}\langle R_\lambda,D_{(i+j)a}R_\lambda\rangle
            =\int e^{-(i+j)a r} w(r)dr,\\
      B_i&=\lim_{\lambda\downarrow0}
           S_\lambda^{-1}\langle R_\lambda,D_{ia}R_z\rangle
            =\int (e^{-a r})^i b(r)dr .
  \end{aligned}
$$
末行的 $i$ 始终是正整数编号，指数实。两式由[内部初值 (2)](../rotation/initial.md#假设和结论)先在有限长度带取极限，再用同稿的多项式累计上盖和指数窗舍尾。$D_q$ 只用横频至少 $q$ 的余弦压缩。因此 (1) 左端等于
$$
            \boxed{\qquad
              \lim_{n\to\infty} B_{[n]}^* A_{[n]}^{-1} B_{[n]}
                       \quad\text{且有限段单调递增}.
                     \qquad}                                       \tag{4}
$$
这里 $[n]$ 取从一到 $n$ 的首段。$A_{[n]}$ 正定，因为 $w>0$ 几乎处处。各段给到 $\{e^{-a r},\ldots,e^{-na r}\}$ 的投影平方。若 $v\in L^2(w\,dr)$ 垂直于它们的并，则有限测度 $e^{-a r}\bar v w\,dr$ 在 $e^{-a r}$ 下的像于闭单位区间上各非负整数矩都为零，故 $v=0$。这就给出全部投影。式 (4) 没有要求任何有限矩阵已经饱和。

## 只取离散实横频的一阶系数

再用 07 [正虚度比 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/sector.md)及其候选输入。写 $P_q(r)=(1+qr)e^{-qr}$，$q_k=k a,\ k=1,2,\ldots$。采用 07 的未乘 $d$ 的极点系数 $a_X(d)$，下式 $a$ 单独使用时仍为固定格距。则
$$
     \boxed{\begin{aligned}
          \int P_{q_k}(r) b(r)dr
             &=q_k^{-2} a_{X^{[q_k]}}(z/q_k^2),\\
          \int P_{q_k}(r) w(r)dr
             &=\lim_{\lambda\downarrow0}
                   \frac{a_{X^{[q_k]}}(\lambda/q_k^2)}
                                     {q_k^2 S_\lambda} .
     \end{aligned}}                                                 \tag{5}
$$
可选 $a\ge\sqrt z$，只取 $0<d\le1$ 的一阶系数。两行就是[内部系数 (1)](../rotation/coefficient.md#正参数的配对)在 $s=\sqrt z,\sqrt\lambda$ 的读法。第二行可以固定任一 $\lambda$ 列趋零，没有让 07 的余项在该列上一致。第一行对每个固定 $q_k,z>0$，先用[一阶反演稿的软腿求和](line.md#和实极点对接)，得到配 $U_s/S_s$ 时的低质量极限。由[磁压缩 (2)](compress.md#只以剪切和二点测试)和内部初值 (2) 强收敛，该极限恰为 $\langle C,P_{q_k}(\Lambda)U_z\rangle$。第二行在已经完成第一行以后将 $z$ 换成 $\lambda$，除 $S_\lambda$ 再用一次内部初值 (2)。固定横频时指数尾覆盖全部上盖。事实上在 $q>0$ 紧段上该行误差是 $O(\lambda^{\eta/2})$，将内部初值 (2) 用于 $[0,1]$ 及 $[2^j,2^{j+1}]$，按 $e^{-c2^j}$ 乘固定多项式求和即可。

两行各自恢复相应的全部 $e^{-k a r}$ 矩，不需再读取其它横频。说明一种直接逼近。设 $x=e^{-a r}$，则 $P_{q_k}=(1-x\log x\,\partial_x)x^k$。对固定 $n\ge1$，
$$
        x^n=\int_1^\infty P_{n a v}(r)\,\frac{dv}{v^2}.
$$
先截到 $v\le T$，余项至多 $P_{na}(r)/T$。在闭单位区间上 $H_T(x)=\int_1^T x^{nv}dv/v^2$ 有连续一阶导数，且在零端取零。以多项式按一致范数逼近其导数到 $\epsilon$，由零端作原函数得无常数项多项式 $Q$。于是
$$
     |(1-x\log x\,\partial_x)(H_T-Q)|
                           \le \epsilon x(1+|\log x|)
                           =\epsilon P_a(r).
$$
两份误差对 $w\,dr$ 及 $|b|\,dr$ 都可积，后者也可用 Cauchy。因此 (4) 的全部数据由 (5) 确定。连续的 $v$ 只用于构造已知标量多项式，没有将连续横频测量当成离散输入。

## 只用最低虚度的变分矩阵

若只检查整场固定，也可省去 (5) 第一行。由次行恢复 $m_k=\int e^{-ka r}w(r)dr$。固定任意 $z>0$，令
$$
         T^{(n)}_{ij}=(ij\,a^2+z)m_{i+j}\qquad(1\le i,j\le n).
$$
各 $T^{(n)}$ 正定，且
$$
     \boxed{\qquad
      \lim_{n\to\infty}{\bf1}^{\mathsf T}(T^{(n)})^{-1}{\bf1}
                      =D_w(\sqrt z)^{-1}\le S_z.
         \qquad}                                                    \tag{6}
$$
$\bf1$ 为全一列。有限量单调递增。在任意一个 $z$ 取等就给整场固定，固定点也取等。此式直接来自 t16y 的变分和[选场判据](../../20261211-scale-rigidity/lacunary/saturation.md)，不依赖本页由 (2) 到 (3) 的过零论证。两种测量的区别是 (4) 用普通范数和多一列正虚度读数，(6) 用一阶型而不读 $b$。

具体地，矩阵为 $x,x^2,\ldots,x^n$ 在 $\int(|g'|^2+z|g|^2)w$ 的 Gram 矩阵，$g'$ 仍按真长度求导。这些函数在长度零端取一，故左侧为该点求值泛函在其张成上的范数平方极限。由 t16y [完备径向变分](../../20261211-scale-rigidity/lacunary/density.md#完备的径向变分)，只需逼近光滑紧支且近零常数的长度窗。换成 $x$ 后是闭单位区间上 $C^1$ 函数，在 $x=0$ 附近为零。再用上一节的导数多项式逼近，函数误差和按长度求导的误差分别至多 $\epsilon x,\ a\epsilon x$，故图稠密。全图求值的平方范数恰为左等号右边。磁端下界给余下不等式。这里没有假定两种有限矩阵的收敛速度，也未推出所有切线都无严格差。
