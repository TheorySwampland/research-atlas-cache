# 严格降低光向动量的磁探测器在窄带上的消失

Lacia。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态的实际磁切线。沿用[点型与光荷平移 (1)–(3)](../shellflux/point.md)、[平移探测器 (3)–(4)](../marginal/negative.md)、02 [速度等号 (1)][speed]、[内部质量型 (1)][form]、[无原子][atom]及[扇区范围][scope]的候选输入。特别是下面**输入**所用的物理扇区需要逐样本无原子。极限不对全部窄带单位球一致。

## 一排与一枚

相位 $au+bv-ky$，$a,b\ge0,\ 2ab=k^2+M^2$。取一枚时空 Schwartz 磁测试 $A=\phi(F)$，动量转移紧支且 $\Delta a\le-c<0$。$A(x)$ 为沿横坐标 $y$ 平移 $x$，所需上界只付转移窗的固定有限阶半范数及所在紧盒和 $c$。$P_E$ 表 $a+b\le E$。

令 $R\to\infty$，允许切线 $X=X_R$ 改变。用长度 $R$ 和推进换到 $Y=\sigma_{\log R} X$，记
$$
  (a',b',k')=(a,R^2 b,R k),\qquad
  (u',v',y')=(u,v/R^2,y/R),\qquad
  a'+b'\le E
$$
为输入窗。$\psi_R$ 是此窗中有界的一列，仍用同一符号表示换单位后的向量。在 $Y$ 的 $a'$ 标架，$\rho$ 为含质心的横位置概率，$H_\theta=a'\rho(\theta)$，取真空上零。假设对每个 $D<\infty$，
$$
 \lim_{\ell\downarrow0}\limsup_{R\to\infty}
    \left\|\mathbf1_{\{\sup_{|z|\le D}
                  a'\rho([z-\ell,z+\ell])>c/4\}}\psi_R\right\|=0 .
                                                                    \tag{1}
$$
用可数有理中心和稍宽的开窗也可以。特别在换后固定切线的固定输入上，只要 $\rho$ 逐份无原子就成立。若换后沿序列在光荷有限窗上联合弱收敛到无原子的输入谱律，同样成立。具体可先覆盖以有限个光滑上窗，在所取紧区内用统一连续截断，再用极限概率的小区间质量一致趋零。这里的弱收敛只要求对每个固定有限表和有界连续函数的向量期望收敛。

则对于每个固定 $D<\infty$，
$$
 \boxed{\quad
    \int_{|x|\le DR}\|A(x)\psi_R\|^2dx\longrightarrow0,\qquad
              \sqrt R\,\|A\psi_R\|\longrightarrow0 .
       \quad}                                                       \tag{2}
$$
普通窄带估计只给第二式有界。事实上在任一固定输入能带上，取 $\tau>0$ 小使 $a+\tau b$ 严格下降。按平移探测器稿的带间归纳，先在任意有限区间、再取全轴，
$$
     \int_{\mathbb R}\|A(x)P_{E_1} w\|^2dx
                          \le C_{F,E_1}\|w\|^2 .                    \tag{3}
$$
不需 $A^*$ 杀掉输入。去掉输出平移后，$x$ 频宽仅为输入横动量宽度，由 Cauchy 或下文的卷积即可得普通估计。

## 用光荷截掉一个小段

固定 $0<\ell<1$，将 $[-D,D]$ 分成长度 $\ell$ 的格，端格允许伸出。取 $0\le\theta_j\le1$ 光滑，在第 $j$ 格的一倍扩张上为一，支撑在三倍扩张内。各点至多被固定数目个窗覆盖。在换后单位取
$$
       C_j=\chi(H_{\theta_j}),\qquad
       0\le\chi\le1,\quad \chi=1\text{ 于 }[0,c/3],\quad
                        \chi=0\text{ 于 }[c/2,\infty).
$$
$\chi$ 可取光滑紧支。$C_j$ 与 $a'$ 对易。由 (1) 和 $\sum H_{\theta_j}\le C a'$，
$$
   \lim_{\ell\downarrow0}\limsup_R
               \sum_j\|(1-C_j)\psi_R\|^2=0.                        \tag{4}
$$
确实在 $a'\le E$ 上和式逐谱点至多 $CE/c$，且只在 (1) 中稍加宽后的事件上才有非零项。对 $x/R$ 属于第 $j$ 格处的 $(1-C_j)\psi_R$ 用 (3)。因为 $A$ 转移紧支，输入可在 $P_{E_1}$ 上截断而不改变 $P_{E_2} A(x)$，其中 $E_2$ 固定足够大使原输出恒在 $P_{E_2}$，再取 $E_1$ 足够大。**先固定原输出截断**，不要求 $C_j$ 保持 $b'$ 带。因此这一部分的积分由 (4) 支付。

对余下的 $C_j\psi_R$，在换后单位有
$$
              \|\sqrt{b'} C_j\psi_R\|\le C_{E,\ell}.
                                                                    \tag{5}
$$
这是速度等号在 $a'\le E$ 下给的
$\Gamma_{b'}(H_{\theta_j})\le E\|\theta'_j\|_\infty^2/2$，
再用 $\chi$ 的 Fourier 积分和相位共轭的型上盖。在原单位即
$\|\sqrt b\, C_j\psi_R\|\le C_{E,\ell}/R$。

## 只移动入射槽

把 $C_j$ 搬回原单位，即以原剖面 $\theta_j(y/R)$ 的荷取同一 $\chi$。在 $x/R$ 位于第 $j$ 格、$|y-x|\le\ell R/4$ 时，平移后的测试 $F(u,v,y-x)$ 在 $u$ 的 Fourier 变换支在 $(-\infty,-c]$，而剖面在 $y$ 恒为一。点型的光荷共轭给
$$
         P_{E_2}\int F(u,v,y-x)\phi(u,0,y)\,du\ C_j=0              \tag{6}
$$
按右端 $a$ 有上界、$\sqrt b$ 图有限的型测试读取。确实该磁窗使 $H_{\theta_j}$ 的转移至多 $-c$，输入谱至多 $c/2$，输出非负。可先用稍大平台支撑的光滑谱窗替代两端的锐判别，利用相位在点型域上的多项式图界交换 Fourier 积分。左端若先施 $e^{-ivb}$ 仍在 $P_{E_2}$，不必在 $H_{\theta_j}$ 上另作假设。

回到 $\phi(u,v,y)=e^{ivb}\phi(u,0,y)e^{-ivb}$。由 (6) 可在入射端将 $e^{-ivb}$ 换成 $e^{-ivb}-1$。对 $\beta/2<s<1/2$，交换两光轴的点型稿只在右端要求 $(1+a+b)^s(1+a)^s$ 图，$a\le E$。对 $\lambda\ge0$ 有
$$
    (1+\lambda)^s|e^{-iv\lambda}-1|
                     \le C_s(1+|v|)\sqrt\lambda .
$$
故由 (5)，这一部分的向量范数至多 $C_{E,E_2,\ell,F}/R$。$|y-x|>\ell R/4$ 的尾部直接用原点型界及 Schwartz 快降，常数可依赖先固定的 $\ell$。对 $C_j\psi_R$ 这一项的估计始终用完整输入，未在 (6) 之前插入截断 $P_{E_1}$。在长 $2DR$ 区间上取平方积分，先 $R\to\infty$ 再 $\ell\downarrow0$，得 (2) 第一式。

## 回到单点

设 $T_x$ 为横平移。$A T_{-x}\psi_R$ 的 Fourier 支撑在 $[-C_E/R,C_E/R]$，其普通范数是 $\|A(x)\psi_R\|$。在输入紧能带上 $A$ 有界，故取固定 Schwartz 核 $\omega$，变换在 $[-C_E,C_E]$ 上为一，有
$$
              A\psi_R=\int R^{-1}\omega(x/R) A T_{-x}\psi_R\,dx .
$$
在 $|x|\le DR$ 上用 (2) 第一式和 Cauchy，乘 $\sqrt R$ 后趋零；余下由 (3) 至多付 $C\|\mathbf1_{|x|>D}\omega\|_2$。令 $D\to\infty$ 即得第二式。对转移固定紧支、具有共同 Schwartz 上盖的测试族，以上估计一致。

[speed]: ../../20261211-ising-c4-02-entropy/review/local.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[scope]: ../../20261211-ising-c4-02-entropy/infinite/scope.md
