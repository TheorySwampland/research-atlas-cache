# 从三份真实升温压力读取双粒子阈值散射

取实际严格升温 $J_R=\beta_c-t\lambda_R/(3R^3)$，$t>0$ 固定，零磁场，采用[原格磁切线](input.md)、[升温孤立壳](shell.md)、[严格升温零场散射 (1)–(3)](repulsive.md)和第 79–82 项的全部候选前提。特别要求同一原磁切线欧氏不变，不要求 D、E 或 C。$p_t^\eta(L)$ 是[真实短周期过剩对数配分 (1)](hot-film.md)，先横向热力学极限再同列格距极限。$m=m_X(t)$ 为相应无限体积实际磁质量。令
$$
    \mathcal D_t(L)=p_t^+(2L)-p_t^+(L)-p_t^-(L),\qquad
    U_t(L)=\frac{\pi L e^{2mL}}{2m}\mathcal D_t(L).
$$
则当 $L\to\infty$，有某个固定 $b<\infty$，
$$
 \boxed{\begin{aligned}
    U_t(L)&=\mathfrak B(\log(mL)+2\pi R_0(0))
                              +O((1+\log L)^b/L),\\
   \mathfrak B(A)&=\int_0^\infty
         e^{-y}\,\frac{\operatorname{arccot}((A-\log y)/\pi)}{\pi}\,dy .
 \end{aligned}}
 \tag{1}
$$
$\operatorname{arccot}$ 在 $(0,\pi)$ 取值。$R_0$ 由[实际散射 (2)](repulsive.md)定标。特别
$$
     \boxed{\qquad
          \mathcal D_t(L)\sim
                   \frac{2m\,e^{-2mL}}{\pi L\log(mL)},\qquad
          2\pi R_0(0)=\lim_{L\to\infty}
                \big(U_t(L)^{-1}-\log(mL)-\gamma_{\rm E}\big).
                         \qquad}
 \tag{2}
$$
质量 $m$ 可先由[单周压力 (3)](second.md)的指数率读取。$\gamma_{\rm E}$ 为 Euler 常数。由此同列的热力学量确定这一枚无量纲散射常数。没有证明不同原磁切线在质量改为一后有同一 $R_0(0)$。

## 实相移的形式

设 $S_0(2m+x)=e^{2i\delta_0(x)}$，取 $x\downarrow0$ 时 $\delta_0\to0$ 的连续实支。对小的固定 $x_0>0$，
$$
    \boxed{\quad
         U_t(L)=-\frac1\pi
                     \int_0^{x_0} e^{-Lx}\,\delta_0'(x)\,dx
                       +O((1+\log L)^b/L).
                     \quad}
 \tag{3}
$$
这是一项 Beth–Uhlenbeck 型低温关系。作为物理背景，Ren 的[二维稀薄玻色气体讨论](https://arxiv.org/pdf/cond-mat/0307342#page=10)将逸度二次系数与相移公式比较。这里没有给磁粒子引入可调逸度或守恒粒子数。只用磁翻号筛去奇扇区的一次贡献，比较的是三个格点配分在同一列得到的实际值。未用一般气体的公式作证明输入。

## 证明及误差

[相对迹 (2)](relative.md)乘上[沿割线反演 (1)](hankel.md)给
$$
         U_t(L)=\int_0^\infty
         \frac{e^{-y}\,dy}{y[(A-\log y)^2+\pi^2]}
                      +O((1+\log L)^b/L),\qquad
                   A=\log(mL)+2\pi R_0(0).
$$
积分分部得到 (1)，边界项都为零。按[阈值散射式 (2)](repulsive.md)，
$$
      \delta_0(x)=-\operatorname{arccot}
                      ((\log(m/x)+2\pi R_0(-x))/\pi)
$$
在足够小的正段上成立。取 $y=Lx$，换 $R_0(-x)$ 为 $R_0(0)$ 在 (1) 型积分中的误差至多 $C/L$，因为 $R_0$ 在零点实解析且反余切为 Lipschitz。$y>Lx_0$ 的尾指数小。再积分分部得 (3)，相移导数在零处绝对可积，至多 $C/(x\log^2(m/x))$。

为给出 (2) 及统一的全逆对数展开，对任意固定 $N$，
$$
    \mathfrak B(A)=
       \sum_{j=1}^N\frac{c_j}{A^j}+O_N(A^{-N-1}),\qquad
    c_j=\sum_{0\le k\le (j-1)/2}
             \frac{(-1)^k\pi^{2k}}{2k+1}\binom{j-1}{2k}
                            \Gamma^{(j-2k-1)}(1).
 \tag{4}
$$
确实先去掉 $|\log y|> A/2$，代价指数小。中段取 $\arctan(\pi/(A-\log y))$ 的定阶展开，再展开分母，余项可由 $C_N(1+|\log y|)^{N+1}A^{-N-1}$ 控制。乘 $e^{-y}$ 积分，且有限矩在删去段的费用仍指数小。前三个系数为 $1,-\gamma_{\rm E},\gamma_{\rm E}^2-\pi^2/6$。代回 (1) 即得 (2)。式 (4) 是任意固定阶的渐近，未断言级数收敛或误差已进入三粒子指数阶。
