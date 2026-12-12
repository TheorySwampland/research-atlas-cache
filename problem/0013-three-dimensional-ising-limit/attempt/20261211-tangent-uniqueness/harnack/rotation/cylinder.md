# 贴面磁柱函数上的法向位置乘法

在[转动投影](projection.md)、[单磁余项 (1)–(4)、(7)–(8)](magnetic.md)、[角向算子 (6)–(7)](flux.md)上工作。另用 c4-03 [单磁分环 (7)](../../../20261211-ising-c4-03-even-channel/plane/strong.md)、c4-05 [单梯度换元 (3)](../../../20261211-ising-c4-05/energy/rank.md)、[能量高矩 (5)](../../../20261211-ising-c4-05/energy/measure.md)及其输入。以下为候选数学推导。

令 $f$ 是梯度及 Hessian 有界的 $C^2$ 实位置权，或任意有限份这类权和仿射绝对值 $|a\cdot y+b|$ 的线性组合，特别包括到交线的距离。设 $\phi_1,\ldots,\phi_n$ 是实光滑紧支面窗，令
$$
   m_j=m_h(\phi_j)=E[X_h(\phi_j)\mid\xi],\qquad
   n_j=m_h(f\phi_j),\qquad m=(m_j)_j .
$$
固定 $h>0$，面磁窗乘 Lipschitz 权也可先取有界正高度壳代表。取 $C^2$ 实函数 $\Psi$，一、二阶导数有界。则
$$
 \boxed{\quad
    f D\Psi(m)-\sum_j\Psi_j(m) D n_j\longrightarrow0
                      \quad\text{于联合闭型域 }\mathscr V.\quad}          \tag{1}
$$
特别对真角向生成元 $L_\ell$，在 $f(y)=\operatorname{dist}(y,\ell)$ 时有二次空间的强结论
$$
 \boxed{\quad
  L_\ell\Psi(m)-
       \left(\sum_j\Psi_j(m)A n_j-
         \sum_{jk}\Psi_{jk}(m)\int D n_j D m_k\,dM\right)
                       \longrightarrow0\quad\text{于 }L^2(\pi).
         \quad}                                                         \tag{2}
$$
等式控制的是两份可能很大的二次向量之差，不把原始面磁窗本身放入 $L_\ell$ 的域。

## 单端散度

暂取一枚窗 $\phi$，$B_h[\phi]=D m_h(\phi)$，$W_{h,f}=f B_h[\phi]-B_h[f\phi]$。写 $g(h)^2$ 为距离 $h$ 的磁二点，$g(h)\lesssim h^{-\beta}$，$\beta<3/4$。有
$$
 \begin{split}
      \|W_{h,f}\|_{L^2(\mu)}&\le C h^{3/2-\beta}(1+|\log h|),\\
      \|\delta W_{h,f}\|_2
         &=\|L_f m_h(\phi)-A m_h(f\phi)\|_2
                     \le C h^{1-\beta}.
 \end{split}                                                           \tag{3}
$$
第一式同[单磁稿 (3)](magnetic.md)，只用 Lipschitz 性。$\delta=D^*$。为证第二式，先在每枚磁点 $x$ 作一阶展开
$$
     f(y)=f(x)+\nabla f(x)\cdot(y-x)+R_x(y).
$$
仿射项对 $u_{X(x,h)}$ 的通量恰为 $f(x) A u_{X(x,h)}+h\nabla f(x)\cdot\partial_x u_{X(x,h)}$，由刚体公式。按 $\phi(x)$ 积分，第二项可水平分部积分。$\operatorname{div}(\phi\nabla f)$ 有有限总变差，包括每条折线上的跳量，点预测二次上盖 $C g(h)$，故费用 $O(h g(h))$。

若一份权 $q_d$ 支于距 $x$ 约 $d\gg h$ 的二幂环带，记 $B_d=\|q_d\|_\infty+d\operatorname{Lip}(q_d)$，由[单磁分环 (7)](../../../20261211-ising-c4-03-even-channel/plane/strong.md)的同一估计，
$$
            \|L_{q_d}u_{X(x,h)}\|_2
                    \le C g(h)(B_d/d)(h/d)^{3/2}.
$$
该证明亦适用于法向分量，详见[通量稿 (2)–(4)](flux.md)。半宽 $O(h)$ 的首片用上式的 $d\asymp h$ 版本，由 t13t 的[贴面通量 (2)](../../../20261211-conformal-locality/choice/comparison/flux.md)。光滑化后可保留 Lipschitz 界。对 $C^2$ 部分 $R_x$ 的各环有 $B_d\le C d^2$，从 $h$ 向外求和至多 $C h g(h)$。对一份仿射绝对值，记 $l(x)$ 为到折线距离。余项只在 $d\gtrsim l(x)$ 的片内出现，$B_d\le Cd$，故逐点支付 $C g(h)\min(1,(h/l(x))^{3/2})$。在固定紧集对 $x$ 积分仍为 $O(h g(h))$。固定 $h$ 时以上各通量可用正高度共同小壳与有限分割来积分，远环估计给可和尾，证 (3)。

另一方面，由投影公式和 $d D m_h(f\phi)=0$，
$$
       d W_{h,f}(y,z)=(f(y)-f(z)) c_{X_h(\phi)}(y,z) .
$$
故[单磁稿 (2)](magnetic.md)使其平方积分趋零。结合 (3) 和闭型的范数分解，(1) 已对单一线性函数成立。

## 一张面上的梯度范数

任取固定 $2\le s<\infty$，有
$$
     \left\|\left(\int (1+|y|^2)|B_h[\phi]\!(y)|^2 M(dy)
                   \right)^{1/2}\right\|_{L^s(\pi)}
                         \le C_s h^{1/2-\beta}.                      \tag{4}
$$
也允许 $\phi$ 换成 $f\phi$，可用非负光滑窗上盖绝对值。先在固定紧集用 $O(h^{-2})$ 枚半宽 $h$ 方片。对每片内的 $y$，用[单磁稿 (7) 的证明](magnetic.md)，将 $\phi$ 按距片心 $o$ 的二幂环带拆开，得逐记录
$$
                 |B_h[\phi]\!(y)|\le C h^2 g(h) B_h^o(y),
$$
$B_h^o$ 是该片尺度的正参考梯度。近处磁点用清洁 Harnack 及面积 $O(h^2)$，远端环带费用为 $C d^2 g(h)(h/d)^{2p}$，$p>1$。每片 $\int(B_h^o)^2 dM$ 的 $s/2$ 阶范数至多 $C_s/h$，由尺度换元和局部高矩。对平方和先用三角不等式即得紧集部分。远处半径 $R\gg1$ 的二幂环上，[单磁稿 (8)](magnetic.md)给两梯度的比至多 $C h^{p-\beta}R^{-p}$。按当地参考及质量高矩，每环支付至多 $C_s h^{2p-2\beta}R^{1-2p}$，故可和。

记 $\|v\|_M=(\int |v|^2dM)^{1/2}$。由 (3) 第一式与 (4) 对任意大 $s$ 的上盖插值得
$$
       \|\,\|W_{h,f}\|_M\,\|_{L^4(\pi)}
              \le C_\epsilon h^{1-\beta-\epsilon},\qquad
       \|\,\|W_{h,f}\|_M\,\|B_h[\psi]\|_M\,\|_{L^2(\pi)}
              \le C_{\epsilon,\psi}h^{3/2-2\beta-\epsilon} .          \tag{5}
$$
$\epsilon>0$ 任意。第二个指数可取严格正，使用 $\beta<3/4$。

## 非线性测试

把 (1) 左边写成 $\sum_j\Psi_j(m) W_{h,f}^{(j)}$。对每项 $aW$ 有
$$
  \delta(aW)=a\delta W-\int D a\,W\,dM,\qquad
  d(aW)(y,z)=a\,dW(y,z)+D_z a\,W(y)-D_y a\,W(z).
$$
在固定 $h$ 上可先对光滑函数、紧支位置权用域内乘积法则。无界 $f$ 先作平滑截断，按[投影稿 (3)](projection.md)在联合型中取极限。乘 $D a$ 的两项可由 (4) 控制，远环的四阶尾同样趋零。固定 $h$ 的各个 $m_j$ 可用一致有界预测表示，故只需在其有界值域上作 $C^2$ 逼近。上述两式在此极限中保持。带 $a$ 的主项已由单端收敛趋零，余项由 (5) 趋零，证 (1)。取散度并用[角向算子 (7)](flux.md)得到 (2)。

此处保留的二阶项由同面梯度的乘积给出。即使每一枚输入窗的转动余项趋零，任意多窗的输入仍需先按 (1) 作位置乘法；这没有把[质量逆波 (7)](projection.md)中的序列替换成一枚固定磁柱函数。
