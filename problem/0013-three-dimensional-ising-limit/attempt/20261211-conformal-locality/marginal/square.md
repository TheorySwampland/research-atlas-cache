# 真长度二次权下的中心质量

Lacia。取[质心窄窗半阶图 (1)](wide.md)的模型、记号、候选前提及 02 [联合图 (1)][feedback]、[抛物线槽 (2) 后的取极限][circle]。后一稿只借用取极限到 $g=x^2$ 的导子计算，**不用**其径向约化假设及其 (3) 的零式。$u$ 是指定的固定阶预解波，$P_t=p([-t,t])$，$Q=\Lambda^2$。记
$$
                 \lambda_*=\frac{\delta_-}{2+\delta_-},
       \qquad \gamma_*=\frac{1+\delta_-}{2+\delta_-}
                        =\frac12+\frac{\lambda_*}{2}.
$$
则对任意 $\lambda<\lambda_*,\ \gamma<\gamma_*$，所有切线、$0<t\le1$ 有
$$
       \boxed{\qquad
              E P_t\lesssim_\lambda t^\lambda,\qquad
              E(QP_t)\lesssim_\gamma t^\gamma .
              \qquad}                                              \tag{1}
$$
第二式的指数可以严格大于 $1/2$，这里不能换成 $E P_t=O(t^\gamma)$。

## 读出一个差

取实偶非负 Schwartz 函数 $h$，$\int h=1$，在 $[-1,1]$ 上严格为正，$\widehat h$ 光滑紧支。取实偶 Schwartz 的 $k$ 使 $\widehat k$ 是零附近为一的光滑紧窗。大常数 $D_0>2$，$k_{D_0}(y)=k(y/D_0)/D_0$。置
$$
       g(y)=\int_{-\infty}^y (h-h*k_{D_0})(s)\,ds ,
                 \qquad f_t(x)=t\,g(x/t).
$$
$g$ 是 Fourier 支撑紧且离零的 Schwartz 函数。$h*k_{D_0}$ 的模至多 $C_N D_0^{-1}(1+|y|/D_0)^{-N}$，$C_N$ 不随 $D_0$ 变。

按[抛物线四次权 (4)](parabola.md)的混合式，这次只取 $G(f_t)$ 与 $Q$ 两槽，先以二阶矩的平滑紧截断代 $Q$，把 $\mathcal J$ 留在 $G(f_t)u$ 上，得到
$$
   E\big[Q p(f_t')+p(x^2 f_t'-2x f_t)\big]
                =2\Re\langle \mathcal J G(f_t)u, Q u\rangle .      \tag{2}
$$
右端先按质量一阶图对偶，$G(f_t)u$ 有 02 任意横窗的图。截断收敛来自质量型和二阶矩支配，和所引抛物线槽证明相同。对 $j>1$ 还可对 $(M^2+z)u$ 用普通范数。左端不见 $p(x)$ 项因为质心为零。由共同谱截断，(2) 的配对也可将 $|\mathcal J|^{1/2-e}$ 移到 $Qu$，留下 $1/2+e$ 和有号因子在第一槽。后槽用 02 [环带迭代 (1)][feedback]，前槽用半阶图稿 (1) 取 $L=1/t$。因此
$$
       |E[Qp(f_t')]| \le C_{\epsilon,D_0}
                      \big(t^2+t^{1/2-\epsilon}a_{1/t}^{1-\epsilon}\big)
                                               \qquad(t\le1/2).      \tag{3}
$$
$t^2$ 只来自两个固定的有界加权窗。

## 两个指数一起提高

若已知 $E P_t\le C t^\lambda$，$0\le\lambda<1$，则 $a_{1/t}\lesssim t^{\lambda/2}$，只需对半阶稿中的尾权按二幂段求和。令 $W(t)=E(QP_t)$。由 $h$ 的正下盖及 (3)，对任意 $\gamma<(1+\lambda)/2$，
$$
       W(t)\le C_{\gamma,D_0}t^\gamma
              + C D_0^{-1}\sum_{i\ge0}2^{-3i} W(2^{i+1}D_0t).
                                                                    \tag{4}
$$
$C$ 不依赖 $D_0$，取足够大的固定 $D_0$ 便使 $t^{-\gamma}$ 加权后的第二项系数和小于一半。先在 $t\ge t_0>0$ 上取加权上确界，$t\ge1/2$ 用 $EQ$，再送 $t_0\downarrow0$。故 $W(t)\lesssim t^\gamma$。

由[中心小窗 (3)](center.md)证明中同一短长度上盖，取 $s\le1$ 有
$$
              E P_t\le C s^{2\delta_-}+s^{-2} W(t).
$$
此处 $j=1$ 的上盖亦适用，二幂质量求和只需 $2j>2\delta_+$。取 $s=t^{\gamma/(2+2\delta_-)}$ 得新指数 $\gamma\delta_-/(1+\delta_-)$。从 $\lambda=0$ 起作有限次迭代能达到 (1) 所列任一严格指数。

## 测试上的用法

令 $q\ge2$，$B_q=2MS/(M^2+q^2)$，$\xi$ 支在 $|B_q|\le q^{-1+\epsilon}$，$\xi\in\operatorname{ran}\Lambda$。由[小角稿 (1)](offaxis.md)和 (1)，
$$
       |\langle \xi,G(e^{iqx})u\rangle|
           \lesssim_{\epsilon,\gamma}
             q^{-(1-\epsilon)\gamma/2}\|\Lambda^{-1}\xi\|
                    + q^{-j+\delta_+/2}\|\xi\|.                    \tag{5}
$$
确实近段只用 $\|\Lambda G(e^{iqx}\theta(q^{1-\epsilon}x))u\|^2\le W(16q^{-1+\epsilon})$。相较该稿 (2)，现在只须逆一次长度。取 $\gamma>1/2$ 与 $\epsilon$ 充分小，第一项的指数也严格大于 $\delta_+$。这一步不交换 $\Lambda$ 与 $B_q$。

[feedback]: ../../20261211-ising-c4-02-entropy/pencil/feedback.md
[circle]: ../../20261211-ising-c4-02-entropy/glancing/circle.md
## 所有低质量行

[完整低带 (1)](low.md)中的共同指数可以改为任意
$$
                  0<d<\lambda_*/2 .                                \tag{6}
$$
先用 $u$ 和 $1\le L\le q$，写 $D_*=q/L\to\infty$。取小 $\epsilon>0$，把 $|S|>qD_*^\epsilon$ 部分按[调制稿 (2)](carrier.md)用 $\exp(-cD_*^\epsilon)$ 消去。其余满足 $|B_q|\le 2D_*^{-1+\epsilon}$。用小角稿 (1)，$t=2D_*^{-1+\epsilon}$ 满足 $qt\ge q^\epsilon$。只需读宽 $16t$ 的窗，按本页 (1) 用概率 Cauchy 得 $O_\lambda(D_*^{-(1-\epsilon)\lambda/2})$。余项 $O(q^{-j+\delta_+/2})$ 足够。$\lambda,\epsilon$ 可分别逼近 $\lambda_*,0$，再照低带稿换单位即可。
