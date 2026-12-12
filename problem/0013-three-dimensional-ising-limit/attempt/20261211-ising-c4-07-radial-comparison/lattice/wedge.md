# 只用一双楔的半圈范数排除零平移重数

ising-07，Lacia。与[菱形有限维 (1)–(8)](finite.md)的前提有所不同。仍取任一实际切线 $Y$ 的真空表示和零平移重数 $\mathcal K_0$，但只用[实时间网](../../20261211-ising-kac-fold/modular/energy.md)与[楔半圈 (1)–(2)](../../20261211-ising-kac-fold/modular/wedge.md)的候选输入。此法需要总点向量的 Lorentz 协变与楔半圈**范数**比较，无需交回任一有界菱形，甚至无需所有外侧乘积之间的换槽。

## 假设

时空坐标 $x=(t,x_1,y)$，$W_\pm=\{\pm x_1>|t|\}$。以 $\Lambda_s$ 表第一轴推进，正号使 $\Lambda_{i\theta}x$ 在 $x\in W_+$、$0<\theta<\pi$ 时虚部严格未来类时。令 $j(t,x_1,y)=(-t,-x_1,y)$。物理一侧取 $U_Y(\Lambda_s)=e^{isK_Y}$，右楔半圈为 $e^{-\pi K_Y}$。平移为 $e^{iP\cdot x}$，$P$ 有前向谱。

在 $\mathcal H_Y\otimes\mathcal K_0$ 上，平移只作用第一因子，连通 Lorentz 变换为 $U_Y(\Lambda)\otimes R(\Lambda)$，第二因子只假定是酉群作用。取有限个相容点向量 $Z_a$，按[有限维稿 (1)](finite.md)的第一行有某个多项式上盖。令 $Z_a(f)=(\widehat f(P)\otimes1)Z_a$。该族在连通 Lorentz 群下按有限维连续表示协变。在一组分量上要求对上述**一根**推进有
$$
       (U_Y(\Lambda_s)\otimes R(\Lambda_s)) Z_a(f)
              = e^{\lambda_a s} Z_a(f\circ\Lambda_{-s}),
                  \qquad \lambda_a\in\mathbb R .                    \tag{1}
$$
标量取 $\lambda_a=0$，实张量可用两根零轴与横轴取分量。只需 $\mathcal K_0$ 中该族所有涂抹向量的最小共同重数支撑 $\mathcal K_1$。这是所有 $(\langle u|\otimes1)Z_a(f)$ 的闭线性张成。由全群协变它约化 $R$，且 $R|_{\mathcal K_1}$ 强连续。确实对每个张成向量，$R$ 的作用只是把 $u$ 同时经 $U_Y$ 搬运，再对测试换元并作有限维分量变换。多项式上盖给测试的连续性。以下在此支撑内令 $R(\Lambda_s)=e^{isK}$。

取任一实窗 $f\in C_c^\infty(W_+)$，要求在 $y$ 上偶，记 $f^-(x)=f(-x)\in C_c^\infty(W_-)$。假设
$$
 \boxed{\quad
 \begin{aligned}
   \sum_a \|(e^{-\pi K_Y}\otimes1)Z_a(f)\|^2
        &\le \sum_a \|Z_a(f)\|^2,\\
   \sum_a \|(e^{ \pi K_Y}\otimes1)Z_a(f^-)\|^2
        &\le \sum_a \|Z_a(f^-)\|^2 .
 \end{aligned}
 \quad}                                                             \tag{2}
$$
可只对一列收缩到零的实检验要求 (2)，例如取一枚这样的积分一窗不断缩小。也可只要求两行相加后的不等式。若 (2) 成立，则
$$
       \boxed{\quad R(\Lambda_s)|_{\mathcal K_1}=1
                         \text{ 对全部 }s\in\mathbb R .
                   \quad}                                         \tag{3}
$$
由全群协变，整个连通 Lorentz 群均在 $\mathcal K_1$ 上平凡。故在[有限维稿 (8)](finite.md)的逐项 Lorentz 实现及对原真空副本弱零的条件下，$Z_a=0$。这里不预设 $\mathcal K_1$ 有限维。

## 半圈范数的来源

若对实 $f$ 和 $\mathcal K_1$ 的一组复正交基，每个切片都在 $V_Y(W_+)$，则 (2) 首行等号成立。每一片均为 $J_Y e^{-\pi K_Y}$ 的不动向量，$J_Y$ 反酉。平方求和后由闭图即得。第二行可用另一组正交基。在更一般的情形，允许切片按相同范数送到伴随切片。具体若 $S_+=J_Y e^{-\pi K_Y}$，$\eta\mapsto \eta^\sharp$ 是重数上的反酉，存在分量的置换 $a\mapsto a^\sharp$ 使
$$
       S_+(1\otimes\langle\eta|)Z_a(f)
                    =(1\otimes\langle\eta^\sharp|)Z_{a^\sharp}(f),
$$
则仍有首行等号。右端可乘模一系数。只要有一组基及其对应另一组基的等式即可。取 $S_-=J_Y e^{\pi K_Y}$ 处理左楔。若完整投影点型已经与对楔所有有界元满足[极端配对 (6)](finite.md)，则 Tomita 对偶给这份换槽。若已知全部切片在小菱形实空间内，也可直接使用包含关系。

**不能**仅由联合表示在某个总推进下的 Tomita 式推断 (2)。后者只让第一因子推进。总推进的半圈等式将从 (1) 自动得出，所需的额外条件恰是第一因子两侧半圈的上盖。

## 总推进的上下边界

把 $K_Y,K$ 在张量积上的作用沿用原记号，令 $G=K_Y+K$。由两群强交换可用联合谱演算。对上述实 $f$，有
$$
       e^{-\pi G}Z_a(f)=e^{ i\pi\lambda_a} Z_a(f^-),\qquad
       e^{ \pi G}Z_a(f^-)=e^{-i\pi\lambda_a} Z_a(f).                \tag{4}
$$
证明第一式。右端的条带函数为
$$
      e^{\lambda_a z}
           \int f(x) e^{iP\cdot\Lambda_z x}\,dx\ Z_a ,
                         \qquad 0\le\Im z\le\pi .
$$
在每段有界实部范围内，对闭条带一致有任意负能量幂的谱乘子上盖。确实相位指数模至多一，而 $\Lambda_z^\top$ 含度规符号的矩阵在该段有一致有界逆，故至少一个 $x$ 分量的相位导数模不小于 $c|p|$。沿该分量分部任意次即可，不需除以光锥距离。由点向量的多项式上盖，条带向量在闭条带连续且内部全纯。实轴值由 (1) 为 $e^{isG}Z_a(f)$。投到 $G$ 的任一有界谱带，解析唯一性给上边界为相应的半圈。由 $\Lambda_{i\pi}=j$ 及横向偶性，$f\circ j=f^-$。穷尽谱带得到第一式及定义域。第二式可取逆，或沿下条带直接证明。

另一方面，对 $K$ 的任一有界 Borel 函数 $h$，
$$
         \|h(K)Z_a(f)\|=\|h(K)Z_a(f^-)\|.                           \tag{5}
$$
两窗的 Fourier 值逐点共轭，且 $K$ 与 $P$ 强交换。用 $|h|$ 的截断也可将 (5) 用到非负扩展谱积分。无须假定 $R$ 对普通真空的楔反射相容。

## 迫使推进平凡

在 (4) 上先把 $K$ 截到紧带。由 $K_Y=G-K$、$\lambda_a$ 实及 (5)，解除该截断后有
$$
 \begin{aligned}
   \|e^{-\pi K_Y}Z_a(f)\|^2&=\|e^{ \pi K}Z_a(f)\|^2,\\
   \|e^{ \pi K_Y}Z_a(f^-)\|^2&=\|e^{-\pi K}Z_a(f)\|^2 .
 \end{aligned}
$$
可作扩展非负等式。代入 (2) 得
$$
        \boxed{\qquad
       \sum_a\langle Z_a(f),(\cosh(2\pi K)-1)Z_a(f)\rangle=0 .
                \qquad}                                            \tag{6}
$$
这里按二次型读。故 $K Z_a(f)=0$。让 $f$ 沿实积分一窗收缩到零，在每个固定能带 Fourier 乘子一致趋一，故该带上的 $Z_a$ 均落在 $\ker K$。再用全部平移涂抹及重数支撑定义得 (3)。

最后，连通 Lorentz 群的表示若消去一整根非平凡推进，必消去它的所有共轭。具体在 $\mathrm{PSL}_2(\mathbb R)$ 模型中，一根对角推进将两根单位上、下三角子群的非零参数分别乘 $e^{s},e^{-s}$。对角推进在表示中平凡，故每个参数的像均等于其二倍参数的像，后者又是前者的平方，遂均为一。这两根子群生成全群。连通有限覆盖也可同样使用其提升。证毕。

若 (2) 只知两行总超额至多 $\epsilon$，则 (6) 左端至多 $\epsilon/2$。这是直接的定量版本，未据此假设存在所需的上盖。

## 单楔定义域已足够

现在完全去掉 (2)，包括两侧的范数比较及伴随槽。其余数据保留。只假设有一列如上的收缩窗 $f$，每枚满足
$$
       \boxed{\quad
          (1\otimes\langle\eta|)Z_a(f)
                      \in\operatorname{Dom} e^{-\pi K_Y}
                \qquad(\eta\in\mathcal K_1,\ \text{每个 }a).
             \quad}                                                \tag{7}
$$
则仍有 (3) 以及重数消去的结论。这里的定义域正是
$V_Y(W_+)+iV_Y(W_+)$，**不取闭包**。只对稠密重数方向成立的 (7) 不能直接使用下一步闭图。

**把定义域转给重数。** 固定 $a,f$。由 (7)，反线性映射
$$
          \eta\longmapsto e^{-\pi K_Y}
                            (1\otimes\langle\eta|)Z_a(f)
$$
处处有定义且闭，故有界，常数可依赖 $a,f$。若 $\eta$ 在 $K$ 的紧带，由 (4)，此值等于
$$
           e^{i\pi\lambda_a}
                   (1\otimes\langle e^{\pi K}\eta|)Z_a(f^-).
$$
与任意 $u\in\mathcal H_Y$ 配对，紧带并为 $e^{\pi K}$ 的图核，故
$$
               (\langle u|\otimes1)Z_a(f^-)
                          \in\operatorname{Dom}e^{\pi K}.
$$
对任意固定 $L$，选收缩列中一枚窗使 $\widehat{f^-}$ 在物理能带 $D_Y\le L$ 内模至少 $1/2$，将其倒数的伴随作用到 $u$。因此
$$
      \boxed{\quad
        (\langle u|\otimes1)Z_a
                \in\operatorname{Dom}e^{\pi K}
                     \qquad(u=E_Lu,\ L<\infty).
           \quad}                                                  \tag{8}
$$
这里点向量只在 $u$ 所在的有限带上配对，没有把不一致的闭图常数随 $L$ 送极限。

**取角本征向量。** 每个物理能量带在空间旋转下不变。对固定 $L$，(8) 中所有向量的线性包在重数的旋转作用下不变，且容许取任意单一角 Fourier 投影。事实上对旋转 $r_\theta$，
$$
 R(r_\theta)(\langle u|\otimes1) Z_a
           =\sum_b C_{ba}(\theta)
                          (\langle U_Y(r_\theta)u|\otimes1)Z_b ,
$$
其中 $C(\theta)$ 为给定分量变换。乘角字符后积分，将标量共轭移至 $u$ 槽，每一项仍由同一能带的一个向量给出。故投影后直接用 (8)，不需先验证 $e^{\pi K}$ 与转动交换。所有能带的收缩线性张成在 $\mathcal K_1$ 稠密，因可先将任意涂抹向量截到有限带。由圆群分解，$\mathcal K_1$ 中有一族线性包稠密的角本征向量 $w$ 满足 (8) 的定义域条件。

**半圈翻转角权。** 设 $J$ 为重数上的空间旋转生成元，$Jw=mw$。令 $U(s)=e^{isK}$。对实 $s$ 及 Lorentz 光滑测试向量 $v$，由 Lie 代数变换有
$$
        m\langle v,U(s)w\rangle
          =\cosh s\,\langle Jv,U(s)w\rangle
              +\sinh s\,\langle L'v,U(s)w\rangle ,                 \tag{9}
$$
$L'$ 为另一方向的推进生成元，符号按 $\operatorname{Ad}(\Lambda_s)$ 选定。这里只需对 $v$ 微分。具体将 $J$ 从 $w$ 的槽移到 $U(-s)v$，再共轭回来，旋转矩阵与第一轴推进的共轭给出这两个系数。光滑向量是 $J$ 的图核，可先将任意向量经光滑群卷积逼近，再取紧旋转群的单角投影，保光滑且在每个角空间内稠密，最后用有限角和逼近图域。

因 $w\in\operatorname{Dom}e^{\pi K}$，(9) 两端作为 $s$ 的函数可在 $-\pi<\Im s<0$ 全纯延拓，连续到两边界。实边界的恒等式由解析唯一性传到 $-i\pi$。于是
$$
           m\langle v,e^{\pi K}w\rangle
                          =-\langle Jv,e^{\pi K}w\rangle
                  \qquad(v\text{ 为光滑向量}).
$$
故 $e^{\pi K}w$ 的角权为 $-m$。若 $w\ne0$，则 $\langle w,e^{\pi K}w\rangle>0$，不同角权正交迫使 $m=0$。此时 $w,e^{\pi K}w$ 均在空间旋转下不变，绕 $\pi$ 转动将 $K$ 变为 $-K$，故 $e^{-\pi K}w=e^{\pi K}w$，即 $Kw=0$。这证明 (3)。实际上由稠密角本征族的角权均为零，全部空间转动也已平凡。

本证只需 (7) 的一个方向和全部重数切片。若点族为纯标量，分量变换恒为一。对一般实 Lorentz 张量，先在 (1) 的零轴分量上用闭图，取角投影时仍须保留全体分量。

## 单侧四分之一圈已足够

在 (7) 中把 $e^{-\pi K_Y}$ 换成 $e^{-\pi K_Y/2}$ 即可，结论相同。这里需要的 $-\pi/2$ 正是将一根空间转动的无穷小作用变为纯虚推进的角度。取 $\theta=\pi/2$，由 (4) 的同一条带，得到
$$
    e^{-\theta G} Z_a(f)
           =e^{i\theta\lambda_a} h_f(P) Z_a,\qquad
       h_f(p)=\int f(x)e^{ip\cdot\Lambda_{i\theta}x}\,dx .
$$
取 (7) 所用的收缩窗为固定积分一实窗 $f_0$ 的缩放，或只要求 $h_f(p)$ 在每个紧能带上一致趋一。固定实窗缩放时这由被积指数直接可见。不需横向偶。对 $h_f$ 用 (7)–(8) 的闭图、移槽及有限带可逆步骤，就得到
$$
                 (\langle u|\otimes1)Z_a
                         \in\operatorname{Dom}e^{\pi K/2}
                                  \qquad(u=E_Lu).                   \tag{10}
$$
注意右端已用虚角波 $h_f$，不能直接把 (4) 中的 $f^-$ 当作中线波。

照旧取线性包稠密的角本征向量 $w$。在 (9) 中续到 $s=-i\pi/2$，置 $v_0=e^{\pi K/2}w$，得到
$$
             m\langle v,v_0\rangle
                          =-i\langle L'v,v_0\rangle .
$$
光滑向量亦为 $L'$ 的图核。可先取该一参数群的紧支光滑卷积逼近任一图向量，再将每次被卷积的向量用全群光滑向量作普通范数逼近，导数移到固定卷积核上即可。故 $v_0$ 在 $L'$ 域且 $L'v_0=im v_0$。自伴性给 $m=0$ 或 $v_0=0$。总之 $L'v_0=0$。

一根推进的不变向量在整个连通 Lorentz 群下不变。确实在对角推进 $a_t$ 的标架中，对任一上三角零旋转 $n$，有 $a_{-t}n a_t\to1$ 当 $t\to+\infty$。所以
$$
         \|(R(n)-1)v_0\|=\|(R(a_{-t}n a_t)-1)v_0\|\to0 .
$$
对下三角取 $t\to-\infty$。这两根子群生成全群。此处用的是前文已得的 $R|_{\mathcal K_1}$ 强连续。于是 $Kv_0=0$，由谱演算 $w=e^{-\pi K/2}v_0=v_0$ 也不变。稠密性给结论。只在某个更窄的开条带上有全纯性，若没有到 $\pi/2$ 处的定义域，不能直接使用此证明。
