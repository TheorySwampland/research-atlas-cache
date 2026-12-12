# 二次位置能量有界的递增读数不在稀有事件上集中

采用 c4-07 的[共同严格隙稿 (2)、(5)][strict]、[底态稿 (2)–(4)][ground]及其候选输入。记 $B=D^*(1+|y|^2)D$，沿用[完整型域][radial]及同一[递增类][strict]的二次闭包。与[高矩稿末节][moment]相比，这里允许输入只有型上界，不要求一开始便是近本征列。使用的是正性和长时变速热演化，未得一般输入的统一高阶矩。

## 结论

对任意 $C<\infty$，在全部实际切线的全部递增读数 $u$ 中有
$$
 \boxed{\quad
  \sup_{\|u\|_2^2+\|\sqrt B u\|_2^2\le C}
             E[|u|^2\mathbf1_{\{|u|>K\}}]\longrightarrow0
                                   \qquad(K\to\infty).
        \quad}                                                       \tag{1}
$$
这里整个 $B$ 型一致有界。若只控制远端型，[两时刻稿](exterior.md)和[远表稿](tail.md)均可直接用二次输入，不依赖 (1)。

## 若有失去的二次质量

反设 (1) 失败。沿变化切线取 $u_j$ 及 $K_j\to\infty$，必要时改作 $-u_j(-\xi)$，使正端余项保持固定正下盖。取 $(u_j-K_j/2)_+$，其二次范数有固定正下盖，均值至多 $2C/K_j$。可先将正端在一份依赖 $j$ 的高度截断，仍保留二次范数下盖。由链式法则，型不增。归一后得到有界非负递增 $w_j$，
$$
         \|w_j\|_2=1,\qquad E w_j\to0,\qquad
                        \|\sqrt{B_j} w_j\|_2^2\le C_1 .
$$
截断的上确界允许依赖 $j$。

以 $w_j$ 在 $B_j$ 上的谱律记为 $\rho_j$，由一次矩上盖可取子列弱收敛到支在 $[0,\infty)$ 的概率 $\rho$。令 $\lambda=\inf\operatorname{supp}\rho<\infty$。对任意固定 $s>0$，$z_j(s)=e^{-s B_j}w_j/\|e^{-sB_j}w_j\|_2$ 仍非负递增。分母由谱 Jensen 至少为 $e^{-sC_1}$，故 $E z_j(s)\to0$。又
$$
      \lim_j\|(B_j-\lambda)z_j(s)\|_2^2
          =\frac{\int(x-\lambda)^2e^{-2sx}d\rho(x)}
                   {\int e^{-2sx}d\rho(x)}\longrightarrow0
                                  \qquad(s\to\infty).
$$
最后一步先在 $\lambda+\epsilon$ 处分割，分母以 $[\lambda,\lambda+\epsilon/2]$ 的正质量乘相应指数下盖。故可先在固定 $s$ 时选 $j$，再令 $s$ 缓慢趋无穷，取出二次单位的非负递增 $z_j$，使
$$
                E z_j\to0,\qquad
               \delta_j:=\|(B_j-\lambda)z_j\|_2\to0.                 \tag{2}
$$
$\lambda$ 未必是该切线的中心化谱底。

## 只需要有界的谱位置

置 $f_j(t)=\langle z_j,P_t z_j\rangle$。由 $\|\sqrt A z_j\|_2^2\le\lambda+\delta_j$ 有 $f_j(t)\ge e^{-t(\lambda+\delta_j)}$。在 $s=t^{3/4}$ 且 $t\ge t_0$ 充分大时，用[底态稿 (2)–(3)][ground]的同一分割，
$$
         -f_j'(t)
             \le C t^{-1-(p-1)/4} f_j(t)
                     +t^{-3/2}\big(\lambda f_j(t)+\delta_j\big),
                 \qquad p>1 .
$$
内片用[贴壁稿 (5)][strict]的非负乘积。外片用梯度非负及 $\int(1+|y|^2)D z_j D P_t z_j\,d\mu\le\langle B_j z_j,P_t z_j\rangle$。此步对非负 $z_j$ 直接成立，无须中心化，也无须谱底等号。各固定 $j$ 的输入有界，所用常数不依赖上确界。

因为 $f_j(t)$ 前面的系数可积，乘积分因子后从 $t_0$ 积至无穷，得
$$
          (E z_j)^2\ge c f_j(t_0)-C'\delta_j\ge c'>0
$$
对充分大的 $j$ 成立。与 (2) 矛盾，证明 (1)。这一步只排除了稀有事件上的二次质量逃逸，还不足以证明一般变化切线的强预紧。

[strict]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md
[ground]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md
[moment]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md
[radial]: ../../harnack/rotation/radial.md
