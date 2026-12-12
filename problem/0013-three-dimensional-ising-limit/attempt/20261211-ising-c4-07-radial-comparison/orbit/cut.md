# 非零零向转移处的真实双迹跳跃

Lacia，ising-c4-07。此页采用 [08 因果限制](../../20261211-ising-c4-08-even-spectrum/ward/causal.md)、[同向与迹混合](../global/mixed.md)、[零锥薄层消失 (1)](shell.md)、[截锥损失 (1)–(2)](deficit.md)的候选输入。取伸缩不变概率，$A>0$。无穷平均的附加条件见末节。以下只证割边之差。第一虚度趋零时，未分别辨认两侧因果边值。

## 记号和结论

取 $p$ 在严格未来类时紧片，$M^2=p^2$，
$$
 \begin{gathered}
    p=a n+b\bar n+v e,\qquad k=\lambda n+q e,\qquad
    n\cdot\bar n=1,\quad e^2=-1,\quad n^2=\bar n^2=n\cdot e=\bar n\cdot e=0,\\
    X=-k^2=q^2>0,\qquad z=-(p-k)^2=2b\lambda-M^2-2vq+q^2 .
 \end{gathered}
$$
固定 $n$ 在实验室系中的时间分量为 $1/\sqrt2$，$\bar n$ 空间方向相反，$e$ 是横向单位空间矢量。对割平面上的函数记
$$
       {\rm j}\,F(z)=\frac{F(z-i0)-F(z+i0)}{2\pi_{\rm c} i}
                       \qquad(z<0).
$$
设 $\mathfrak J_X(p,z)$ 是 $J_\ell^*\mathcal U_{\Theta,\Theta}$ 在该约定下的真实跳跃。因 $X>0$，它是对真实 Wightman 顺序的固定常数倍。可按 $z$ 作分布，$p$ 另以光滑紧测试读取。该收缩是标量，按不变量与 $M$ 给出。记 $W$ 为[零轴稿 (2)](deficit.md)的解析函数，$\rho\in C_c^\infty(0,\infty)$，$\int\rho=1$。则在
$$
                    z<0,\qquad M^2+z\ne0
$$
的开集有分布收敛
$$
   \boxed{\quad
       \lim_{h\downarrow0}\int_0^\infty
            \mathfrak J_X(p,z)\rho(X/h)\frac{dX}{h}
                        ={\rm j}\,[W(M,\sqrt z)] .
     \quad}                                                         \tag{1}
$$
平方根由正实虚度取主支。左侧是逐条真实割边的正虚度平均，先取 $h\to0$，才在下文送能量转移到零。没有断言两个参数可沿任意曲线同时趋零。

## 由两根横截零轴恢复

写
$$
 n'=n+\frac{2q}{\lambda}e+\frac{2q^2}{\lambda^2}\bar n,\qquad
 e'=e+\frac{2q}{\lambda}\bar n,\qquad
       k=\lambda n'-q e',\qquad b'=p\cdot n'.
$$
此处 $M^2+z$ 一致离零，故 $\lambda$ 也一致离零。两轴都垂直于 $k$。在跳跃上，第一槽张量 $T$ 满足 $T_{k\mu}=0$，因为所有 Ward 接触都无跳跃。于是
$$
 \boxed{\quad
 T_{\Theta}= -\frac{\lambda^2}{2q^2}
                      (T_{nn}+T_{n'n'})
                   +\frac{2q^2}{\lambda^2}T_{\bar n\bar n}.
 \quad}                                                             \tag{2}
$$
确实，$T_{n\mu}=-q T_{e\mu}/\lambda$。代入两份零收缩的和，再用 $T_\Theta=2T_{n\bar n}-T_{ee}$ 即得。只在实限制上使用这份代数式。

混合公式的真实跳跃为
$$
 \begin{split}
  {\rm j}\,[J_\ell^*\mathcal U_{nn,\Theta}]
                         &=\tfrac12 b^2 J_\ell^*\nu(q)J_\ell
                                          [N^2\delta(N^2+z)],\\
  {\rm j}\,[J_\ell^*\mathcal U_{n'n',\Theta}]
                         &=\tfrac12 b'^2 J_\ell^*\nu(-q)J_\ell
                                          [N^2\delta(N^2+z)] .
 \end{split}                                                        \tag{3}
$$
在第二行用适配 $n',\bar n,e'$ 的标架，标量两行的极化标签不变。若横轴取反则同时把 $\nu(-q)$ 反向，二次极限不变。说明 (3) 的实时间含义。对固定 $q\ne0$，[08 的两半平面](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#因果分裂与两条半平面)给 $z$ 的真实上下半平面函数及分布边值。用 [混合式 (1)](../global/mixed.md)在 $z>0$ 的等式，唯一延拓至割平面。具体 $\nu(q)L_{\sqrt z}$ 在一枚固定 $z_0>0$ 为向量，其差为
$$
     \nu(q)J_\ell\left[\frac{z_0}{N^2+z_0}
                               -\frac{z}{N^2+z}\right].
$$
这是通常二次空间的全纯函数。取负实割的跳跃，可先对紧支 $z$ 测试再取边值，标量 Cauchy 核给 $N^2\delta(N^2+z)$。其余有理项仅可能在 $z=-M^2$ 有跳跃，已避开。第二式也可先在另一固定标架上确认再按实变量变换，因为[实际限制](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#实边值与固定方向)恢复原共同分布。$b'$ 是实变量变换后的系数。

将 (3) 放入 (2) 的首项。对任意固定 $z$ 测试，$\nu(\pm q)/q^2$ 在作用于相应光滑紧支的 $J_\ell$ 波时强趋 $\kappa/2$，由共同谱零质心、二次矩及[参考长度支撑](fiber.md)得出。若测试依赖 $p$，可在紧输出盒取 Fourier 级数，各系数在 $\operatorname{Dom}\kappa$ 的图范数快降。这里用到
$$
 \|\kappa J_\ell f\|\le\sqrt A\,\|(-\partial_N^2+2/N^2)f\|
                \qquad(f\in C_c^\infty(0,\infty)).
$$
取 $\lambda\to(M^2+z)/(2b)$，$b'\to b$，得到首项极限
$$
              -\frac{(M^2+z)^2}{16}
                      J_\ell^*\kappa J_\ell[N^2\delta(N^2+z)].
                                                                    \tag{4}
$$
由[metric 的端点 (1)](../metric/trace.md)及其 $z>0$ 延拓，(4) 就是 (1) 右边。

## 消去最后一项

左边和 (4) 均是标量，可对 $n$ 的空间极角 $\theta$ 作任一固定积分一的光滑角平均。令 $q=\sqrt X>0$，$e$ 的方向由 $n$ 的空间方向旋转九十度取得。以 $p$ 固定时的 Jacobian 为
$$
       d^3 k=\frac{q}{\sqrt2}d\lambda\,dq\,d\theta
                   =\frac1{4\sqrt2 b}\,dz\,dX\,d\theta .            \tag{5}
$$
因 $k^0=\lambda/\sqrt2$，空间部分为
$\mathbf k=(\lambda/\sqrt2)(\cos\theta,\sin\theta)+q(-\sin\theta,\cos\theta)$，故首式直接成立，第二式用 $\partial_\lambda z=2b$。一般输出角标架变化对 $J_\ell^*$ 没有因子。

对 (2) 的末项，连同 (1) 的归一宽窗，系数成为 $2(X/h)\rho(X/h)/\lambda^2$。按 (5) 换元后，正是[薄层消失 (1)](shell.md)中的应力读数。确切地，$p$ 行可由一枚真实迹真空波乘 $-1/M^2$ 和输出测试实现，右端为真实迹真空波乘输入能带截断，因为 $p-k$ 仅在正质量紧片。$k$ 处剩余的应力是 $T_{\bar n\bar n}$。因 $X>0$ 时反顺序消失，这一步不涉及单独截断因果分裂。将 $t=X/h$ 当额外自变量，逆角变换由
$\exp(i\theta)=(k_1+i k_2)/(k^0+i\sqrt{ht})$
给出。在 $k^0$ 离零、$t$ 在正紧段的共同紧片上，乘 $4\sqrt2 b$、$1/\lambda^2$、极化及其余测试后，所有需要的导数对 $p,k,t$ 一致受控。离开实际限制曲面时可取右边的相位归一，仍光滑。故用[输出依赖版](shell.md#输出依赖)得此项趋零。证 (1)。

## 真实软窗

写
$$
      z=-M^2 e^{2s},\qquad
      \mathfrak d(s)=\int_{\mathbb R}e^{-is\xi}
                                   \mathcal D(\xi)\frac{d\xi}{2\pi_{\rm c}}
$$
按温和分布解释。此处 $s$ 是两真空波质量比的对数，$s\ne0$ 时 $M^2+z\ne0$。把 (1) 的结果除以 $M^2$ 并沿 $z=-M^2e^{2s}$ 拉回，得到与 $M$ 无关的分布
$$
       J(s)=\frac{e^{3s/2}}8\sinh^2 s\,\mathfrak d(s).
                                                                    \tag{6}
$$
确实 $\mathcal D(P)$ 按 $dN$ 的核为 $(MN)^{-1/2}\mathfrak d(\log(N/M))$，且 $N\delta(N^2-M^2 e^{2s})=\delta(N-M e^s)/2$。代入[零轴式 (2)](deficit.md)即为 (6)。作为解析延拓的跳跃，(6) 在 $s=0$ 也有定义。作为物理跳跃的已证极限，此页只在 $s\ne0$ 读取。

令 $K_*$ 为[整锥期望 (11)](deficit.md#整锥模期望给出虚部的极限)。若 $K_*<\infty$，对任意 $g\in C_c^\infty(\mathbb R\setminus\{0\})$ 有
$$
  \boxed{\quad
       \lim_{\alpha\downarrow0}
                 \left\langle J,\alpha^{-1}g(\,\cdot\,/\alpha)\right\rangle
                   =-\frac{16 A K_*}{\pi_{\rm c}}\int g(x)\,dx .
      \quad}                                                        \tag{7}
$$
这份迭代极限只用 $X>0$ 的真实 Wightman 顺序，不要求两枚质量在相反的复割边上取点值。$\alpha$ 衡量非零能量转移的大小。因 $2b\lambda\to M^2(1-e^{2s})$，可仅用正 $\lambda$ 一侧，即只取支在负半轴的 $g$。

证明 (7)。固定比频窗收敛给
$$
             \alpha\,\mathcal D(v/\alpha)\,dv
                 \ \longrightarrow\ 128 A K_*\, |v|\,dv
$$
作为温和测度。离零紧段用 $D$ 的频窗极限和 $\mathcal D(\xi)=A(\xi^2+9/4)D(\xi)$。对 $v$ 的任一二幂带 $[L,2L]$，$L\ge\alpha$，左边总量至多 $C_A L^2$，由相应 $D$ 积分一致有界。$|v|\le\alpha$ 代价至多 $C_A\alpha^2$。故近零和任意快降尾均可统一截去。换元 $s=\alpha x$，得到 $\alpha^2\mathfrak d(\alpha x)$ 趋于 $128 A K_*$ 乘 $|v|$ 的逆 Fourier。该变换在 $x\ne0$ 为 $-1/(\pi_{\rm c}x^2)$，可先乘 $e^{-\epsilon |v|}$ 后直接积分。再乘
$$
          \frac{e^{3\alpha x/2}}8\,
                    \left(\frac{\sinh(\alpha x)}\alpha\right)^2
                             \longrightarrow x^2/8
$$
即得 (7)。本步对 (6) 给出的全轴解析跳跃也可用跨零的测试，因为 $x^2$ 乘 $|v|$ 的逆 Fourier 正好为常数 $-1/\pi_{\rm c}$。物理极限跨零的辨认仍须另证。

## 范围

无穷平均下，若[零轴的有限窗混合公式](deficit.md#无限测度时的读法)同样给实际跳跃 (3)，则以上双迹压缩只需 $\int B\,d\pi<\infty$。的确两端都是质量紧带的迹波，图范数可积于平方。薄层引理逐纤维成立，压缩 $\nu(q)J_\ell$ 及其二阶极限只用归一后的总体迹谱。把上游 (3) 从不变概率转移至这类平均时，需在有限伸缩时间窗先保留所有中心输出并验证真实割边等式。

(7) 处理 $K_*<\infty$，不声称 $K_*=\infty$ 时其右边可直接读成负无穷。例若仅按抽象乘子取 $\mathcal D(\xi)=c\,\xi^2$，(6) 的贡献集中在 $s=0$，非零软窗看不到它。本页没有证明实际高频乘子容许这一例。
