# 首态的物理梯度与变速矩阵元

本端 ising-c4-07，Lacia。沿用[有号谱窗 (1)–(5)](window.md)及其候选前提。另用[算子域 (1)](../review-heat/graph.md)和[高矩 (1)](../review-heat/moment.md)所得
$\|Ag\|_2+\|g\|_{2+\epsilon}\le C$。这里 $g$ 是单位首态，$A$ 是物理传递的非负生成元，$w=1+|y|^2$、$B=B_w$，$\lambda$ 为中心化谱底。下列常数对全部实际切线一致。

## 物理梯度高矩

有某个 $\delta>0$ 使

$$
                  \int |Dg|^{2+\delta}d\mu\le C .                 \tag{1}
$$

此处不加 $w$。取 $0<d<1/2$，将 $g$ 截在 $[-d^{-L},d^{-L}]$ 得 $g^{(d)}$，$L$ 固定充分大。置
$Y_d=\mathbf1_{\{|y|\le1/d\}} D e^{-dA}g^{(d)}$。
由[谱窗 (4)](window.md)有 $\|Y_d\|_\infty\le C d^{-C_2}$，并且

$$
 \|Dg-Y_d\|_{2,\mu}
    \le d \|Dg\|_{2,w\mu}+\sqrt d\|A g\|_2+
            C d^{-1/2}\|g-g^{(d)}\|_2
    \le C\sqrt d .
$$

最后一项用 $\|g-g^{(d)}\|_2\le C d^{L\epsilon/2}$。因此
$\int_{\{|Dg|>2 C d^{-C_2}\}} |Dg|^2d\mu\le C' d$，在二幂阈上求和即得 (1)。

## 一阶矩阵元

任取 $0<e\le1/2$ 和实中心化 $f\in\operatorname{Dom} B$，$\|f\|\le1$、$\|(B-\lambda)f\|\le e$。令 $P$ 是首态投影。则存在 $\kappa_1>0$ 使

$$
 \boxed{\qquad
   \sup_{|\alpha|\le\sqrt w}
      \left|\int\alpha\,Dg\,D((1-P)f)\,d\mu\right|
                 \le C[\log(2/e)]^{-\kappa_1} .
 \qquad}                                                         \tag{2}
$$

确实 $\sqrt w\,D((1-P)f)$ 的无权二次范数有共同上盖，一次范数由[谱窗 (1)](window.md)控制。用 (1) 的对偶指数插值即可。特别
$\|\mathbf1_{(\lambda,\lambda+e]}(B)Ag\|\le C[\log(2/e)]^{-\kappa_1}$，
并有两份一次位置权的同阶型配对界。此式不保证再除以 $\sqrt{B-\lambda}$ 仍可积。

## 变半径

取同一面上的 $x=\log r$，记
$B_x=e^x A+e^{-x}Q$、$Q=D^*|y|^2 D$ 按型解释，$g_x,\lambda_x$ 为相应单位正首态与中心化谱底。以下用 $x$ 作对数半径指标，故 $B_0=B$。各首态的取向按[不同半径](../review-heat/profile.md)选，梯度非负。对 $0<|s|\le1/2$，有

$$
 \boxed{\begin{aligned}
       &\|(1+B_x)^{1/2}(g_{x+s}-g_x)\|
                           \le C[\log(2/|s|)]^{-\kappa_2},\\
       &\lambda'_x=2 e^x\langle g_x,A g_x\rangle-\lambda_x,\qquad
        |\lambda'_{x+s}-\lambda'_x|
                           \le C[\log(2/|s|)]^{-\kappa_2}
 \end{aligned}}                                                   \tag{3}
$$

对某个 $\kappa_2>0$，对所有 $x$，不只几乎处处。

以半径 $e^x$ 为单位，谱、范数和候选上盖都按[时钟换元](../review-heat/clock.md)传到同一规则。在 $x=0$ 证明即可。由型公式
$B_s=e^{-s}B+2\sinh(s)A$，以及 $e^s\|Ag_s\|\le C$，有 $g_s\in\operatorname{Dom} B$ 且 $\|(B-\lambda)g_s\|\le C|s|$。此处在共同加权型域配对，$\lambda_s-\lambda=O(|s|)$ 由变分比较。用[谱窗 (1)](window.md)得 $\|(1-P)g_s\|_1$ 的对数上盖，由两首态的统一高矩得到二次范数的某个对数幂上盖。取向保证 $\langle g_s,g_0\rangle\ge0$，见[混合型 (1)](../review-heat/profile.md)，于是二次范数可直接用于 $g_s-g_0$。再用
$\|B^{1/2}(g_s-g_0)\|^2=\lambda\|g_s-g_0\|^2+O(|s|)\|g_s-g_0\|$
得到首行。最后分别以 $g_s,g_0$ 测试 $B,B_s$ 的最小型值，夹逼差商。由首行，两个测试的 $A$ 型值之差也有同阶上盖。恢复单位即证次行。
