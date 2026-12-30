# 纯迹词单腿逼近的指数代价与模谱尾

Lacia，ising-max-02。固定题定模型的单条实际切线，假设非零迹且双迹远端核 $G_X\equiv0$。只用 t13y [纯迹词 (1)、(5)–(6)][words]（research-task@efa6efa82c98）、t17z [全偶恢复][recover]（61018dc6）、[全动量 (1)](shear.md)及其候选上游。下文不要求[单应力插入](defect.md)的额外传递。$D$ 为普通能量，$\mathcal P_\Theta(O)$ 为支在开菱形 $O$ 中的有限个光滑紧支迹窗之积的有限复线性组合，含单位。所有 Tomita 图先在**多项式**上取闭包。

## 结论

令 $T$ 为固定紧定位的偶部读数，允许两腿图闭包，$F_T\ne0$。取 $L\ge1$，$T$ 在同心半径 $L$ 菱形 $O_L$ 内。对任意 $A\in\mathcal P_\Theta(O_L)$ 有
$$
 \boxed{\qquad
       \|(T-A)\Omega\|\ \ge\
          \frac{c_T}{\sqrt{L+\log(2+\|A^*\Omega\|)}} .
 \qquad}                                                           \tag{1}
$$
这是一个**单腿**精度的必要条件。若 $\epsilon=\|(T-A)\Omega\|$ 很小且 $L=o(\epsilon^{-2})$，则 $\|A^*\Omega\|\ge \exp(c'_T/\epsilon^2)$。固定一份有非零光壳系数的应力窗，或固定有限个互异时间平移后的任意单位线性组合，都可各自共用一份常数。没有声称这样的代价已足够实现逼近。

在全偶空间取反线性闭算子
$$
  S_L=\overline{\{A\Omega\mapsto A^*\Omega:
                              A\in\mathcal P_\Theta(O_L)\}},
         \qquad \Delta_L=S_L^* S_L .
$$
则 $t\ge0$ 有
$$
 \boxed{\quad
     \|\mathbf1_{\{\log\Delta_L>t\}}T\Omega\|^2
                       \ge \frac{c''_T}{L+t} .
 \quad}                                                            \tag{2}
$$
因此 $T\Omega\notin\operatorname{Dom}(\log^+\Delta_L)^{1/2}$，每个固定 $L$ 如此。推论只要在任一固定盒、任一上述 $T$ 上有
$\liminf_{t\to\infty}t\|\mathbf1_{\{\log\Delta_L>t\}}T\Omega\|^2=0$，就排除本条切线上的两项相反假设。这里的 $\Delta_L$ 属于闭实子空间，未经实图核论证不能换成任意局域代数的模算子。

## 纯正频带与有限时间

约定实时间平移 $\alpha_s$ 在真空腿给 $e^{isD}$。选 $0<a<a'<b'<b$ 使 $F_T$ 在光壳能量 $a'<E<b'$ 的二次积分严格正。取
$$
     k_n(E)=d_n\left(\frac{\sin E}{E}\right)^{2n},
        \qquad\int k_n=1,\qquad
     m_n=\mathbf1_{[a,b]}*k_n\qquad(n\ge2) .
$$
$d_n\le C\sqrt n$，在 $|E|\le n^{-1/2}$ 积分即可。对每个固定 $\delta>0$，由 $|\sin E/E|$ 在 $|E|\ge\delta$ 上的上确界严格小于一，留两次幂作可积控制，故 $\int_{|E|\ge\delta}k_n\le C_\delta e^{-c_\delta n}$。因此
$$
        0\le m_n\le1,\qquad
        \inf_{[a',b']}m_n\ge1-Ce^{-c n},\qquad
        \sup_{E\le0}m_n\le Ce^{-c n}.                               \tag{3}
$$
$m_n$ 是一枚支在 $[-2n,2n]$ 内的可积时间核 $\gamma_n$ 的变换，相位取正号，由箱函数卷积得出。将 $T-A$ 按该核作实时间平移平均，记为 $C_n$。只需在两条真空腿的图中取积分，或先以有限和逼近；定位半径至多 $L+2n+1$。对任意平移，$F_A=0$，故 $F_{C_n}=m_n(E)F_T$。而
$$
       C_n\Omega=m_n(D)(T-A)\Omega,\qquad
       C_n^*\Omega=m_n(-D)(T^*-A^*)\Omega .
$$
由 (3) 及[全动量 (1)](shear.md)，当 $n\ge n_0$ 有
$$
     \frac{c_T}{\sqrt{L+n}}\le
       \|(T-A)\Omega\|+C e^{-cn}(\|T^*\Omega\|+\|A^*\Omega\|).
                                                                    \tag{4}
$$
$n$ 取充分大常数乘 $1+\log(2+\|A^*\Omega\|)+\log(2+L)$ 后向上取整即可吸收末项，得到 (1)。对一张固定时间平移表，在一个有正积分的带内，指数函数的线性独立性给有限维 Gram 下盖，$\|T^*\Omega\|$ 一致有限，证明不变。

## 从一条腿到谱投影

全偶恢复及谱管唯一性给 $\mathcal P_\Theta(O_L)\Omega$ 在全偶空间复稠密。多项式图包含于全磁网更大菱形的 Tomita 图，因每份有限应力词在同一盒内可作有界的两腿逼近，见[同楔稿 (3) 的有界逼近][wedge]及 08 [局域场 (1)–(2)][field]。故闭包是算子，且交换两腿保持其闭图，$S_L^2=1$ 于定义域，特别 $\Delta_L$ 没有零核。由图连续性，(1) 对任意 $v\in\operatorname{Dom} S_L$ 仍成立，左端用 $\|T\Omega-v\|$，右端用 $\|S_L v\|$。代入 $v=\mathbf1_{\{\Delta_L\le e^t\}}T\Omega$，由于 $\|S_L v\|\le e^{t/2}\|T\Omega\|$，即为 (2)。按谱层积分给对数矩发散。

进一步，$T$ 在全磁盒两腿图中，因此若 $T$ 还是该盒自己的应力窗，则全磁盒模谱的**同侧**对数矩有限；$S_L$ 不能以该向量为图域。两份模算子的差异不能由整楔上的相等排除。上面只使用正能量选频和固定光壳带，不要求对磁质量或剪切质量作谱密度假设。

[words]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/traceword.md
[wedge]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/wedge.md
[recover]: ../../20261212-ising-trace-ward/recover.md
[field]: ../../20261211-ising-c4-08-even-spectrum/operator.md
