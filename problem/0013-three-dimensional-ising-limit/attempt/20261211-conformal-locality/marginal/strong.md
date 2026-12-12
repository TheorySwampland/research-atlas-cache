# 单磁位置压缩在高横频强趋零

固定任意实际切线 $X$，采用[剪切极化反演 (1)–(5)](../light/polar.md)、[负转移方程 (3)](transport.md)、[点型 (3)](../shellflux/point.md)、06 的[位置零集 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置)、[零长度空间 (1)](../midpoint/exclude.md)及其所引候选输入。零长度排除也可用 07 的[双腿排除](../../20261211-ising-c4-07-radial-comparison/commutator/exclude.md)。采用物理磁质量规范 $d\rho_X$，以 $J=J_X$ 表单磁嵌入，$N$ 表其输入质量。$M$ 是剪切槽质量。用 $y$ 表内部位置，$x>0$ 表外横距。

## 结论

令
$$
                  A_q=J^*\mu(e^{iqy})J .
$$
则
$$
       \boxed{\qquad \lim_{|q|\to\infty}
                     \|A_q f\|_{L^2(\rho_X)}=0
                          \quad (f\in L^2(\rho_X)).\qquad}           \tag{1}
$$
这里**保留了输出的全部磁质量**，并且已投回单磁空间。没有断言 $\mu(e^{iqy})J f$ 在整个内部空间强趋零。06 的[同位置公式 (4)](../../20261211-c4-06-exterior-response/scalar/atom.md#同相位的分组)允许后者的范数平方趋向条件原子权重的平方和。

在证明中，$\beta<3/4$ 为滑动磁上幂。若只用到 $\mu(\{0\})=\mathbf1_{\{\Lambda=0\}}$ 而未用零长度排除，以下证明仍给
$$
                   A_q\longrightarrow J^*\mathbf1_{\{\Lambda=0\}}J
                          \quad\text{强算子}.
$$
这里不需要先控制向量在每个小长度带的定量速度。

## 一族测试输入

取 $\varphi,\chi\in C_c^\infty(0,\infty)$，写 $f_a(N)=e^{-aN^2}$，
$$
       f_{\varphi,\chi}=
        \int dx\,du\ \varphi(x)\chi(u)
          \int_0^\infty a^{-1/2}e^{-x^2/(4a)-u a} f_a\,da .          \tag{2}
$$
这类向量的线性张成稠密。事实上若 $h$ 与它们均正交，由连续性可固定任意 $x,u>0$。在 $u$ 上作 Laplace 唯一性得 $\langle h,f_a\rangle=0$ 对全部 $a>0$，再在 $a$ 上用一次即得 $h=0$。两次都可先乘固定的正指数衰减，因磁质量在零及无穷有幂上盖。

在这份测试族上，任意 $\epsilon>0$、$Q\ge2$、$Q\le q,q+t\le2Q$，有
$$
  \boxed{\quad
       \|(A_{q+t}-A_q) f_{\varphi,\chi}\|
             \le C_{\varphi,\chi,\epsilon}
                         (Q^{-1}+ |t| Q^{-1+\epsilon}) .
       \quad}                                                       \tag{3}
$$
常数对切线一致。下面只用两种极化反演和原点磁场的粗能带上盖，不需[静止系](rest.md)的额外半阶。

## 缩窄纵向转移

按 $N\le Q$ 和 $2^{j-1}Q<N\le 2^j Q,\ j\ge1$ 分解输出。每一段分别取 $R=Q$ 或 $R=2^j Q$，投影写作 $P_R$，本页只在固定 $Q$ 下使用。令
$$
      w=1-\tau/R^2,\qquad v=(N^2+q^2)/R^2 .
$$
在所用输出上 $1/4\le v\le5$。$x,\tau$ 将限于固定正紧片，先取 $Q$ 足够大。用[极化稿 (1)–(2)](../light/polar.md)的 $\Pi_q,\mathcal F_q$，在质量轴上取值。则
$$
 \begin{aligned}
 -\frac{2q^2}{wR^4}\mathcal F_q(w,x;N)
     &=(\partial_\tau-i qx/R^2)^2\Pi_q(w,x;N),\\
 \Pi_q(w,x;N)&=\frac{\sqrt\pi}{2} w^{3/2}
      \int_0^\infty a^{-5/2}
       \exp\!\left[-\frac{w x^2}{4a}
          -\tau a\left(\frac{q^2}{R^2}+\frac{N^2}{w R^2}\right)\right]
                                  (A_q f_a)(N)\,da .
 \end{aligned}
$$
因此在 $P_R$ 带，首行等于
$$
                \frac{\sqrt\pi}{2} v^2
           \int_0^\infty a^{-1/2}e^{-x^2/(4a)-\tau a v}
                                      (A_q f_a)(N)\,da
                            + O_{L^2(\rho_X)}(R^{-1}) .              \tag{4}
$$
确实 $w$ 距一为 $O(R^{-2})$，$N/R,\ q/R$ 有共同上界，$qx/R^2=O(R^{-1})$。零至二阶 $\tau$ 导数在替换 $w$ 为一时的误差系数由 $C R^{-2}$ 乘 $a+a^{-1}$ 的固定多项式及 $e^{-c(a+1/a)}$ 控制，另有显式一阶的 $O(R^{-1})$ 项。用 $\|A_q\|\le1$ 和 $\|f_a\|$ 的两端幂即够，不需要对 $A_q$ 关于 $q$ 微分。

将 (4) 乘 $(2/\sqrt\pi)\varphi(x)v^{-1}\chi(\tau v)$ 并对 $dx\,d\tau$ 积分。主项以 $u=\tau v$ 换元即为 $P_R A_q f_{\varphi,\chi}$。以 $B_R(q)$ 表此计算从 $\mathcal F_q$ 取得的那一端。于是
$$
               \| B_R(q)- P_R A_q f_{\varphi,\chi}\|
                                               \le C/R .            \tag{5}
$$

## 对近似波求导

对每个固定非负整数 $m$，有
$$
            \boxed{\quad
           \|\partial_q^m B_R(q)\|
               \le C_m\, q^{2-m} R^{\beta-3/2} .
            \quad}                                                  \tag{6}
$$
此处的导数动用物理剪切槽，不能直接对 $A_q$ 取任意次导数。具体地，$B_R$ 按 $d\tau= -R^2 dw$ 写成 $\mathcal F_q$ 的 $dw\,dx$ 测试，前面有 $q^2/R^2$，其余测试为
$$
            \psi\big(R^2(1-w),x,N/R,q/R\big)
$$
型的光滑紧盒权，允许 $N/R=0$ 或 $q/R=0$，因为 $v$ 有正下限。求任意次 $q$ 导数这里只加对应的 $C_m q^{-m}$ 费用。频带投影 $P_R$ 始终不动。

按[极化稿的支撑](../light/polar.md#支撑和源)，可用同一逆尺度 $e=d_0/R$ 表示全部这些 $q$，$d_0>0$ 固定充分小。原因是 $x$ 有固定正下限，负转移有 $cR^{-2}$ 下限。具体同[质量留隙 (2)](resonance.md#在两份质量间选取截断)，取 $b$ 支在 $[1,2]$，$b'=wb$。剪切槽位置与磁点的横距 $wx$ 有正下限，故把余弦原像半径限制为 $d_0/R$ 就能用 $H_\chi$ 的谱差消去源。取 $H$ 为非负实偶光滑紧支概率密度的 Fourier 变换，原像半径至多一。则
$$
       S_{e,q}=\frac{H(e M)}{H(i e q)}
            \left(J_t \frac{M^2}{M^2+q^2}
                    -J_w\frac{qM}{M^2+q^2}\right)
$$
的任意固定次导数，在 $M\le R$ 及 $M\asymp 2^j R$ 的范数至多
$$
                        C_{m,p}\sqrt R\,q^{-m}2^{-jp}
                            \qquad(p\ge0),
$$
低段取 $j=0$。这里 $J_w$ 指剪切的第二枚标号。$H(ieq)\ge1$，$eq$ 有界；两份有理函数的 $q^m\partial_q^m$ 有共同上盖，用 $M/q$ 即得。质量测度的线性上盖见[逐切线谱](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)。

对任意单位磁质量输出作检验，按[负转移核 (3)](transport.md#定义及频率约定)的矩阵表示计算。插入点在原点，$Y=wx,\ Y'=x$，两份横窗光滑紧支。$R^2(1-w)$ 可以用变量 $b,b',R^2(b'-b)$ 上的固定光滑测试表示，$db/b, dw/w$ 的因子也只在固定正紧盒使用。把全部测试在 $Y,Y',b,b',R^2(b'-b),N/R,q/R$ 的固定盒内作 Fourier 展开，系数可带固定任意次多项式权求和。$R^2(b'-b)$ 一项的窗在中间磁点作普通 $v$ 平移的 Fourier 积分，其逆变换一次范数对 $R$ 一致，包括单个 Fourier 模的平移。展开后仍乘该变量的共同紧支窗，不把周期副本代回。其余每个因子均在一槽上使用。$N/R$ 因子作用在输出磁质量向量上时，只用有界乘法，不对该向量求导。小质量 $N=0$ 不必赋值，可先取离开零的带再用质量谱无零原子解除。

此时点型上盖在两端 $b,b'$ 有界、$M,N\le C R$、两横频至多 $C R$ 时仅付 $C R^\beta$。在更高的剪切质量段或横频段，所多付的多项式由 $H(eM)$ 和两横窗的快降支付，固定有限个测试半范数即可。连同上述 $\sqrt R\,q^{-m}$ 和前面的 $q^2/R^2$，给出 (6)。一切求导可先在光滑磁质量输出上使用，原式及各次导数均有单位向量上盖，故按弱导数及下一阶的一致性也给强导数。该证明只取剪切槽关于 $q$ 的正规化，不对真实位置的高阶矩作假设。

## 去掉频率平均

按各段相加 $B(q)=\sum_R B_R(q)$。由 (5) 及 (6)，
$$
         \|B(q)-A_q f_{\varphi,\chi}\|\le C/Q,\qquad
         \|\partial_q^m B(q)\|\le C_m Q^{\beta+1/2-m}.
$$
前式特别给 $B$ 的共同上盖。在长度 $Q^\epsilon$ 的小段上用有限阶多项式插值读一阶导数，取 $0<\epsilon<1$。具体用固定 $m$ 个等距节点，左、右端附近均可向较长的一侧取点。插值导数项至多 $C_m Q^{-\epsilon}$，余项至多 $C_m Q^{\beta+1/2-m+(m-1)\epsilon}$。将此处的 $\epsilon$ 换为 $1-\epsilon$，取 $m\epsilon>\beta+1/2$ 即得 $\|B'(q)\|\le C_\epsilon Q^{-1+\epsilon}$。这证明 (3)。

最后固定 $T>0$。由 (3)，$A_q f$ 与 $T^{-1}\int_0^T A_{q+t} f\,dt$ 之差对 (2) 的 $f$ 在 $q\to+\infty$ 时趋零，跨二幂段时可分成两段或取 $Q=q$。平均的范数至多
$$
        \left\|\mu\!\left(\min\{1,2/(T|y|)\}\right) Jf\right\| ,
$$
原点取一。因为 $\mu$ 在交换表示中逐点是概率，对指数平均的模直接取上盖即可。由 06 的位置零集及零长度排除，$\mu(\{0\})=0$，故上式随 $T\to\infty$ 趋零。若保留零原子，先扣去 $\mu(\{0\})$ 再作同一证明。负 $q$ 同理，用横反射即可。最后按 (2) 的稠密性和 $\|A_q\|\le1$ 延至全部单磁空间，证明 (1)。
