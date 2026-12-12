# 三次配准后在二次时间内的第一项损失

采用[分层旧表替换](separate.md)、[系数稿](coefficient.md)、[窄区间漂移](drift.md)和[窗口读数](window.md)及其候选输入。与[有限时间稿](finite.md)不同，本文把时间缩短到 $j\delta^2$ 有界。若只看不放大的最优费用，此时[二次时间曲线](../skeleton/horizon.md)在根比值处是常数一。下文同时解析趋于零的损失和比值方向的变化。

## 公式

假定[首差 (1)](escape.md)中的 $m\ge2,\rho>0$。取两枚固定二值叶强度 $0<\theta_X,\theta_Y\le1$ 满足
$$
                   \lambda\theta_Y/\theta_X=\rho .
$$
例如取 $\theta_X=\tfrac12\min(1,\lambda/\rho)$，再定 $\theta_Y$。当 $\lambda=\rho$ 时两者可取一，直接读真实自旋。从一对叶开始，以强度比 $\delta$ 复制一次，再以强度比 $1+\delta$ 连续复制 $j$ 次得真实表 $E$。每次在不同位置用独立的叶随机数。$\mathfrak J_E^0$ 为[归一微分费用 (1)](separate.md)，其两层磁荷分别除以 $\theta_X,\theta_Y$。置 $\eta=\delta^{m-1}$。

设 $\delta\downarrow0$ 且 $j\delta^2\to t\in[0,\infty)$。用[系数 (1)](coefficient.md)的 $\kappa,\zeta$，考虑一维方程
$$
           dZ_s=\sqrt{\kappa Z_s^2+\zeta/4}\,dW_s,\qquad Z_0=z.
$$
则每个终深可选择实际半径，使
$$
   \boxed{\quad
        \frac{1-\mathfrak J_E^0(1+\eta z,1-\eta z)}{\eta}
                             \longrightarrow E_z|Z_t| .
   \quad}                                                           \tag{1}
$$
对 $z$ 的任一固定紧集收敛一致。这里微分远端先按各层磁荷校准。没有给出在 $o(\eta)$ 误差下把这一项换成有限体窗倾斜的结论。

## 费用下盖，损失上盖

用[分层替换](separate.md)，从第一步起用[比值稿 (3)](ratio.md)的投影下盖。固定费用权 $a,b$，令
$$
      x=(a-b)/(a+b),\qquad z=x/\eta,\qquad
       W=\tfrac12[(1+x)P_X+(1-x)P_Y].
$$
当 $\lambda\theta_Y/\theta_X=\rho$ 时，这个 $x$ 就是该稿临界权差。密度 $P_X,P_Y$ 随当前权而变，$EW=1$。下一步权为 $aP_X,bP_Y$，以 $W$ 乘基准律取期望，记作 $E_*$。$W=0$ 的点可令 $z'=z$。则
$$
         E_* z'=z,\qquad
        W(z'-z)=\frac{1-x^2}{2\eta}(P_X-P_Y).                     \tag{2}
$$
从末步向起点传递费用。因齐次性，除以 $(a+b)/2$ 后每步取的是 $E_*$。第一对叶的归一费用就是 $\min(a,b)$，在上述单位下为 $1-\eta|z|$。所以迭代至种子得
$$
       \mathfrak J_E^0(1+\eta z,1-\eta z)
               \ge 1-\eta E|Z^{\delta}_{j+1}|-o(\eta),
$$
其中 $Z^\delta$ 从 $z$ 出发，按逆序的各步 (2) 更新。加性误差用投影至任意固定足够高阶，或用比值稿的指数误差。所有真实网格误差可对给定有限终深统一压到所需精度。

给定 $p$ 充分大，在全权域有
$$
    \|P_i-1\|_p\le C\delta,\qquad
     \|P_X-P_Y\|_p\le C\delta\eta(1+|z|).
$$
因此对 $r=2,3,4$，
$$
                E_*|z'-z|^r\le C\delta^r(1+|z|)^r .               \tag{3}
$$
在 $W\ge1/2$ 时由 (2) 直接得到。余集用 $|z'-z|\le2/\eta$ 及概率 $O(\delta^p)$，取 $p>4m+4$。由 (2) 的鞅性及四次展开，$E_*[(z')^4]\le z^4+C\delta^2(1+z^4)$。故在有界的二次时间内所有步的四阶矩一致有界。

除去最靠近种子的 $O(\delta^{-1}\log(1/\delta))$ 步外，按[两种混沌的平方 (3)](coefficient.md)，对任意紧 $z$ 区间有
$$
          E_*(z'-z)^2
                  =\delta^2(\kappa z^2+\zeta/4+o(1)).               \tag{4}
$$
这里用 $x=\eta z$。在 (2) 的平方中将分母 $W$ 换成一，由上面的高阶界及 Hölder 给出 $o(\delta^2)$，仍先去掉 $W<1/2$。网格比例和张量可先按 $o(\eta)$ 精度固定。系数 (4) 不依赖叶强度，因为分层报告的两枚平衡方差已分别到达 $\delta/d_X,\delta/d_Y$ 的首阶。被去掉的初始层仍用 (3)，而不能只用未配准的 $O(\delta)$ 密度误差再除以 $\eta$。

为核对扩散极限，固定 $\epsilon>0$，取 $u(t,z)=E_z\sqrt{\epsilon^2+Z_t^2}$。它满足 $u_t=(\kappa z^2+\zeta/4)u_{zz}/2$，有限时间内前三、四阶空间导数有一致上盖。系数线性增长且一阶以上导数有界，按[窗口稿 (2)](window.md)的初值变分论证，导数的固定矩上盖与起点无关。用方程得二阶时间导数由 $C_\epsilon(1+|z|^4)$ 上盖。对各步的剩余时间用这一函数作 Taylor 展开。一次项由 (2) 消去，三阶余项按 (3) 求和为 $O_\epsilon(\delta)$，时间二阶余项为 $O_\epsilon(\delta^2)$。二次项在固定紧集内用 (4)，在 $|z|>K$ 时用 (3) 和四阶矩，总期望误差至多 $C_\epsilon/K^2$。首批未达平衡的步骤只损 $O_\epsilon(\delta\log(1/\delta))$。依次送小 $\delta$、大 $K$ 和小 $\epsilon$，得 $E|Z^\delta_{j+1}|\to E_z|Z_t|$。这证明 (1) 的上极限。

## 任意短的临界预热

反向只需 $t>0$。按叶表取父读数 $V$ 为叶和的平均除以 $2\rho\theta_X$，于是
$$
        \rho\ell_X(V)=\lambda\ell_Y(V)=1/2 .
$$
[窗口稿](window.md)中的父质量就是一，$z_0=0$。常权复制、磁荷投影及二阶矩结论对叶表适用，按[规则复制](../skeleton/fisher.md#同一规则表上的历史分解)先把私有叶随机数也纳入固定旧读数，联合中心极限中只改变真实旧协方差。初始 $q=\delta$ 后仍有 $O(1/\delta)$ 的两层投影平方上盖。这里叶本身是测量输入，不能在实际允许函数中把它先换成条件均值。

要实现任意短的正时间，需要把窗口稿的第一段缩短。给定小的固定 $b_*>0$，将该稿的粗分裂改用
$$
           N=\lceil b_*/\delta\rceil,\qquad
             \zeta_r=\xi b_*\eta\,\psi_r/N .
$$
$\xi$ 可先定充分小，与 $b_*$ 无关。由[首差稿 (3)–(5)](escape.md)，整个段内的比值变化为 $O(\xi b_*\eta)$，故探针的有效向量范数仍为 $\asymp\eta$。$\zeta_r/\delta$ 至多是 $C\xi\eta$，组合系数及相邻差的估计保持。固定 $b_*$ 后有 $N\sqrt\delta\ge1$ 和 $\delta N^2\to\infty$，两层投影平方的估计及段末预算恢复也保持。余弦分配给出的两枚辅助读数具有 $c b_*\eta$ 至 $C b_*\eta$ 的偏差。所以在[窗口稿 (4)](window.md)的 $(w,r)$ 单位下，辅助矩阵的逆至多为 $C/b_*$。这段只用 $b_*^2+o(1)$ 的二次时间。

## 固定参数的输出

在所需的任意固定 $z$ 区间上，使用[窗口稿 (2)–(4)](window.md)以及上述短预热。对每个固定 $b_*$ 可取任意充分小的 $\sigma>0$，使初始平滑曲线用两辅助读数形成。所有后续校准的常数可先依赖 $b_*$。给定二次时间 $t$，取 $b_*^2<t$。额外常权校准只用 $O(1/\delta)$ 步，故剩余的二次时间趋于 $t-b_*^2$。在该段末输出参数为 $z$ 的候选读数，乘回 $2\rho\theta_X$，取其私有随机数平均。由[窗口目标 (4)](window.md)，它在 (1) 两权下达到的费用是
$$
 \begin{aligned}
 (1+\eta z)(w-\eta r)+(1-\eta z)(1-w-\eta r)
         &=1-\eta[\,2r+z(1-2w)\,]\\
         &=1-\eta c_n F(n\delta^2,z).
 \end{aligned}
$$
因此 (1) 的下极限至少为
$$
        (1-\tau)\,E_z\sqrt{\widetilde Z_{t-b_*^2}^2+\sigma^2},
$$
其中 $\widetilde Z$ 的扩散系数按窗口稿乘 $\sqrt{\gamma}\chi$。使截断区间扩张、$\gamma\uparrow1$，再令 $\tau,b_*,\sigma$ 趋于零，即得反向。具体可先确定任意精度下的这些参数和有限时间，最后才选小 $\delta$。截断扩散与原扩散在有界时间的二阶上确界由线性增长系数统一控制，两者在未经截断的区域可用同一布朗运动比较。故去掉截断对一次矩没有问题。

以上所有候选读数在终深固定后只需精度 $o(\eta)$，可在实施[分层投影](separate.md)的同一批中心上完成。两权代入后，归一损失关于 $z$ 有统一 Lipschitz 上盖，由 (1) 的费用类定义直接得到。在任意紧集上取有限网再对角选择，得 (1) 的紧集一致收敛。若 $t=0$，反向直接用种子费用的逐权上盖 $\min(1+\eta z,1-\eta z)$。

## 两个时间端点

从 $z=0$ 出发，方程在小时间有
$$
              E_0|Z_t|\sim \sqrt{\zeta t/(2\pi)}
                                     \quad(t\downarrow0).
$$
事实上以同一布朗运动与 $\sqrt{\zeta}\,W_t/2$ 比较，按 Itô 等距及 $E_0 Z_s^2=O(s)$，二范数误差为 $O(t)$。长时间则对固定 $z$ 有
$$
              E_z|Z_t|=\Lambda_* t+O_z(1).
$$
用[窗口稿](window.md)中 $P''=2\Lambda_*/v$ 的偶函数，$E_zP(Z_t)=P(z)+\Lambda_*t$，而 $0\le |y|-P(y)\le C(1+\log(1+|y|))$。最后这项期望一致有界。对 $0<p<1$，取 $V(y)=(1+y^2)^{p/2}$，直接求导有 $v V''/2\le C-cV$，因为大 $|y|$ 时 $V''$ 的首项为 $p(p-1)|y|^{p-2}$。由 Itô 公式及 Gronwall，$\sup_t E_z V(Z_t)<\infty$，即得。
