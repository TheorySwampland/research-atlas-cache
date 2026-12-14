# 二腿为常数时，四腿残差有严格正的对数总量

## 1　只假设二腿形状

采用[全偶分组稿](heatmotionall.md)的候选输入。取任一支在 $B_2$ 为常数的实际切线上的 $S$ 遍历概率，$S$ 为该稿的倍率 $b$ 伸缩。以下对其几乎每条切线成立，也适用于每个周期切线（沿整周期取紧传递的谱分解即可）。若无这种概率，结论为空。**不假设 $B_4$ 为零。** 记 $B_2=-c$，$c>0$。下列结论为纸面候选。

在四腿非例外处定义
$$
             \mathcal V(k_1,k_2,k_3,k_4)
                        =B_4(k_1,k_2,k_3,k_4)\prod_i W(k_i).
$$
总和为零的约束在积分时按 $(2\pi)^3\delta(\sum k_i)$ 计，每个三维动量用 $d\bar p=d^3p/(2\pi)^3$。记
$$
          \mathcal R(p,q)=\widehat L(p,q)
                          +c(W(p)+W(q))\widehat H(p,q),
                   \qquad p,q,p+q\ne0 .
$$
$L,H,W,a,\ell,J_R,\varphi_R,\psi_R,M_R,\chi$ 均按[全偶分组稿第 2–4 节](heatmotionall.md)。$\mathcal R$ 完全由 $\mathcal V$ 的两硬腿极限定出。取该稿第 2 节的环带窗 $\phi$，在上述开集按分布有
$$
 \mathcal R(p,q)=\lim_{s\downarrow0}
  \frac{\int \phi(K')\,
      \mathcal V(K'/s-(p+q)/2,-K'/s-(p+q)/2,p,q)\,d\bar K'}
       {\int\check\phi(u)a(s|u|)\,du}.
                                                                    \tag{1}
$$
确实由[热交换 (3)](pwavethermal.md)，$\mathcal V=A_4+c(\sum W_i)F_4$，逐项作上稿 (3) 的短弦提取即可。该证明对各项的极限都有效，只有把结果设为零时才用漏阶假设。

取实径向 Schwartz 窗 $\tau$，$\widehat\tau$ 紧支、$\int\tau=1$。定义两个只测 $\mathcal V$ 的量，
$$
 \begin{split}
 I_R&=\frac1{M_R}\int
       \widehat\tau(-p)\chi(Rp)\widehat{\varphi_R}(-q)
                     \mathcal R(p,q)\,d\bar p\,d\bar q,\\
 D_R(\Xi)&=\frac1{M_R}\int
        \widehat\Xi(-p_1,-p_2,-p_3)\widehat{\varphi_R}(-q)
                  \mathcal V(p_1,p_2,p_3,q)\,
                   d\bar p_1\,d\bar p_2\,d\bar q,\qquad
            p_3=-q-p_1-p_2 .
 \end{split}
$$
$\widehat\Xi$ 光滑紧支，各 $p_i$ 和 $p_i+p_j$ 在支撑上均离零。第一式先对固定 $R$ 取 (1)，中间腿 $p$ 从 $C/R$ 到固定上限，软腿 $q$ 在 $1/R$ 环带。第二式三枚硬腿保持在固定紧片，第四腿在同一软环带。

**结论。** 存在一个与 $R$ 无关的实 Schwartz 三点测试 $\Xi$，满足上述支撑要求，并使
$$
 \boxed{\qquad
                    I_R-D_R(\Xi)=c J_R+O(1),
              \quad J_R=\int_{1<|u|<R}G(u)\ell(|u|)\,du\asymp\log R .
        \qquad}                                                      \tag{2}
$$
尤其若 $B_4$ 在全部这样的三硬一软紧片上有界，则 $I_R=cJ_R+O(1)$，有严格正的对数总量。若 $I_R=o(\log R)$，则有固定测试的三硬一软平均至少按对数增长。不能由 (2) 单独断言普通单腿软极限有对数。$I_R$ 已经对中间腿跨尺度积分。

## 2　一份低谱远荷若看不见三磁内部频率

用[全偶分组稿 (9)–(11)](heatmotionall.md)的奇标量坐标 $m$，阈值 $q_*=3-d$，只用 $B_2$ 常数就有那些估计。先证
$$
     m(\epsilon(0)X(y))\in
       \operatorname{span}\{m(X(0)),\ m(V_\Xi):
                               \widehat\Xi\text{ 满足上述支撑条件}\}
                  \qquad (y\ne0).                                  \tag{3}
$$
在有限维空间取任一实线性泛函 $\lambda$ 杀右侧，令 $\omega=\lambda m$，仍由上稿第 6 节得平移不变。置
$$
 f(y_1,y_2,y_3)=\omega(X(y_1)X(y_2)X(y_3)),\qquad
                     h(|y|)=\omega(\epsilon(0)X(y)).
$$
$h$ 这里是函数。由 (10) 及磁差分在半径 $t/8$ 的外预测上盖，
$$
             |h(t)|+t|h'(t)|\le C_\xi t^{2\xi}\qquad(t\ge1) .
$$
确实给热、磁各一缓冲，付 $k(t)g(t)$，对磁点求一次位置导数多付 $t^{-1}$，再用 $t^{q_*+\xi}$ 和 $k(t)g(t)=t^{-q_*+o(1)}$。差分输入同[等腰稿第 2 节](bisector.md)。任取充分小 $\xi>0$。

$f$ 满足上稿 (13) 的单腿零动量支撑。将 (14) 的主项改为 $a(s)h(l)$，同样的误差保持，因为 $\omega(X)=0$，其中 $s=|y_2-y_3|$，$l=|y_1-(y_2+y_3)/2|$。故对任意 Schwartz 三点测试 $\Upsilon$，
$$
 \int f(y_1+u,y_2,y_3)\Upsilon(y)\,d^9y
        =h(|u|)\int a(s)\Upsilon(y)\,d^9y + o(1)
                            \qquad(|u|\to\infty).                  \tag{4}
$$
换半径时用上一行导数界，先截到 $|y_i|\le |u|^{1/2}$，尾部由多项式上盖控制。取 $2\xi<\min(\gamma,1/2)$ 即可。

当 $\widehat\Upsilon$ 支在 $p_2,p_3\ne0$ 的紧片，左边是多项式，由次线性上盖为常数。可取该测试使右侧积分不为零，因为 $\widehat a=-cW^2$ 在非零带严格负。故 $h(t)$ 在无穷有极限 $h_\infty$。按上稿第 6 节最后两段，$f-h_\infty\sum_{i<j}a(|y_i-y_j|)$ 是多项式。将第一点远移，若 $h_\infty\ne0$，这个多项式在一枚非负紧支位置测试上既严格次线性又无界，矛盾。故 $h_\infty=0$。此时 $f$ 是多项式，每一位置测试下远移第一点趋零，必恒为零。再对后两枚磁点取短弦，除去真空项并除以 $a(s)$，得 $h(t)=0$ 对每个 $t>0$ 成立。这证明 (3)。

## 3　抵消低块的所有未知增长

令 $V_\tau$ 由 $\epsilon(0)X(y)\tau(y)$ 对 $y$ 积分定义，只在 $m,\Omega_R$ 中使用。对 $|y|<1$，先投到半径二以外，近零粗上盖 $C k(|y|)g(|y|)$ 可积。固定内区中的 $\Omega_R$ 用上稿第 2 节的 $H,L$ 局部积分上盖。外区按最大半径二幂片分组，投到相应两倍球外的范数和内区绝对积分都至多付半径多项式乘该片 $\tau$ 上盖。故上稿 (11) 对此积分仍然成立。由有限维及 (3)，存在常数 $a_0$ 和有限个三点测试的线性组合、仍记为 $\Xi$，使
$$
                      m(V_\tau)=a_0 m(X(0))+m(V_\Xi).
$$
$\Xi$ 可取实窗，使用实线性张成即可。$\Omega_R(X(0))=0$，故
$$
                  \Omega_R(V_\tau)=\Omega_R(V_\Xi)+O(1).
$$
用四腿公式和上稿 (6) 末行的 Wick 估计，右边是 $D_R(\Xi)+O(1)$。上稿 (7) 右边现在多出 $\chi(Rp)\mathcal R$ 与外窗的配对，因此
$$
                   \Omega_R(V_\tau)=I_R-cJ_R+O(1).
$$
为明确这里从固定 $y$ 向 $\tau$ 的过渡，可直接把 $(P_R G)(y-u)$ 换成 $(\tau*P_R G)(u)$。在 $|u|\le2$ 这给一致有界的核，$H_R$ 可积。在 $2<t=|u|\le R/8$，用 $\int\tau=1$、一阶导数和 Schwartz 尾，所得核与 $G(u)$ 之差至多 $C G(t)/t+C G(R)$。外侧 $t\ge R/8$ 仍有 $C_l G(R)(1+t/R)^{-l}$，将 $|y|<t/2$ 与余下部分分开，用上稿的高通核界及 Schwartz 尾即可。低通项按 $U_R(R\,\cdot)$ 的多项式积分上盖与 $\tau$ 配对为 $O(1)$。故对数系数保持。两式相减给 (2)。

这里 $M_R\asymp R^3G(R)$ 正是软环带上的磁传播子量级，$\widehat{\varphi_R}(q)=R^3\widehat\varphi(Rq)$。三硬一软时 $\mathcal V/M_R$ 与 $B_4$ 只相差有上下盖的正因子，故该片上的有界性确实给 $D_R=O(1)$。
