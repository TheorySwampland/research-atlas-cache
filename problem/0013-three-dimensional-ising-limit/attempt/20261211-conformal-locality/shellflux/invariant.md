# 以转移平方定义相反横调制

采用[相反调制 (1)–(9)](../light/beat.md)、[倾楔 (1)–(4)](../light/tilted.md)、t16x 的[有侧实核 (1)–(6)](../../20261211-ising-kac-fold/mirror/real.md)、[磁点共轭 (1)–(5)](point.md)、[负光向转移 (5)–(8)](../marginal/negative.md)及其候选输入。任取实际切线。以下构造允许纵向点测试为零阶。两种**不同符号**的比较需另作高类空转移估计。

## 定义与结论

记物理动量为 $a,b,-k$，能量权 $E=1+a+b$。以下 $(\alpha,\gamma,k)$ 在磁场的乘子内表示转移动量，相位 $e^{i(\alpha u+\gamma v-ky)}$。取
$$
   \delta_+=\beta-1/2,\qquad
   1\le K\le c R,\quad R\ge2,\qquad 0<c<c_1<c_2 .
$$
令 $\chi\in C_c^\infty((c_2^2,\infty);\mathbb R)$，$\omega$ 为实偶光滑函数，支在 $(-c_2,c_2)$，在 $[-c_1,c_1]$ 为一。取
$$
    F(z)=\int\frac{\chi(d)}{d+z}\,dd,\qquad
    m_R^\sigma(\alpha,\gamma,k)=
          \omega(k/R)\,
          F\!\left(\frac{2(\alpha+i\sigma0)(\gamma-i\sigma0)-k^2}{R^2}\right),
                          \qquad\sigma=\pm1 .
$$
令 $T_R^\sigma(f,h)$ 为将 $m_R^\sigma$ 乘在磁窗 $f(y)h(v)$ 的 Fourier 变换上的型。$f$ 光滑紧支，取 $h=\partial_v^n\delta_0$，整数 $n\ge0$。沿用 $H_g=bG_g$。设
$$
 \begin{split}
    B_{R,K}^\sigma(f)
       &=-\frac{R^2}{K^2}\left(
          i[H_{\exp(iK\,\cdot\,)},T_R^\sigma(e^{-iK\,\cdot\,}f,h)]
                        +T_R^\sigma(f,h')\right),\\
    A_{R,K}^\sigma(f)
       &=\tfrac12\left(B_{R,K}^\sigma(f)+B_{R,-K}^\sigma(f)\right).
 \end{split}                                                         \tag{1}
$$
横频在两处都按转移平方处理，不用平移 $F$ 的参数。实 $f$ 给 Hermitian 型。按[倾楔稿](../light/tilted.md)先将纵窗平移至 $v=-s y$ 再共轭回原点，记所得型为 $A_{R,K,s}^\sigma(f)$，其中 $s=0$ 省略。$j_R=J_X[F(N^2/R^2)]$ 为磁质量波，$\mu$ 为内部位置概率。

* 对每个固定 $n$，有
$$
    \boxed{\quad
     A_{R,K}^\sigma(f)\Omega
       = ib(-ib)^n f(Y)\,\frac{R^2}{K^2}
                        (1-\mu(\cos Kx))j_R +O_N(R^{-N})
              \quad\text{于 }\mathcal E_{-n-2},\quad N\ge1 .
    \quad}                                                          \tag{2}
$$
$\mathcal E_t$ 按 $E^t$ 定图，负指标取反对偶。两符号在真空上严格相同。
* [倾楔稿的有侧交换 (2)](../light/tilted.md#结论)保持。对 $D$ 在该稿所述位置的紧局域平移光滑有界算子或光滑紧支时空磁窗，$[A_{R,K,s}^\sigma(f),D]=0$ 为光滑槽型。
* 设 $P=P_{A,B}=\mathbf1_{\{a\le A,\ b\le B\}}$，$A,B\ge1$。当 $|s|B\le(c_1-c)R/4$ 时，对每个 $N\ge1$ 有某个有限 $m$，
$$
      \boxed{\quad
      \|P(A_{R,K,s}^\sigma(f)-A_{R,K}^\sigma(f))P\|
             \le C_N(1+A+B)^m R^{-N}.
         \quad}                                                      \tag{3}
$$
这里 $m$ 可与 $N$ 无关，所需的 $f$ 半范数阶数允许依赖 $N$。因此当 $A,B$ 按 $R$ 的固定幂增长时仍有任意逆幂。$K$ 可以一直减到一。
* 对任意 $\eta>0$，$1\le A\le R^2$，若 $n\ge1$ 或 $A B\le c_*K^2$，其中 $c_*>0$ 为足够小的绝对常数，则
$$
  \boxed{\quad
     \|P A_{R,K}^\sigma(f)P\|
       \le C_\eta (1+B)^m
               \frac{R^{1+\delta_++\eta}}{K^2}(K+\sqrt A).
       \quad}                                                       \tag{4}
$$
特别，取 $K=cR$ 和[倾楔稿 (1)](../light/tilted.md)的矩形，即使 $n=0$，对充分大的 $R$ 仍有 $(1+B)^m R^{\delta_++\eta}$ 上盖。上述各式亦适用于未取偶部的分支，(2) 的 $\mu(\cos Kx)$ 相应换成 $\mu(e^{iKx})$。

## 有侧支撑与横频截断

先取 $|k|<c_2 R$。在 $\sigma\Im\alpha>0,-\sigma\Im\gamma>0$ 内，
$2\alpha\gamma/R^2$ 避开非正实轴。$d-k^2/R^2$ 有共同正下界，所以按实核稿 (1)，逆变换支在 $\sigma u\ge0,-\sigma v\ge0$。横频积分只改变 $y$ 方向的核，不会改变这两个限制。若纵窗先按每个 $y$ 作位移，支撑先取各个平移后半域的并。这里并不要求 $m_R^\sigma$ 的逆变换在横向紧支。实边界满足 $m_R^\sigma(-\alpha,-\gamma,-k)=\overline{m_R^\sigma(\alpha,\gamma,k)}$。

给出型上盖所用的细节。用 $|\alpha|\le A_1,|\gamma|\le B_1$ 上等于一的两份光滑截断延至双倍矩形，$A_1,B_1\ge1$。$m_R^\sigma$ 乘这两份截断的逆 Fourier 一次范数至多
$$
                  C(1+\log(2+A_1 B_1/R^2)).                        \tag{5}
$$
确实取横坐标 $k/R$，再用实核稿中 $\alpha_0$ 各段上的变量 $\alpha/\alpha_0,\gamma\alpha_0/R^2$。在后者的第二个变量 $y_0$ 的大端，各固定阶导数至多 $C/(1+|y_0|)$，因加到 $F$ 变量的横向平移及其导数都一致有界。低段 $|\alpha|\lesssim R^2/B_1$ 取 $\gamma/B_1$，所有固定阶导数统一有界。三变量用二阶 Sobolev 范数控制每段反变换的一次范数，只有对数个段。沿用平移共轭的结论，(5) 中的因子只需乘在原磁型的能带界上。这对带横调制的 $f$ 仍然成立，因调制已经在原磁型的测试内。

以 $b$ 的两槽二幂带展开 $(-i\gamma)^n$，再按[点型 (3)](point.md)取各 $a$ 带的和。对任意 $\beta/2<r\le1/2$，两端各用 $E^r(1+b)^{r+n}$ 即足以读 $T_R^\sigma$。若先移纵坐标至 $-sy$，对每个横点的原磁型用纵向平移共轭再作 $|f|$ 积分即可，费用不变。因此 (1) 和倾转型在固定高阶能量图上有多项式上盖。以上也允许逐点用小的有侧卷积趋于原点窗，逐带为弱收敛，全部带用共同可和上盖。

为读出精确对易，先对实空间核作紧支光滑的近似单位卷积，保持严格的开楔余量。因 $m_R^\sigma$ 在实频率上光滑且任意固定阶导数至多按多项式增长，所得为 Schwartz 时空窗。取实空间大截断后可用普通场的从属性，再按能量图解除。将剖面写成两个实部，按点共轭稿将相应的 $e^{itH_g}$ 用于局部算子 $D$。充分小的 $t$ 下，变换后的算子仍在严格的对楔内，因 $g$ 有界，故上面的实空间定位足用。剖面酉保半阶图及任意固定 $1+b$ 的幂。撤掉近似单位再在原光滑槽上求 $t$ 导数，即得 (1) 的有侧交换。对时空磁窗 $D$ 的极截断、平移光滑化及其去除与[倾楔稿](../light/tilted.md#有界能带与有侧支撑)相同，因两侧的图权相同。

## 真空与同号倾转

在磁真空波上 $2ab-k^2=N^2$，因此两岸的 $F$ 完全相同。$H_{\exp(iK\,\cdot\,)}=b e^{iKY}\mu(e^{iKx})$。在输出横频 $k$ 上，(1) 未取偶部的真空波为
$$
   ib(-ib)^n\widehat f(k)\,\frac{R^2}{K^2}
     \left[\omega(k/R)-\omega((k-K)/R)\mu(e^{iKx})\right]j_R .
$$
这里 $j_R$ 在普通内部范数至多 $C R^{\delta_+}$，由磁质量及 $F$ 在正实轴的衰减得到。两枚 $\omega$ 只在 $|k|\ge(c_1-c)R$ 时可能偏离一，$\widehat f$ 有任意幂尾。用 $E^{-n-2}\le(1+b)^{-n-2}$ 及 $db\,dk/b$ 确认 (2)。

倾转后的磁型中，两个横窗所用的横频相移和 $v=-s y$ 的相位相消。其余的替换为
$$
      \alpha_s=\alpha-sk+s^2\gamma/2,\qquad k_s=k-s\gamma .
$$
故 $2\alpha_s\gamma-k_s^2=2\alpha\gamma-k^2$。只要 $\omega(k_s/R)$ 或 $\omega(k/R)$ 各自非零，其对应一侧在割线处都有 $\alpha_s\gamma<0$ 或 $\alpha\gamma<0$，边值方向只由 $-\sigma\operatorname{sgn}\gamma$ 确定。于是差精确等于将 $\omega(k/R)$ 换成 $\omega(k_s/R)-\omega(k/R)$ 后的同一有理函数边值。

在 $|\gamma|\le B$，$|s|B\le(c_1-c)R/4$ 时，$|k-\kappa_0|\le(c_1-c)R/2$ 上差为零，$\kappa_0=0,\pm K$ 为相应测试中心。可先对原横窗变换乘一个删去稍小邻域的光滑尾截断。逆变换的横向一次范数为任意 $C_N R^{-N}$，只需对 $\widehat f$ 的尾用一阶 Sobolev 界。对未倾转的磁型用 (5) 即可。对倾转的磁型可先回到未倾转标架，尾截断跟随原窗及位置平移。也可在转移矩形内对 $m_R^\sigma(\alpha_s,\gamma,k_s)$ 直接作 (5) 的线性换元，$B_1\asymp B$，$A_1$ 放大至 $C(A+R^2+B R^2)$；在 $|k_s|\le c_2R$ 及所给矩形，这覆盖所需的 $\alpha_s$。线性换元不改反变换一次范数。两槽中若有 $H_g$，$b$ 的限制仍为 $B$，$a$ 可在该槽另按二幂段取和。用点型和 $H_g$ 保半阶图，所付为 $1+A+B+R$ 的固定多项式，与横尾的逆幂次数无关。得到 (3)。

## 一次纵向导数的共同带界

这里证明对于 $n\ge1$、任意 $A,B\ge1$，
$$
    \|P_{A,B}\,\phi(0;f,\partial_v^n\delta_0)\,P_{A,B}\|
       \le C_{n,\eta}(1+B)^m A^{\delta_+/2+\eta}
                          (\|f\|_1+\|f\|_2),\qquad\eta>0 .           \tag{6}
$$
这个上盖不依赖 $f$ 的横调制频率。对 $n>1$ 可先用两端的 $b$ 幂，只证 $n=1$ 即可。

用[负窗稿 (2)](../marginal/negative.md#把转移放到固定矩形)的同类换元，将两端频带改成 $a',b'\le1$。具体新动量为 $a'=a/A,b'=b/B,k'=k/\sqrt{AB}$，令 $r=(AB)^{-1/2}$，磁点倍率为 $g_X(r)\le C r^{-\beta}$，另有纵导数因子 $B$。在单位转移矩形上将 $(\alpha',\gamma')$ 按二幂半径 $\lambda$ 分开。每一段再作有限光滑分割，使
$$
         |\alpha'+\gamma'|\ge c\lambda
            \quad\text{或}\quad |2\alpha'+\gamma'|\ge c\lambda ,
$$
且符号固定。因两种线性函数线性无关，分割可由单位环的一份固定光滑表缩放。必要时交换两端并取伴随，使所有转移降低 $D'=a'+b'$ 或 $2a'+b'$ 至少 $c\lambda$。提走 $\gamma'$ 的 $\lambda$ 因子。再用覆盖所需横转移的固定紧支光滑频窗，此时单点核是一枚时空磁窗 $B_\lambda(0)$，其 Fourier 测试是 $(\alpha'/\lambda,\gamma'/\lambda,k')$ 上的统一紧支光滑函数。$B_\lambda(x)$ 指其横向平移。

在任一固定 $D'$ 能带 $P'$ 上，
$$
    \|P'[B_\lambda(x)^*,B_\lambda(y)]P'\|
                      \le C_N(1+\lambda |x-y|)^{-N}.                \tag{7}
$$
确实实空间核为 $\lambda^2$ 乘在 $(\lambda u',\lambda v',y')$ 上的共同 Schwartz 族。任意固定次时间导数的一次范数有共同上盖。这样的范数即足以控制从固定能带到 Hilbert 空间的磁场作用。低输出用点型，较高输出把时间导数移到转移上，按时间能量分段的逆谱隙求和。对两中心半径 $|x-y|/8$ 的大距离尾，同一组一次范数至多 $C_N(1+\lambda |x-y|)^{-N}$，截下的近段类空，故得 (7)。当 $\lambda |x-y|\lesssim1$ 时直接用共同上盖。$D'$ 与普通能量有固定可比常数，所有用到的中间带保持在固定能量范围，因为转移只在单位盒内且 $D'$ 在递推中只降低。

按[探测器归纳 (3)–(4)](../marginal/negative.md#共同横平移)，递推各级增加 (7) 的行和 $C/\lambda$，至多 $C/\lambda$ 级，所以
$$
           \int\|B_\lambda(x)\xi\|^2dx
                        \le C\lambda^{-2}\|\xi\|^2 .
$$
乘回 $\lambda$ 并用 Cauchy，横窗 $f(rx)$ 的二次范数为 $r^{-1/2}\|f\|_2$。含换元的 $r g_X(r)$ 及纵向 $B$ 因子，故每段只需 $C B r^{1/2-\beta}\|f\|_2$。取 $\lambda\gtrsim r$ 共 $O(1+|\log r|)$ 段。所余原点小圆用光滑窗一次保留，纵导数的转移乘子在这份窗的反变换一次范数是 $O(r)$，直接用点型只需 $C B r^{1-\beta}\|f\|_1$。这证明 (6)。

## 扣掉零阶项

记 $Q\ge1$ 为 $a$ 的较大带上界，两端 $b\le B$。将 $m_R^\sigma$ 换成 $m_R^\sigma-F(0)$，在所需转移上可以取反变换一次范数
$$
           C\min(1,QB/R^2)\big(1+\log(2+QB/R^2)\big).               \tag{8}
$$
当 $QB/R^2$ 足够小，取长宽 $Q,B,C_0\sqrt{QB}$ 的光滑转移盒。$|k|\le C_0\sqrt{QB}$ 由两端前锥而来，盒内横截断恒一，Taylor 式给共同缩放坐标中的固定阶导数都是 $O(QB/R^2)$。其余范围直接用 (5) 及常数项。

在 (1) 中可把两个磁型同时作这一扣除，因常数项按[磁点共轭 (1)](point.md)的导数精确相消。确实 $i[H_g,\phi(0,v,y)]=g(y)\partial_v\phi(0,v,y)$，将导数转到测试后得到负号。对 $\partial_v^n\delta_0$ 可在固定 $b$ 矩形按平移群微分，含 $H_g$ 的槽仍保持该带。

在 $a\le 16 A$ 估扣除后的磁型，用 (8) 和 (6)，费用至多
$$
                C_\eta(1+B)^m A^{\delta_+/2+\eta}
                                         \min(1,A/R^2).
$$
若是调制磁型且 $n=0$，用 $AB\le c_* K^2$，则该带两槽的横转移至多 $K/2$，可按 (3) 的证明在 $\widehat f$ 上仅保留 $|k\mp K|\ge K/2$ 的尾，费用为任意 $C_N K^{-N}$ 乘点型和 (8)，仍满足上述上盖。未调制项因另有一次纵导数总可用 (6)。该段的 $H_{\exp(iK\cdot)}$ 只用 $b$ 上盖。

在 $H_{\exp(iK\cdot)}P$ 所在的那一槽再取 $a\asymp Q\ge16 A$，由[倾楔高带估计](../light/tilted.md#能带估计)其范数至多 $C(1+B)^m(\sqrt A+K)Q^{-1/2}$。磁型对这种分离的两带可改用[任意转移 (7)](../marginal/negative.md#任意转移的不同法向带)，在任一 $n\ge0$ 须付 $C(1+B)^m Q^{\delta_+/2}$。这里对横窗只需二次范数的理由见[质量矩形稿 (4)](box.md#第二枚磁窗的有限输出带)，对纵向点窗可只保留 $|\gamma|\le B$ 的平坦截断，费用对 $B$ 为多项式。再乘 (8)，常数项扣除后的高段和至多
$$
                 C (1+B)^m(\sqrt A+K) R^{\delta_+-1}.
$$
这是将 $Q$ 在 $R^2$ 两侧分别按几何级数求和。低段不超过该上盖再乘 $C_\eta R^\eta$，因为 $A\le R^2$。乘回 $R^2/K^2$ 即得 (4)。

**范围**　(3) 只比较同一符号在不同倾转下的结果。两岸之差在 $2\alpha\gamma-k^2$ 落到高类空段时仍非零。小 $K$ 的上盖 (4) 不表示 $K/R\to0$ 时两岸有共同极限。
