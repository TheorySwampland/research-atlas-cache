# 单列短长度首系数等号

ising-c4-02，Lacia。沿用 [磁标量谱比较](../scalar.md) 和 [质量热核](../heat.md)。本页只测一枚磁 Gaussian 的小长度谱投影，不要求先有二阶速度饱和、一阶生成元或整锥标准性。硬阈值只用热核的有限传播后果。软阈值连这个输入也不需要。

## 结论

记 $j=d-1$、$\delta=j+1/2\in(0,1)$、$C=\Gamma(\delta)/2$，
$$
       v_z=J[M^j e^{-zM^2/2}],\qquad v=v_1,\qquad
       H=M^2/2,\quad Q=\Lambda^2,\qquad L=J\mathcal B^* .
$$
有
$$
 \boxed{\begin{aligned}
       \liminf_{\epsilon\downarrow0}
           \epsilon^{-2\delta}
                  \|\mathbf1_{\{\Lambda\le\epsilon\}} v\|^2
                   &\ge \frac{1}{2\delta},\\
       \liminf_{R\to\infty}
           R^{2\delta}\|e^{-R^2 Q/2} v\|^2
                   &\ge \frac{2^{2\delta}C^2}
                                {\|e^{Q/2}v_{1/2}\|^2}\ \ge C .
 \end{aligned}}                                                      \tag{1}
$$
硬阈值第一行等号，或软阈值第二行最左与最右相等，均等价于**全部长度谱的双向交织**
$$
                    \chi(\Lambda)L=L\chi(R)                          \tag{2}
$$
对全部有界 Borel 函数 $\chi$ 成立。于是任一等号均给 $K_*=0$，按 [点波判据](../charge.md#判据) 得磁权支撑上的尺度律。硬阈值只须有一列趋于零的长度达到正确首系数。还没有从实际 Ising 取得这些等号。

## 热核给内部测试

先核实一个局部域结论。若 $0\le a<b$，$u$ 支于 $\Lambda\le a$，$w$ 支于 $\Lambda\ge b$，则
$$
              \langle w,\cos(t M)u\rangle=0\qquad (|t|< b-a).
$$
确实对 $\tau>0$，有
$$
    \int_0^\infty e^{-\tau t^2}\langle w,\cos(t M)u\rangle\,dt
          =\frac{\sqrt\pi}{2\sqrt\tau}
                         \langle w,e^{-M^2/(4\tau)}u\rangle .
$$
按 [质量热核 (1)](../heat.md#内部传播)，取 $\tau=n+1$，右边至多常数乘 $e^{-n(b-a)^2}$。这是把 $e^{-t^2}\langle w,\cos(t M)u\rangle dt$ 按 $x=e^{-t^2}$ 推前的一份有限复测度的矩。由 [矩的 Cauchy 变换证明](geometric.md#慢谱上的精确等号)，该测度支于 $[0,e^{-(b-a)^2}]$。再用连续性即得结论。

因此若 $u$ 支于 $\Lambda\le a$，取支于 $|t|<\eta$ 的偶光滑近似单位 $\rho_\eta$，则
$$
     w_\eta=\int\rho_\eta(t)\cos(t M)u\,dt\longrightarrow u .
$$
$w_\eta$ 在 $H$ 的各阶域内，且 $w_\eta,Hw_\eta$ 都支于 $\Lambda\le a+\eta$，后一项把 $\rho_\eta$ 换成 $-\rho_\eta''/2$ 即得。这里允许 $a=0$。

## 硬阈值

在源长变量用 $r$ 避免与伸缩倍率混淆。令 $g_\epsilon(r)=r^j e^{-\epsilon^2 r^2/2}$，则
$$
              Lg_\epsilon=\epsilon^{-\delta}V_{1/\epsilon}v,\qquad
              \|H Lg_\epsilon\|
                         =\epsilon^{2-\delta}\|H v\|\to0 .           \tag{3}
$$
由 [单向支撑 (5)](../scalar.md#支撑)，
$$
 \begin{split}
   \epsilon^{-2\delta}\|\mathbf1_{\{\Lambda\le\epsilon\}}v\|^2
     &=\|\mathbf1_{\{\Lambda\le1\}} Lg_\epsilon\|^2\\
     &=\|\mathbf1_{\{r\le1\}}g_\epsilon\|^2+
           \|\mathbf1_{\{\Lambda\le1\}}L\mathbf1_{\{r>1\}}g_\epsilon\|^2 .
 \end{split}
$$
两项正交由等距性和小段已经在目标区间内。第一项趋于 $1/(2\delta)$，故得 (1) 首行。若该行等号，沿相应一列有
$$
        \mathbf1_{\{\Lambda\le1\}}L g_\epsilon
                          \longrightarrow L[\mathbf1_{r\le1}r^j]
                                           \quad\text{强收敛}.
$$
由 (3)，对 $w\in\operatorname{Dom}H$ 且 $H w$ 支于 $\Lambda\le1$，得
$\langle H w,L[\mathbf1_{r\le1}r^j]\rangle=0$。对任意阈值 $l>0$ 应用伸缩，等价得到
$$
       \langle H w,L[\mathbf1_{r\le l}r^j]\rangle=0
             \qquad\text{若 }H w\text{ 支于 }\Lambda\le l .           \tag{4}
$$
此处用 $V_l H V_l^{-1}=l^2H$ 与 $V_l L=LS_l$，没有假定同一列原始比值在所有倍率上都达到下界。

现取 $w=w_\eta$，原 $u$ 支于 $\Lambda\le a$。令
$$
               H_0=\mathcal B(M^2/2)\mathcal B^* .
$$
$H_0L^*w=L^*Hw$，由 $J$ 的质量交织。将 (4) 视为 $l$ 的积分式，对 $l>a+\eta$ 微分得
$$
                 H_0 L^* w=0\qquad\text{于 }(a+\eta,\infty) .
$$
$2H_0$ 在该开区间为 $-\partial_r^2+j(j-1)r^{-2}$，可按 [质量局部化](front.md#缩放极限) 先对紧支光滑函数分部积分。故 $L^* w$ 在该段为 $r^j,r^{1-j}$ 的线性组合，因 $-1/2<j<1/2$，任何非零组合在无穷远均不平方可积。于是 $L^*w$ 支于 $r\le a+\eta$。送 $\eta\downarrow0$，即 $L^*u$ 支于 $r\le a$。这是缺失的反方向支撑，结合原方向给 (2)。

## 软阈值

对实 $z>0$，$v_z=L[z^{-\delta}r^j e^{-r^2/(2z)}]$。由长度尾概率比较，
$$
              \chi=e^{Q/2}v_{1/2},\qquad
                    \|\chi\|^2\le 2^{2\delta} C .
$$
取 $w_R=R^\delta e^{-Q/2} V_R v$，则
$$
       \langle\chi,w_R\rangle
          =R^\delta\langle v_{1/2},V_Rv\rangle
          =2^\delta C\,(1+1/(2R^2))^{-\delta}.
$$
又 $\|w_R\|=R^\delta\|e^{-R^2Q/2}v\|$，故 Cauchy–Schwarz 即给 (1) 次行。若最左与最右相等，则 $\|\chi\|^2=2^{2\delta}C$。用 $e^{r^2}$ 的尾积分形式，缺口是
$$
     2^{2\delta} C-\|\chi\|^2
       = 2^{2\delta}\int_0^\infty 2l e^{l^2}
          \|\mathbf1_{\{\Lambda\le l\}}L
                 [\mathbf1_{r>l} r^j e^{-r^2}]\|^2\,dl .
$$
故右边几乎处处为零。伸缩回阈值一并用连续性，得
$$
        \mathbf1_{\{\Lambda\le1\}}L
                     [\mathbf1_{r>1}r^j e^{-s r^2}]=0
                                    \qquad(s>0).
$$
这些输入在大段二次空间由 Laplace 唯一性张成稠密，故取任意大段输入后仍为零，伸缩即得 (2)。

最后若 (2) 成立，(1) 两行都是相应参考波的直接积分，极限达到下界。因此本页任一阈值判据与 [Mellin 极限 (4) 后](../mellin.md#复核后的精确式) 的 $K_*=0$ 等价。
