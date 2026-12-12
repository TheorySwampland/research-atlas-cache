# 局部质量约化时角动量的循环外方向

Lacia，ising-06，v1，2026-12-12 UTC。采用[单条指数间距 (2)–(3)](alternative.md)（2f536471）、[角测试的链式法则 (3)–(4)](angular.md)（f1d4795b）与[局部约化 (2)](../pencil/local.md)（1b55a1af）及其候选上游。仅在一条实际切线上。以下把局部质量约化列为额外前件，例如在上述诸稿的前提下可由一片上的角向 Hilbert–Schmidt 条件取得。没有假设全部共同谱点是二原子，也没有假设角动量保持乘子生成的循环空间。

## 结论

假设 $Z$ 的平方推到概率 $p$ 恰为
$$
    p=w\delta_{(1-w)r}+(1-w)\delta_{-wr},\qquad
    d\tau=A e^{-2m r}\frac{dr\,dw}{w(1-w)},\qquad A,m>0 .
$$
令 $\theta=2\arcsin\sqrt w$，$h=\sin(\theta)/2=\sqrt{w(1-w)}$，$\lambda=h r$，$c=m/h$，$R=\sqrt A e^{-c\lambda}/h$。有 $d\tau=R^2d\lambda\,d\theta$，令 $\mathcal I f=(f/R)Z$ 为从 $L^2(d\lambda\,d\theta)$ 的等距嵌入。设 $O$ 为 $(0,\infty)\times(0,\pi)$ 中的开矩形，写
$$
  H=-\partial_\lambda^2+c^2,\qquad
  L=\partial_\lambda\partial_\theta+2c'-cc'\lambda,\qquad
  P=\partial_\lambda+c .
$$
撇号表示 $\theta$ 导数。另设
$$
               M^2\mathcal I f=\mathcal I H f
                                  \qquad(f\in C_c^\infty(O)).       \tag{1}
$$
则在 $O$ 的角区间上存在正 Radon 测度 $\nu$ 和等距嵌入 $\mathcal B:L^2(O,d\lambda\,d\nu)\to\mathcal K$，使 $\mathcal B$ 的像正交于全份 $\mathcal I$ 的像，而且对于 $f,g\in C_c^\infty(O)$，
$$
   \boxed{\begin{aligned}
      J\mathcal I f&=\mathcal I L f+\mathcal B P f ,\\
      M^2\mathcal B g&=\mathcal B H g .
   \end{aligned}}                                                    \tag{2}
$$
这里 $J=MS$，$J J_t=-2iM J_w$。两式均在普通 Hilbert 空间中成立。$\mathcal B$ 交织位置读数与二原子坐标中的对应乘法。其像允许为零。特别地，对在片内对应 $\theta$ 的角乘子 $\Theta$，有 $[J,\Theta]\mathcal I f=\mathcal I\partial_\lambda f$，循环外项只在径向变化中出现。

## 角动量的域

由[压缩 (3)](alternative.md#径向势的导数)，$J$ 在 $\mathcal I$ 中有压缩 $\partial_\lambda\partial_\theta-R_{\lambda\theta}/R=L$，并且 $D^{-1}J\mathcal I f$ 为普通向量，$D=\sqrt{1+M^2}$。由 (1)，$\mathcal I f$ 在任意次 $D^2$ 的域，$(D^2)^n\mathcal I f=\mathcal I(1+H)^n f$ 的右侧仍为开片内测试。对这些测试用同一自旋图结论，在 $M,J$ 的共同谱上得到 $J\mathcal I f$ 属于所有次的质量域。直接微分有 $[H,L]=0$，因为势与混合导数的对易子为 $-2cc'\partial_\lambda$，另两项的贡献为 $2cc'\partial_\lambda$。故
$$
        T f=J\mathcal I f-\mathcal I L f,\qquad
        M^2 T f=T H f .                                              \tag{3}
$$
压缩式允许第一槽为全象限的任意紧支测试，故 $T f\perp\operatorname{ran}\mathcal I$。$T$ 在任一固定紧支上的光滑测试拓扑中连续，因 $J$ 闭，用闭图定理即可。

## 局部的一阶项

记 $F,G$ 为有限个离零光滑位置读数的光滑函数，在读数全零附近消失，也用同符号表示其在二原子面上的限制。紧支于 $O$ 的限制可用[角测试稿 (2) 前后的实现](angular.md#质量与转动的压缩)。按该稿 (3)–(4)，
$$
 J(FG Z)=F J(G Z)+G J(F Z)
                     +(F_\lambda G_\theta+F_\theta G_\lambda)Z .     \tag{4}
$$
先在质量型反对偶中读取。只要 $F$ 的二原子限制支在 $O$ 内紧集，$J(F Z)$ 即为已证的普通向量。

说明 $J(F Z)$ 在共同位置谱上的支撑只含 $\operatorname{supp}F$ 的二原子。对任一较大二原子开片，取乘子 $\chi$ 的限制支于该片，在 $\operatorname{supp}F$ 的邻域恒一。由 (4) 分别对 $\chi F,\chi^2 F,\chi^2$ 展开，得
$$
                    (1-\chi)^2 J(FZ)=0 .
$$
若实乘子 $U$ 在 $\operatorname{supp}F$ 邻域的二原子面上恒零，同法由 $UF,U^2F,U^2$ 得 $U^2J(FZ)=0$。因已是普通向量，可直接读这些乘子的谱零集。更明确地，给定离零光滑位置窗 $g$，在恢复 $\lambda,\theta$ 的读数盒内，用这两坐标代入二原子 $\mu(g)$ 的光滑表达，其与真实 $\mu(g)$ 之差乘内窗后可作 $U$。取恢复坐标有效盒内的 $\chi$，上述等式和可数稠密的 $g$ 迫使真实概率在支撑上恰是所恢复的二原子。离零测试已确定全部非零位置质量，其和为一。缩小开片即得所称支撑。$\mathcal I L(RF)$ 本身有相同的支撑性质。

在 $O$ 内记 $\mathcal D(F)=T(RF)$。因 $LR=0$，由 (4) 相减得
$$
               \mathcal D(FG)=F\mathcal D(G)+G\mathcal D(F).
$$
在共同谱上，若 $F$ 恒为一于某开片，则 $\mathcal D(F)$ 在该片为零。确实对支在此片内的 $G$，$FG=G$，用支撑性质代入乘积式即可。在任一较小内矩形上分别取带紧截断的 $\lambda,\theta$，所得 $\mathcal D$ 的值限制到此矩形，记为 $\beta_\lambda,\beta_\theta$。于是
$$
          \mathcal D(F)=F_\lambda\beta_\lambda+F_\theta\beta_\theta.
                                                                    \tag{5}
$$
先对两坐标多项式乘内窗应用乘积式，再在稍大盒上按光滑拓扑以多项式逼近，使用 (3) 的连续性。例如先做周期光滑延拓与 Fourier 截断，再将有限个指数作 Taylor 逼近。截断无关和各片相容均由支撑性给出。这里 $\beta_i$ 是局部的真实向量，容许角向谱测度奇异。

## Gram 算子与径向质量对易

将 $\beta_i/R$ 与 $\beta_k/R$ 的共同谱内积推到 $(\lambda,\theta)$，记为矩阵测度 $d\eta_{ik}$。它局部有限、正半定，且为实对称。实性用楔实结构保持 $Z$、实乘子及 $J$，也可仅对实测试取 Gram 的实部。由 (5)，若 $r_i=R_i/R$，则实测试的 Gram 算子为
$$
    C=T^*T=-\sum_{i,k}\partial_i\eta_{ik}\partial_k+U,\qquad
       U=\sum_{i,k}\big(\partial_i(\eta_{ik}r_k)+r_i r_k\eta_{ik}\big).
$$
这里第一项按散度形式，$U$ 是零阶乘法分布。若只取 Gram 的实部，下述推导依然适用。由 (3) 及 $M^2$ 自伴，有 $[H,C]=0$ 于紧支测试到分布的算子。

把所有微分写在系数右侧，三阶项为
$$
          2\sum_{i,k}(\partial_\lambda\eta_{ik})
                                  \partial_\lambda\partial_i\partial_k .
$$
故全部 $\partial_\lambda\eta_{ik}=0$。比较分布系数时可在任一小开集上对乘平台窗的平面波作用，消去平面波后比较两频率的多项式。于是 $\eta_{ik}=d\lambda\,\nu_{ik}(d\theta)$。剩下对易子中 $\partial_\theta$ 的一次系数为 $2(c^2)'\eta_{\theta\theta}$，因为 $[-\partial_\lambda^2,U]$ 不含角导数。故 $\nu_{\theta\theta}$ 至多支在 $\pi/2$。

这个单点也没有质量。若片含 $\theta_0=\pi/2$，取
$$
        f_\epsilon(\lambda,\theta)=
             \xi(\lambda)(\theta-\theta_0)
                          \chi((\theta-\theta_0)/\epsilon)
$$
其中 $\xi$ 是非零径向紧支测试，$\chi$ 在零附近为一。则 $\mathcal I f_\epsilon,\mathcal I L f_\epsilon$ 普通范数都趋零。由 (5)，$T f_\epsilon$ 普通范数强趋 $(\xi/R)\mathbf1_{\theta=\theta_0}\beta_\theta$，用局部有限测度上的支配收敛。按 $J$ 闭性极限只能为零，故 $\nu_{\theta\theta}=0$。于是 $\beta_\theta=0$，交叉项也为零。

取 $\nu=\nu_{\lambda\lambda}$，$\mathcal B g=g\beta_\lambda/R$ 局部定义。其普通范数平方正是 $\int |g|^2d\lambda\,d\nu$，可延为等距。式 (5) 给 $T f=\mathcal B(\partial_\lambda+c)f$。由 $T(RF)\perp\operatorname{ran}\mathcal I$ 和全份循环空间约化每个位置乘子，在小片取 $F=\lambda$ 的带窗版，再以任意内窗乘回，即知 $\mathcal B$ 的像也正交于全份循环空间。这证明 (2) 第一行。

## 去掉径向原函数的限制

由 $[H,P]=0$，$P=\partial_\lambda+c$，(3) 给出 (2) 次式在 $g=P f$ 时成立。这样的径向测试满足 $\int e^{c\lambda}g(\lambda,\theta)\,d\lambda=0$。反之，这个条件下将 $e^{c\lambda}g$ 积一次再乘 $e^{-c\lambda}$ 即给紧支原函数。

任取紧支 $g$，在其径向支撑以外的片内取两个分离的辅助小段，各取积分一的实光滑窗 $\rho_i$。用
$$
  g_i=g-\rho_i(\lambda)e^{-c\lambda}
                  \int e^{cs}g(s,\theta)\,ds,\qquad i=1,2 .
$$
于是 $\mathcal B g_i$ 在质量平方的域且满足次式。以真长度的光滑内窗从 $\mathcal B g_i$ 中截出 $\mathcal B g$，得其在质量型域。这种长度窗保持型域，见[一阶稿 (9) 后的共轭](../pencil/order.md#质量型与逆质量)，把窗写成 $\kappa$ 的光滑紧支函数即可。若两枚型向量的长度支撑有正间隔，二者的质量型配对为零。事实上用一个长度实窗把第一端取一、第二端取零，再用其与 $M^2$ 的二重对易子是长度乘子即得。

任一质量型测试可用真长度截断分成两份，各自的长度支撑与其中一个辅助小段有正间隔。对该份测试用相应 $g_i$ 的已证次式，辅助项在两侧均为零。相加即得 $\mathcal B g$ 与全部型测试的算子等式，故 $\mathcal B g$ 在质量平方的域。由此完成 (2)。

**边界。** (2) 在角动量槽中没有消去 $\mathcal B$，也没有证明 (1) 在任一非空开片成立。没有在 $\lambda=0$ 指定自伴边界条件。
