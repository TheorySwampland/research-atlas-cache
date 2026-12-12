# 移动谱带中未加热的磁点与两岸之差

固定原模型的一枚实际切线，在 t16v [平均空间 (1)–(3)][space]、[双侧输入 (1)–(6)][inner]、[多项式族 (1)–(6)][pencil]、[四支反向 (1)–(6)][return]的输出空间 $\mathcal O$ 上工作，保留其全部候选前提。另用 t16w [磁质量累计 (1)][mass]。与 t16v [低频延迟 (1)][delay]比较，本页对未乘正质量幂、未加热、也不在普通输入空间中的磁点给出两侧关系。上半面参数不限于虚轴，最后同一参数下的平方恒等式见[磁点的损失](deficit.md)。

## 记号与上盖

$m=j=0$ 的磁角行质量测度记为 $d\nu=2\pi d\rho_X$，$\Phi$ 为该行的常数一。内部质量算子记为 $M$，置
$$
     h(L)=\sqrt{K_X(1/L)/L},\qquad
     \delta_-=\alpha-1/2,\quad\delta_+=\beta-1/2 .
$$
于是 $\|\mathbf1_{M\le L}\Phi\|\asymp h(L)$ 且 $u\ge v>0$ 时
$$
        c(u/v)^{\delta_-}\le h(u)/h(v)
                   \le C(u/v)^{\delta_+},\qquad
          0<\delta_-\le\delta_+<1/4 .
$$
用 t16v 的 $U(z):\mathcal I\to\mathcal O$ 和闭型
$$
     H_0(z)=H_0(0)+z B+z^2\tau_0,\qquad
     \mathcal V=\operatorname{Dom}\sqrt{H_0(0)} .
$$
$U$ 是上半面全纯收缩，实边为等距。角频率和 $\Phi$ 的位置总按[双侧稿 (2)][inner]，其中这行 $T(r)=1$。

记
$$
      A(z)=U(z)\Phi\quad(\Im z>0),
\qquad
      A(r)=U(r)\Phi\quad(r\in\mathbb R\text{ 几乎处处}) .
$$
两式先在 $\mathcal V^*$ 用质量截断的极限解释。它们存在，且
$$
                  \|A(z)\|_{\mathcal V^*}
                                \le C h(1+|z|^2) .                  \tag{1}
$$
此式包括实边。以下内积右线性，型配对在没有歧义时沿用同一记号。

说明 (1)。由 $H_0(x)\ge0$ 于全部实 $x$，$0\le\tau_0\le1$，判别式和极化给
$$
    |B[u,v]|\le C\big(\|u\|_{\mathcal V}\|v\|
                                      +\|v\|_{\mathcal V}\|u\|\big).
$$
可先以 $\epsilon\|u\|_{\mathcal V}^2+\epsilon^{-1}\|u\|^2$ 上盖对角，按该图极化再优化 $\epsilon$。对支在 $M\in[L,2L]$ 的输入 $f$，
$$
 \|\sqrt{H_0(0)}\,U(z)f\|
                 \le C(\sqrt L+|z|)\|f\| .                          \tag{2}
$$
这是[多项式族 (4)][pencil]的 $H_0(z)$ 等式取实部，用
$\Re H_0(z)=H_0(\Re z)-(\Im z)^2\tau_0$ 和该稿的实参数型比较。若 $L\ge1+|z|^2$，代
$$
            U(z)f=(H_0(z)-z^2)U(z)M^{-1}f
$$
到 $\mathcal V^*$ 读，由 (2) 有
$\|U(z)f\|_{\mathcal V^*}\le C(1+|z|)\|f\|/\sqrt L$。故从 $1+|z|^2$ 起的二幂质量壳可和，低端用普通范数，得 (1)。对角零的非紧质量低端按二幂段或用 (2) 的 $M\le L$ 版本去截断。截断极限局部一致且给上半面全纯函数。有限质量输入在实边的普通强极限也是 $\mathcal V$ 弱极限，因为 (2) 保界。故上述实边也是分布边值。

## 第二组半波留下的普通向量

沿用[四支稿 (1)–(2)][return]。实 $r\ne0$ 取下半面开方，置
$$
  B_s(r)=\frac{k_{\psi_s}(r)}{\sqrt{2r}}
       =U(r)e^{-s(r^2+M)}\Phi+Y_s(r),\qquad s>0 .
$$
这里 $Y_s$ 来自 $\pm\sqrt{E+M}$ 两支。由该稿的收缩及角零变量换元，有
$$
 \begin{gathered}
      Y(r)=\lim_{s\downarrow0}Y_s(r),\qquad
        \|Y_s(r)\|,\ \|Y(r)\|\le C h(r^2),\\
      U(r)^*Y(r)=0,\qquad
      \mathbf1_{\{r^2/2\le H_0(r)\le r^2\}}Y(r)=Y(r) .
 \end{gathered}                                                     \tag{3}
$$
确实输入为 $\mathbf1_{0<2M<r^2}e^{-s(r^2-M)}\Phi$，在每个固定 $r$ 是普通向量，负半轴可将模一因子吸收到收缩中。这些收缩按 $r$ 分解，由 $S_u$ 交织即可，不需它们为满等距。特别
$\|\sqrt{H_0(0)}Y(r)\|\le C|r|\|Y(r)\|$。$B_s$ 在温和分布中趋于
$$
                             B_0(r)=A(r)+Y(r).
$$
用第一节在各质量壳上的同一支配和 (3) 即可。

$\widehat{B_0}$ 支在 $(-\infty,0]$。事实上对任意 $b>0$，[四支稿 (3)、(5) 前][return]给 $\widehat k_{\psi_s}$ 在 $p>b$ 的二次尾趋零，因 $s$ 的任意固定负幂均被 $e^{-b^2/(4s)}$ 压掉。因此 $\sqrt{2r}\,B_0(r)$ 的 Fourier 支撑在非正半轴。先乘 $(2r-2i\epsilon)^{-1/2}$，它在实轴是下半面有界乘子，可用负半轴上的指数衰减积分逐项作用于温和分布。再令 $\epsilon\downarrow0$，与 $\sqrt{2r}$ 的乘积模至多一，(1)、(3) 保证支配收敛。故得到所称支撑。这里无需令热波范数在除以 $\sqrt{2r}$ 后一致有界。

## 只差一份常数

定义上、下两个开半面上的普通向量
$$
      W(z)=-\frac1{2\pi i}\int_{\mathbb R}
                  \left(\frac1{t-z}-\frac1t\right)Y(t)\,dt .
                                                                    \tag{4}
$$
可在普通范数中绝对积分，因为零端有 $h(t^2)=O(|t|^{2\delta_-})$，无穷端有 $O(|t|^{2\delta_+})$。边值 $W_+,W_-$ 之差为 $-Y$，各有对应半轴的 Fourier 支撑。具体可先把 $Y$ 截到紧环，在 $L^2$ 的上、下半轴 Fourier 投影下读取 Cauchy 积分，再减去同一常数。在 $R<|x|<2R$ 的边值上有
$$
       \|W_\pm\|_{L^2(R<|x|<2R;\mathcal O)}
                                      \le C\sqrt R\, h(R^2).
$$
在 $R/2\le|t|\le4R$ 上用 Fourier 投影收缩和被减常数的普通上盖，其余两段按绝对值估计。这些界对截断一致，各紧环上的边值在去截断时强收敛，故也给全轴的温和分布结论。$\Im z$ 与 $|z|$ 可比时同理有 $\|W(z)\|\le C h(|z|^2)$，常数可依赖所取角区。

由边值关系，$A-W_+=B_0-W_-$ 在 $\mathcal V^*$ 中相等，前者 Fourier 支在非负半轴，后者支在非正半轴。因而是多项式。由 (1)、(3) 和环带上盖，这个多项式只可能为常数 $\omega\in\mathcal V^*$。于是
$$
  \boxed{\qquad
       A(z)=\omega+W(z)\quad(\Im z>0),\qquad
       B_0(z)=\omega+W(z)\quad(\Im z<0).
           \qquad}                                                   \tag{5}
$$
第二式定义下半面延拓。第一式的内点身份由上半面边值唯一性，或先在两项同除 $(z+i)^2$ 后取 Hardy 边值。为核对后续配对，$W(z)/(z+i)$ 在上半面、$W(z)/(z-i)$ 在下半面分别属向量 $H^2$。例如上侧在 (4) 中把 $(t-z)^{-1}$ 与 $(z+i)^{-1}$ 部分分式拆开，得到 $Y(t)/(t+i)$ 的 Cauchy 投影，再加一份普通常数乘 $(z+i)^{-1}$。由 $2\delta_+<1/2$ 原像二次可积，普通常数用被减项与 $1/(t+i)$ 合并即可。下侧同理。

因 $U(r)^*Y(r)=0$，还有对任意有限正紧质量和角行上的 $f$，
$$
         \boxed{\qquad
             \langle U(z) f,B_0(\bar z)\rangle=\langle f,\Phi\rangle
                                      \quad(\Im z>0).
                 \qquad}                                           \tag{6}
$$
其两端在 $\bar z$ 取下半面全纯，边值由 (1)–(3)、(5) 及 $U(r)$ 等距即得。边值配对时 (2) 保证第一槽在 $\mathcal V$ 有界而弱收敛，第二槽是常数加局部 $L^2$ 强边值。乘适当的 $(\bar z-i)^{-N}$ 后可直接用下半面 Hardy 唯一性。这里第一槽的 $\mathcal V$ 全纯性沿用[多项式族的域证明][pencil]。

[space]: ../../20261211-tangent-uniqueness/shell/arrival/space.md
[inner]: ../../20261211-tangent-uniqueness/shell/arrival/inner.md
[pencil]: ../../20261211-tangent-uniqueness/shell/arrival/pencil.md
[return]: ../../20261211-tangent-uniqueness/shell/arrival/return.md
[delay]: ../../20261211-tangent-uniqueness/shell/arrival/delay.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
