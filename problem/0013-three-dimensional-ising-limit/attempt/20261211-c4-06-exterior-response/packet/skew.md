# 单符号的能量余项只能作用于连续位置的重数空间

Lacia，ising-06。给定一枚实际切线 $X$，采用[质量分辨 (1)–(6)](../scalar/mass.md)及其前提，特别是[内部型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)。末两节另用[单切线等距 (1)–(3)](../limit/fiber.md)与[换轴误差 (1)](../light/energy.md)。这是候选推导。没有假设切线伸缩不变。

## 结论

用位置算子族 $G(f)=\mu_X(f)$ 的联合谱表示，谱点记为 $\omega$，谱点上的概率记为 $\rho_\omega$，把重数放入 $\mathcal K_\omega$。可取 $\omega$ 就是概率测度本身。写
$$
 \begin{gathered}
     \mathcal P=\int^\oplus
           \mathcal K_\omega\,d\pi(\omega)\rho_\omega(dx),\qquad
     \iota u(\omega,x)=u(\omega),\quad P F=xF,\\
     L_v=\iota^* e^{ivP},\quad D_v=(1+M^2/v^2)^{1/2},
       \qquad w=w(\omega,x)=\rho_\omega\{x\},\quad
           \tau=\sqrt{1/w-1}.
 \end{gathered}
$$
约定 $w=0$ 时 $\tau=\infty$。用 $\mathfrak c$ 表保持 $M$ 和实剖面的楔实结构，也记其在 $\mathcal P$ 上的纤维延拓。给任意序列 $R\to+\infty$，在以 $R$ 为中心、宽 $R^{1/4}$ 的光滑概率窗中平均，记 $\operatorname{av}_R$，窗形固定。取一次子列，存在可测的**自伴压缩**
$$
      \boxed{\quad
        B=\int^\oplus B(\omega,x)\,d\pi(\omega)\rho_\omega(dx),
        \qquad \mathfrak c B\mathfrak c=-B,\qquad
          B=\mathbf1_{\{w=0\}} B .
        \quad}                                                       \tag{1}
$$
在实基下每个矩阵是纯虚反对称的。对 $\epsilon=\pm1$，$F,H$ 是有限个 $e^{isP}\iota u$ 的线性组合，$u\in\operatorname{Dom} M$，$\psi\in C([0,\infty])$，有
$$
   \boxed{\quad
       \lim\operatorname{av}_R
          \langle D_v L_{\epsilon v}F,\psi(M/v) D_v L_{\epsilon v}H\rangle
        =\langle F,(\psi(\tau)+\epsilon\psi(\infty)B)H\rangle .
      \quad}                                                         \tag{2}
$$
同一 $B$ 可对所有测试共用。这里没有声称它与子列无关。

在 $g,k\in C_c^\infty(\mathbb R^\times)$ 可取复值时，令
$$
    B_g=g''(-P)\iota Z+
                \int\widehat g(q) q^2 e^{-iqP}\iota v_q\,dq,\qquad
    E_r(g)=r^2 G(g) Z_r .
$$
约定 $g(x)=\int\widehat g(q)e^{iqx}dq$。则**无需保留平均**，在上述同一子列有
$$
  \boxed{\quad
    \lim\langle D_R E_{\epsilon R}(g),\psi(M/R)D_R E_{\epsilon R}(k)\rangle
           =\langle B_g,(\psi(\tau)+\epsilon\psi(\infty)B)B_k\rangle .
   \quad}                                                            \tag{3}
$$
右侧第一项在 $\psi=1$ 时是 $\int\overline{g'}k'\,dT_X$。若联合谱在连续位置部分是单重的，或 $B_g,B_k$ 在该处落入同一逐点实直线的复化，则余项为零。前一条件若成立，(3) 给全序列结果。

## 提取余项

对这些有限和，[等距稿 (2)](../light/isometry.md#先证一般能量平均)与[短窗论证](../limit/fiber.md#消去动量平均)给出
$$
     \lim\frac12\sum_{\epsilon=\pm1}
          \operatorname{av}_R\|D_v L_{\epsilon v}F\|^2=\|F\|^2.
$$
故可在可数稠密族上抽取正号的极限，得到 $0\le I+B\le2I$。负号给 $I-B$。可数族存在是因 $\mathcal K$ 可分、$\operatorname{Dom}M$ 稠密、位置指数的有理频率生成 Borel 代数。对任意有限和用两符号均值控制逼近误差的上极限，就得到原子列上所有有限和的极限。$\mathfrak c$ 交换两符号，给出 (1) 的实结构。对紧支连续 $\psi$ 由[普通质量公式 (1)](../scalar/mass.md)作用于 $(1+t^2)\psi(t)$，右端恰为 $\psi(\tau)$，因 $w(1+\tau^2)=1$ 在 $w>0$ 上成立。一般 $\psi$ 减去无穷远值再一致逼近，得 (2)。对从下趋于 $\mathbf1_{[0,\infty)}$ 的紧支连续截断，由两号正性有
$$
                -\mathbf1_{\{w=0\}}\le B\le\mathbf1_{\{w=0\}} .
$$
这也消去与原子子空间的非对角块。

## 两类乘子的对易

第一类为 $e^{isP}$。同时作用在两槽把 $\epsilon v$ 换成 $\epsilon v+s$。窗口平移的全变差代价是 $O_s(R^{-1/4})$，$D_v$ 的平方权相对误差是 $O_s(R^{-1})$。每个固定有限和的未平均图范数在 $v\ge1$ 上有界，由[能量乘法上盖](../light/isometry.md#先证一般能量平均)可见。故 $B$ 对易于位置。

第二类为 $T=G(f)$ 在 $\mathcal P$ 上的提升，$f$ 实光滑有界且各阶导数有界。它与 $L_{\epsilon v}$ 交织并保持选定的有限和类。设 $y=L_{\epsilon v}F$。由内部型的判别式，
$$
   |\,\langle y,i[M^2,T]y\rangle\,|
              \le2\|My\|\|f'\|_\infty\|y\|=O_{F,f}(v).
$$
因此 $D_v^2$ 与 $T$ 的交换子在两槽间趋零，混合型由极化给出。取极限得 $[B,T]=0$。这些 $T$ 与前一类位置函数生成全部 $(\omega,x)$ 的乘法代数，证得分解 (1)。

## 用于两光线波

式 (2) 对 $B_g$ 有效。固定 $g$，按[单切线稿](../limit/fiber.md#单纤维能量)和[调和波近似](../light/isometry.md#作用于奇异的-b_g)先把至多三项 $h(P)\iota Z_j$ 的 $Z_j$ 用其图近似取代，$j=0,\pm1$。所得误差同时在 $\mathcal P$ 中和 $D_v L_{\pm v}$ 后一致趋零。其余积分按图上盖及 Fourier 迅降作有界动量截断。对普通输入的连续叠加，既可先在两份参数上用支配收敛，也可利用两号平均近似。具体对连续叠加减任意有限和，仍有两符号平均等于膨胀范数平方的极限，因对每对动量双重交换子的有界误差可积。故 $\mathcal P$ 中有限和逼近足够，不需要位置指数关于动量在算子范数下连续。

[换轴误差](../light/energy.md)对两符号均成立，负号由实结构及复线性得到。$\mathscr R(\epsilon v)$ 在两槽间消去，故以 $E_{\epsilon v}(g)$ 代 $L_{\epsilon v}B_g$ 并对另一槽作相同替换，得到 (3) 的平均版。由[调和能量差 (2)–(3)](../light/energy.md#调和能量的差)，在 $|v-R|\le R^{1/4}$ 有
$$
    \|D_R(E_{\epsilon v}(g)-E_{\epsilon R}(g))\|
                        \le C_g |v-R|R^{-1/2}.
$$
而 $D_v/D_R$ 一致趋一，$\psi(M/v)-\psi(M/R)$ 的算子范数趋零，由紧化后的一致连续性即得。故可去掉平均。

## 固定第二动量后再送大

设 $g_p(x)=e^{ipx}g(x)$，使用[图换轴](graph.md)的 $V_{p,r}=M E_r(g_p)/(pr)$。对 $|p|\ge2$，
$$
 \boxed{\quad
   \lim_{R\to\infty}\|V_{p,\epsilon R}(g)\|^2
      =T_X(|g|^2)+\epsilon p^2
         \langle g(-P)\iota Z_p,B g(-P)\iota Z_p\rangle
                          +O_g(|p|^{-1/2}).
   \quad}                                                            \tag{4}
$$
$R$ 沿选定子列。取 (3) 的 $\psi(t)=t^2/(1+t^2)$，除以 $p^2$ 即得左边。实主项先取 $\psi=1$，由等距式给 $T_X(|g|^2)+O_g(1/|p|)$。扣掉的 $1/(1+t^2)$ 项为 $O_g(p^{-2})$，因为由[图上盖](graph.md)有 $\sup_{|p|,R\ge2}\|E_{\epsilon R}(g_p)\|\le C_g$。

余项使用
$$
    \|B_{g_p}+p^2 e^{-ipP}g(-P)\iota Z_p\|_{\mathcal P}
                                      \le C_g |p|^{1/2}.             \tag{5}
$$
确实，在 $q=p+s$ 用 $q^2Z_q$ 的二阶 Taylor 多项式。先分出 $q^2 Z$，其 Taylor 展开精确，积分后各项均含支在离零紧集的 $g^{(j)}(-P)$。对 $q^2 v_q$ 在 $|s|\le|p|/2$ 的三阶导数普通范数至多 $C |p|^{-1/2}$，由两条有理系数和 $D_X([0,L])\le CL$ 直接积分。外部用 $\|v_q\|\le C|q|^{1/2}$ 与迅降。对 Taylor 的一阶和二阶项，利用 $G(\mathbf1_K)\le C_K\Lambda^2$ 及[单纤维导数界](../limit/rate.md#三阶差商)可得 $C_g |p|^{3/2-j}$，$j=1,2$。这给出 (5)。零阶项范数由一次位置尾上盖为 $O_g(|p|)$。在配对内去掉指数用 (1) 的位置对易性，得 (4)。

**界限。** (4) 中 $B$ 不依赖 $p$，只由第一次送大的列选择。这里仍可能有连续谱重数上的反对称矩阵。没有证明两个动量同时变化时的单符号能量极限，亦未据此推出 C。
