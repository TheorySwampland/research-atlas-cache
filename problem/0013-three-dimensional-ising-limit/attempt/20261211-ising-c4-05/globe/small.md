# 可以只用任意微弱的反距离扰动

Lacia，ising-05。采用[对数周期判据](period.md)的候选前件，固定 $p=1$。对正面源使用 GHS、[反号单流删除 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)和[加权截断 (1)](envelope.md)。以下仍只读原格一站及其上下各一格。

## 判据的加强

任选 $\delta\in(0,1)$，$A\ge\pi/2$。在[周期稿 (1)](period.md)中只需检验
$$
  h_x=\frac{1}{|x|}\left(1+\sum_{j,k} c_{jk}
              e^{i\omega_j\log|x|+ik\arg x}\right),\qquad
     \omega_j=2\pi j/L,\qquad
     \sum_{j,k}|c_{jk}|e^{A(|\omega_j|+|k|)}<\delta                  \tag{1}
$$
的有限和，$c_{-j,-k}=\overline{c_{jk}}$，$h_0=0$。仍可要求实部和虚部有理。若 C 失败，几乎每个充分大的 $L$ 仍有这样的反例。各固定方向上，将 (1) 延成正实半径 $r$ 的函数，有
$$
              \left|\frac{(-1)^n r^{n+1}}{n!}
                      \frac{\partial^n h(r,\theta)}{\partial r^n}
                           -1\right|<\delta
                               \quad(n=0,1,2,\ldots).                \tag{2}
$$
因而即使各射线上径向完全单调，仍能承担反号检验。事实上单个频率的导数系数绝对值为
$$
    \prod_{m=1}^n\sqrt{1+\omega^2/m^2}
         \le \exp\left(\tfrac12\int_0^\infty
                    \log(1+\omega^2/u^2)\,du\right)=e^{\pi|\omega|/2},
$$
求和与积分的比较用单调性，积分分部即得。

## 局部扰动的解析性

固定一条实际切线 $X$。在正实轴半径、平面角度坐标上记
$$
       \phi_z(q)=|q|^{-1}\left(1+z\,\psi(\log|q|,\arg q)\right).
$$
$\psi$ 实连续，关于第一变量有 $C e^{-c v^2}$ 上盖。设 $z$ 在实紧段 $I$ 内时括号有共同严格正下界。则[包络稿 (3)](envelope.md)定义的 $\mathcal D_X(\phi_z)$ 在 $I$ 上实解析。这里 $\psi$ 在对数半径上的衰减很重要，未主张无衰减的任意周期扰动在整个复参数邻域中有统一估计。

用环 $e^{-n}\le |q|\le e^n$ 截断得 $\phi_{z,n}$，并记 $w_n=\partial_z\phi_{z,n}$。有
$$
       \sup_n E_X \xi(|w_n|)^2<\infty,\qquad
       \sup_n\int K(|q|)|w_n(q)|\,d^2q<\infty                       \tag{3}
$$
直接用衰减和二点幂界。可稍扩大 $I$。对 $z=a+ib$，$a\in I$，$|b|\le b_0$，考虑有限环上的配分比。实倾斜 $\phi_{a,n}$ 下，$\xi(w_n)$ 方差以 (3) 第一项为上盖，因 GHS 可先把两个有号窗换成绝对值。故 $b_0>0$ 取得与 $n$ 无关，使
$$
     \left|E_{\phi_{a,n}} e^{ib\xi(w_n)}\right|\ge1/2 .
$$
只须先去掉相位均值，再按方差估计。所有此类计算都可先在原格有限盒上作，再按固定 $n$ 取极限。

对 $\mathcal F_X$，未补偿的第一项由 $|q|^2 k_0(q)\lesssim K(|q|)$ 控制。另一项在格上读作反号配对除以配分。复倾斜分子的模至多为实倾斜分子，由单流删除的正和及每枚删图上的三角不等式。除过分母后，模至多为零场反号二点的二倍。按[一格传递](alternate.md#在一格高度读出每一份证人)和固定环上指数级数的绝对收敛可传给连续表达。

对 $\mathcal J_X$，需控制复倾斜的磁化。给出有限图估计。记 $E_v$ 为实非负场、$u$ 为实场、$Z=E_v e^{iu\cdot\sigma}$。若 $|Z|\ge1/2$，则
$$
       |\operatorname{Cov}_{v+iu}(\sigma_j,\sigma_k)|
               \le4\operatorname{Cov}_{v}(\sigma_j,\sigma_k)
               \le4G(j-k) .
$$
确实，协方差乘 $2Z^2$ 等于两个实倾斜副本下
$(\sigma_j-\tau_j)(\sigma_k-\tau_k)e^{iu\cdot(\sigma+\tau)}$ 的期望。给定异号域，差项只读异号域，相位只读同号域，二者独立。前者的平均是非负的无场铁磁二点乘四，或为零。去掉相位再平均即得上盖。由此沿虚部积分，(3) 第二项控制极点磁化的额外开销。实部本身用 GHS 的零场线性上盖。

综上，固定环上 $\mathcal D_X(\phi_{z,n})$ 在所示条带全纯且模至多 $C e^{C n}$。这里复值表达仍用[包络稿 (4)](envelope.md#传到实际切线)的两份未除以线性项的差，避免零线性值的除法。实段上相邻两环的差由[统一截断 (1)](envelope.md)至多 $C e^{-\rho n}$。在实段内部的一枚小圆盘，于上下两个半盘分别作两常数估计，选靠近直径的较小圆盘，使圆弧调和测度小于 $\rho/(2(C+\rho))$。于是相邻差在较小复圆盘至多 $C' e^{-\rho n/2}$。先扩大过实段，故每个所需点都有这种邻域。正规收敛证明解析性。

## 缩小振幅

若 C 失败，取[周期稿](period.md)的一条非尺度律切线 $X$。定义
$$
             R_X(\phi)=\mathcal F_X(\phi)/\mathcal J_X(\phi),
                         \qquad \phi_0(q)=|q|^{-1}.
$$
分母在正下包络内严格正。按[周期稿 (2)](period.md)，存在一枚支在固定紧环的非负光滑 $f$ 使 $R_X(f)\ne R_X(\phi_0)$。取大对数环，令 $\phi_1$ 在内环等于 $f+\epsilon\phi_0$，在稍大环外等于 $\phi_0$，中间光滑插值并保持正下包络。由[统一截断和逐环连续性](envelope.md#传到实际切线)，可先取环足够大，再取 $\epsilon>0$ 充分小，保持两比值不同。

因此可取光滑紧支的 $\psi(v,\theta)$，使 $1+\psi$ 有严格正下界，$R_X(\phi_1)\ne R_X(\phi_0)$。再在角上用有限三角多项式逼近，在 $v$ 轴上用小方差 Gaussian 卷积。均可在上确界中逼近原函数，故新窗仍保留上述严格性质。此时关于角度只有有限项，关于 $v$ 的函数及其 Fourier 变换均有 Gaussian 尾。沿 $z\in[0,1]$ 用上一节解析性，$R_X(\phi_z)$ 不恒定。故对所有充分小的正 $z$，仍有 $R_X(\phi_z)\ne R_X(\phi_0)$。

## 回到周期函数

对 $L\ge1$ 取
$$
                    \psi_L(v,\theta)=\sum_{m\in\mathbb Z}
                                                \psi(v+mL,\theta).
$$
其 Fourier 系数为 $L^{-1}\widehat\psi_k(2\pi j/L)$，其中 $\psi_k$ 是第 $k$ 个角系数，实线变换不用前因子。因 Gaussian 尾和角系数有限，(1) 的加权绝对和对全部 $L\ge1$ 有共同上盖。先固定充分小的正 $z$，使 $z\psi_L$ 在该范数中小于 $\delta/2$，且上一节的不等号成立。$L\to\infty$ 时，$\psi_L(v,\theta)$ 在紧片趋于 $\psi(v,\theta)$，$\psi_L(v+L/2,\theta)$ 趋于零，两者都有共同上盖。故乘回 $|q|^{-1}$ 的两相位窗在充分大的每个 $L$ 下都有不同的 $R_X$ 值。逐 $L$ 截断 Fourier 和并取有理逼近，可以同时保持此不等号与 (1)。最后按[相位核对](period.md#相位核对)取原格两条子列即证。

**待证。** 即使源的全部径向导数由 (2) 同时控制，也未得到两份原格损失的共同小场比。
