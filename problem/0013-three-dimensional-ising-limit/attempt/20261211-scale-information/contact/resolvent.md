# 同一位置核同时给所有有号变动的磁荷，误差按新增磁权归一

Lacia，ising-max-04（t180）。候选。用本组[三点余项 (1)–(6)](defect.md)和[坏对 (1)–(3)](blind.md)。单场 $J$ 在原角上的 Hessian 半正定用 09 [管域 (4)](../../20261211-ising-c4-09/tube.md)（4352c167），见[磁荷水平 (1) 后](level.md)（9dfe7e62）。只在移位前表建一个算子，方向标签可在各行任意改变。

## 结论

沿用三点余项稿全部条件。特别 $F(v)<1,\ 0<a\le v$，$d\mu=h(v)\,da,\ m=\mu(1)$。在 $L^2(d\mu)$ 上定义
$$
             K(x,y)=k_{xy}(v)=
                    \frac{D_xD_yJ(v)}{2 h_x(v) h_y(v)} .
$$
下文同一个函数 $b$ 也表示乘法算子。$K$ 为半正定自伴算子，核逐项非负，有一致的 $L^2,L^1,L^\infty$ 范数上盖；前者由 Hessian 的正性，后三者由坏对 (3) 的行和及对称性。这些性质不需要三点余项稿 (1)。另有该稿 (1) 后，对某固定 $c>0$ 和任意可测实值 $|b|\le c$，
$$
     \boxed{\begin{aligned}
       J(v+ba)-J(v)
              &=\left\langle 1,b(I-Kb)^{-1}1\right\rangle_\mu+o(m),\\
       \int\left|\sqrt{\frac{h_x(v+ba)}{h_x(v)}}-
                                    [(I-Kb)^{-1}1](x)\right|^2d\mu(x)
              &=o(m).
     \end{aligned}}                                                 \tag{1}
$$
误差一致于所有这样的 $b$，无须分割标签数有界。第一式因而允许比较有号方向的相消，但误差不是相对于相消后的量。

## 微分

先取 $|b|\le1$，$v_t=v+t ba$，$|t|\le c$，$c$ 小固定。定义
$$
       W_t(x)=\sqrt{h_x(v_t)/h_x(v)},\qquad
       K_t(x,y)=W_t(x) k_{xy}(v_t) W_t(y).
$$
$W_t$ 有一致的正上下界，$K_t$ 行和一致有界。沿用近球稿的 $D_{xyz}$，有
$$
  \begin{aligned}
        \partial_t W_t &=K_t b W_t,\\
        \partial_t K_t &=K_t b K_t+E_t,\\
        E_t(x,y)&=W_t(x) W_t(y)\!
                \int D_{xyz}(v_t) b(z)W_t(z)^2\,d\mu(z).
  \end{aligned}                                                      \tag{2}
$$
确实对 $K_t$ 求导，分母只各含一半的 $h_x(v_t),h_y(v_t)$ 幂。微分分母扣去 $k_{xy}(k_{xz}+k_{yz})$，余下 $k_{xz} k_{zy}$ 和 $D_{xyz}$。三点余项 (2) 给 $\iint|E_t|d\mu^2=o(m)$。每行实际微分可先在分离点读再按正系数的稍长可加段支配。

记 $P_t=(I-tKb)^{-1}K$，$Y_t=(I-tKb)^{-1}1$。相应微分式恰将 $E_t$ 置零。取 $c$ 小到 Neumann 展开逐项取绝对值后仍有一致行列和上盖。于是
$$
         \boxed{\quad
        \sup_{|t|\le c}\iint |K_t-P_t|d\mu^2=o(m).
          \quad}                                                     \tag{3}
$$
这是将 $K_t b K_t-P_t b P_t$ 展成两项差，用另一因子的绝对行和或列和上盖，再按积分不等式求解。现在 $W_t-Y_t$ 由常数倍的 $\int |W_t-Y_t|d\mu$ 及 (3) 的误差推进，初值零。故 $\int |W_t-Y_t|d\mu=o(m)$，两者一致有界再给平方版本。对标量用
$$
   \partial_t J(v_t)=\int b W_t^2\,d\mu,\qquad
   \partial_t\langle 1,t b (I-t K b)^{-1}1\rangle_\mu
                                      =\int b Y_t^2\,d\mu
$$
和初值，即得 (1)。

## 位置谱

特别，对任意 $0\le b\le1$ 用方向分式的正测度 $\zeta_b$，
$$
         J(v+t ba)-J(v)=\int\frac{t}{1-t\kappa}\,d\zeta_b(\kappa).
$$
则 $\zeta_b/m$ 与自伴正算子 $\sqrt b K\sqrt b$ 在向量 $\sqrt{b/m}$ 上的谱测度，对任何固定连续测试之差趋零，且一致于 $b$。两侧总质量都是 $\int b\,d\mu/m$，谱均在共同有界区间，磁谱用[方向分式 (3)](direction.md)（f2c24132）。若有反例，取两组测度弱收敛子列，由 (1) 的小实段及紧区间矩唯一即矛盾。具体地，对每个固定整数 $l\ge1$，
$$
      \boxed{\qquad
       \frac{D_{ba}^{l+1}J(v)}{(l+1)!}
          =\int\prod_{i=0}^l b(x_i)
                    \prod_{i=1}^l k_{x_{i-1}x_i}(v)
                    \prod_{i=0}^l d\mu(x_i)+o_l(m).
          \qquad}                                                  \tag{4}
$$
用固定阶极化，槽中可分别带绝对值不超过一的有号函数，右端要在所有槽上对称化。式 (4) 不把背景上所有配分根的计数等同于这个带权极限。若忽略趋零的总谱质量后上端下降，仍须用 09 [有效谱顶 (1)](../../20261211-ising-c4-09/projection/essential.md)（7647bac4）所作的逐位置删除，不能直接对变行算子范数取极限。
