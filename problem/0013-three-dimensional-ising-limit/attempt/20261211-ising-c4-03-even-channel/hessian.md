# 真空乘积态处的二次项与余量

ising-03，Lacia，2026-12-12 UTC。此页是[盘上磁荷](charge.md)的应用准备。采用 t16x [中间因子 (1)–(2)](../20261211-ising-kac-fold/modular/factor.md)、[相对熵积分 (11)](../20261211-ising-kac-fold/modular/split.md)、[态范数到熵 (7)](../20261211-ising-kac-fold/modular/decay.md)和 07 [对称二次型 (8)–(9)](../20261211-ising-c4-07-radial-comparison/orbit/information.md)的候选输入。在相同实际切线上，用同一零时面的两枚分离真盘，或一枚真盘与同心大盘的交换子。代数均取内菱形增广网，张量积由分裂给出。

## 两个范数

以 $\sigma$ 表真实两边际的乘积态，$l$ 表正规线性泛函，$\|\cdot\|_1$ 表预对偶范数。允许只取一侧，此时 $\sigma$ 是该侧真空态。定
$$
 \begin{aligned}
 d_t(l)&=\sup_{A\ne0}
           \frac{|l(A)|^2}{\sigma(AA^*)+t\sigma(A^*A)},\qquad t>0,\\
 \|l\|_*^2&=\frac1\pi\int_0^\infty d_t(l)\frac{dt}{\sqrt t},
       &\mathcal B_\sigma(l)^2&=\int_0^\infty d_t(l)\frac{dt}{1+t}.
 \end{aligned}
$$
上确界在有界算子中取。允许正无穷。前者为对称加权二次范数，后者给相对熵的 Hessian。若 $l$ 自伴，$-a\sigma\le l\le a\sigma$，则
$$
          \boxed{\quad \mathcal B_\sigma(l)\le\|l\|_*
                       \le\sqrt{a\|l\|_1} .\quad}                 \tag{1}
$$
一般地若 $\sigma$ 的循环分离表示中 $l(A)=\langle v,\Delta^{1/4}A\Omega\rangle$，记 $\mu_v$ 为 $v$ 的 $\log\Delta$ 谱测度，则
$$
 \boxed{\quad
       \|l\|_*^2=\|v\|^2,\qquad
       \mathcal B_\sigma(l)^2=\int k(x)\,d\mu_v(x),\qquad
       k(x)=\frac{x}{2\sinh(x/2)},\quad k(0)=1 .
       \quad}                                                       \tag{2}
$$
对乘积泛函，取向量的张量积和测度的卷积。实际上 $\sigma(AA^*)=\|\Delta^{1/2}A\Omega\|^2$，真空轨道为相应图核，故 $d_t(l)=\int e^{x/2}/(e^x+t)d\mu_v(x)$。两种积分直接给 (2)。张量积公式由真空 Tomita 图的代数张量积核得到，可先取两因子的紧模谱，再各自作图逼近。

在有限维按密度 $s$ 的本征值 $\lambda_i$ 计，两种平方范数在 $|l_{ij}|^2$ 上的权分别为
$$
           \frac1{\sqrt{\lambda_i\lambda_j}},\qquad
              \frac{\log\lambda_i-\log\lambda_j}{\lambda_i-\lambda_j}.
$$
重复本征值按连续值。第二个权不超过第一个。用
$\|l\|_*^2=\operatorname{tr}(l s^{-1/2} l s^{-1/2})
\le\|l\|_1\|s^{-1/2}l s^{-1/2}\|$
得 (1)。这些积分范数对强星稠密递增逼近均由下趋于原值，因为每个 $d_t$ 只有有界测试，可用 Kaplansky 稠密性和正规性。下文说明本页所用的两次逼近。

## 带误差的首项

设 $\rho$ 为真联合态，并有某对正规态 $\sigma_1,\sigma_2$ 使 $\rho\le C\sigma_1\otimes\sigma_2$。$\tau=\sigma+D$ 为另一联合态，边际与 $\rho$ 相同，并有
$$
             -a\sigma\le D\le a\sigma,\quad a\le1/2,\qquad
                   \|\rho-\tau\|_1\le h\le1/2 .
$$
则对任意待比的自伴正规泛函 $L$，
$$
 \boxed{\begin{aligned}
 \left|I_\rho-\tfrac12\mathcal B_\sigma(L)^2\right|
     \ \le\ C'\big(&h\log(e/h)+a\|D\|_*^2\\
              &+(\|D\|_*+\|L\|_*)\|D-L\|_*\big).
 \end{aligned}}                                                     \tag{3}
$$
$h=0$ 时首项按零。$I_\rho=D_{\rm rel}(\rho\Vert\sigma)$ 用自然对数。常数只依赖支配常数。下游截断所得的 $D$ 的中心化及边际条件很重要。

先限制到两份有限维含幺子代数。按 07 端 (9) 的证明取
$$
        \chi=((1-h)\sigma_A+h\sigma_1)
                         \otimes((1-h)\sigma_B+h\sigma_2),
               \qquad \sigma=\sigma_A\otimes\sigma_B .
$$
两态均由 $C'h^{-2}\chi$ 支配。因两态边际相同，两份相对熵之差在把参考态换为 $\chi$ 时**完全不变**，由乘积对数直接算出。用上述 (11) 的积分表示，第一项差在 $1\le t\le C'h^{-2}$ 上至多 $h/t$，更大处两项皆零。第二项差至多 $\min(1,th)/t^2$，故两份相对熵之差的绝对值至多 $C'h\log(e/h)$。

在 $\sigma+uD$，$0\le u\le1$，对相对熵关于 $u$ 作两次微分。首值及一阶项为零，二阶项为
$$
         \int_0^\infty\operatorname{tr}
            D(s+uD+tI)^{-1}D(s+uD+tI)^{-1}\,dt .
$$
按正矩阵左右乘的张量积序，夹在 $u=0$ 值的 $(1+a)^{-2}$ 倍与 $(1-a)^{-2}$ 倍之间。$u=0$ 正是 $\mathcal B_\sigma(D)^2$。积分并用两个范数的三角不等式即得 (3)。

到实际代数时，真盘为略小同心盘代数的递增并生成。由中间因子在两两相邻半径间插入一份 I 型因子，得到递增强稠密的 I 型列。对大盘的交换子用其模共轭将相应盘的列整体搬过去。固定其中的两份 I 型因子时各自在可分表示中用前 $n$ 个方向的矩阵单位和余部标量递增逼近。先沿这两份有限维列取极限，再沿 I 型列取极限。相对熵使用 (11) 中的正收缩上确界和单调收敛，两个二次范数使用前节的上确界。$h,a$ 及支配常数均可沿用原值。全程不要求其他近似网的外连续性。
