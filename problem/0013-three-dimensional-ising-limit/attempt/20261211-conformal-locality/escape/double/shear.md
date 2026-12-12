# 零动量剪切计算双迹系数

沿用[双迹分尺度 (1)–(5)](sum.md)、[局部平移 (2)](../../local/translation.md#一阶公式)及上游。在[双迹式 (1)](ward.md)的条件下，以 $\mu_j$ 表 $\mathrm{Beta}(5/2,5/2)$ 关于 $1/2$ 的 $j$ 次中心矩，记
$$
      \mathcal B_X=\int_0^\infty t^4 b_X(t)dt,\qquad
               c=\frac{\Delta\mathcal B_X}{8 C_{T,Q}} .
$$
积分有限，因 $2a>1$。则
$$
      \boxed{\quad
          \lim_{r\downarrow0}\frac{J_\ell(r)}{r^{\ell+1}K(r)}
                      =4c(\ell-1)\mu_{\ell-2}
                            \qquad(\ell=2,4,\ldots).
      \quad}                                                        \tag{1}
$$

## 把导数移到调和权上

取 $\chi_{\rho,R}(x)$ 在 $|x|\le\rho$ 和 $|x|\ge2R$ 消失，$2\rho<|x|<R$ 上为一，内外均按同一固定光滑径向截断放缩。写各自的积分极限为 $\rho\downarrow0,\ R\to\infty$。有
$$
 \begin{aligned}
  &\iint P_\ell(x,u)\langle\Theta(x)\Theta(u) A_\ell(e)\rangle\,d^3x\,d^3u\\
  &\qquad=(\ell-1)!\iint (z\cdot(u-x))^2
                   \langle\Theta(x)\Theta(u) T_{ee}(0)\rangle\,d^3x\,d^3u .
 \end{aligned}                                                       \tag{2}
$$
先对两半径分别加 $\chi_{\rho,R}$。与上页相同，按同时转动及 $z^2=0$，与 $e$ 的配对已取纯 $\ell$ 次谐波。因此可将 $A_\ell(e)$ 的球谐投影去掉。点导数按平移不变性换成 $[-e\cdot(\partial_x+\partial_u)]^{\ell-2}$，再分部。双迹相互距离只在分离区读取，可临时在 $|x-u|$ 极小处截去；同时平移不对这个截断求导，在固定 $\rho,R$ 下由 $|x-u|^2$ 及 $5-2d_0>0$ 去掉。$P_\ell$ 上的 $\ell-2$ 次同时导数为
$$
       (e\cdot(\partial_x+\partial_u))^{\ell-2}P_\ell
                       =(\ell-1)!(z\cdot(u-x))^2 .
$$
这里 $z\cdot e=1$。余项至少一次导数打在两半径截断上。

验证余项有上页相同的可和支配。对 $|x|\asymp|u|\asymp V$，同时导数不损失相对距离平方，权至多 $C|u-x|^2$，故用[同阶段](sum.md#两迹半径同阶)中 $\ell=2$ 的估计。对 $|x|\asymp v\ll V\asymp|u|$，逐项写剩下的调和幂为 $(z\cdot x)^j(z\cdot u)^k$，落在两份截断上的导数数目为 $m,n$。则模的上盖为 $C v^{j-m}V^{k-n}$，$j-m+k-n=2$。外端的角权是纯 $k$ 次乘次数至多 $n$ 的多项式，只含 $k'\ge\max(0,k-n)$。因此可用[分尺度 (2)](sum.md#角动量和径向幂)，取 $k'$ 对应的增益，上界再放宽为形式上把 $k'$ 换成 $k-n$ 的三行。内端用 $T(0)$ 在半径 $v$ 上的 $C v^{-3}$。于是恰得[分尺度 (4)](sum.md#两迹半径相差大)的可和上盖，大半径上甚至更小。交换两点同理。导数截断项在每个固定正半径对上消失，故 (2) 成立。

## 应力零动量

在 (2) 右侧用 $A=ee^\top-I/3$ 把 $T_{ee}$ 换为 $T:A$，因为纯迹部分对两个方向同时转动后与 $(z\cdot(u-x))^2$ 配对为零。在正距离 $h\ne0$，有
$$
   \lim_{\rho\downarrow0,\ R\to\infty}\int
     \chi_{\rho,R}(p)\chi_{\rho,R}(p-h)
        \langle (T(p):A)\Theta(0)\Theta(h)\rangle\,d^3p
                = (Ah)\cdot\nabla_h b_X(|h|).
                                                                    \tag{3}
$$
收敛在 $h$ 的分离紧集上一致。这是只用平移 Ward 的剪切式。

确实，取速度 $A p$，在大半径 $R$ 外平滑截断，并减去两枚分别以 $0,h$ 为心、以 $\rho$ 为半径的线性项，使在两处分别恒为 $0,Ah$。固定截断下，对两份点迹用半径小于 $\rho$ 固定倍的壳代表。由局部平移式右端恰是 (3) 右端。大环的导数项由固定双迹读数与远应力的偶混合给 $O_h(R^{-2\alpha})$。外截断取两份之积与单份的区别也只在大环。两枚小环的导数项分别为一份以 $\rho$ 为单位有界的应力窗与中心迹的乘积，按 $A$ 变换为翻号偶的自旋二极张量。与固定远端的配对由[分尺度 (2)](sum.md#角动量和径向幂)给 $C_h\rho^{3-\epsilon-d_0}$。指数为 $a-\epsilon>0$。这说明在两迹处没有留下剪切接触，在 $\rho,R$ 限制内的常梯度项正是 (3) 左侧。

## 交换相对距离和两半径截断

在 (2) 右端令 $h=u-x,\ p=-x$，以便使用 (3)。为只在分离紧段上先取该极限，可在两半径截断外再乘一份 $\chi_{\lambda,L}(h)$。说明它可独立放开。

同阶段用绝对值估计，完全不受影响。在 $|x|\asymp v\ll V\asymp|u|$ 上，把新截断按 $x$ 在 $u$ 的位置 Taylor 展开至二次。第 $n=0,1,2$ 项的大小至多 $C(v/V)^n$，在 $u$ 的角次数至多 $n$。乘上 $(z\cdot x)^j(z\cdot u)^k$，$j+k=2$ 后，外端最低次数仍为至少 $k-n$。如 (2) 的分部余项，得到同一可和上盖。三阶余项为 $O((v/V)^3)$，不用角增益便已足够。确实 $k\le2$，$3\ge k+1$，而小端和大端分别只需 $k+1-\epsilon,k+\eta$ 的幂。这个证明允许各截断互相独立地取极限。故可先取 (3) 再去除 $h$ 的截断。

于是 (2) 右侧除以 $(\ell-1)!$ 后是
$$
   \int (z\cdot h)^2 (Ah)\cdot\nabla_h b_X(|h|)\,d^3h
       =\frac{8\pi}{15}\int_0^\infty t^5 b_X'(t)dt
       =-\frac{8\pi}{3}\mathcal B_X .
$$
第一步用球面四次矩、$\operatorname{tr}A=0$ 和 $z^\top A z=1$。最后用 $b_X$ 单调及 $t^5 b_X(t)\to0$ 在两端成立。代入[分尺度 (1)](sum.md)和 $c_\ell=-3\Delta\,\mu_{\ell-2}/(8\pi C_{T,Q}(\ell-2)!)$ 得 (1)。
