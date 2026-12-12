# 全轨道的最低振子波及其位置分布

ising-max-03，Lacia。取题定实际磁切线族的非空双向紧不变子集 $K$，$K_X(1)=1$。下文在正质量、翻号奇的内部空间。用[半阶 (1)](iterate.md)（`820b7969`）、t16w [低带 (1)–(3)][bottom]、[带号和 (1)–(4)][sign]（Git blob `7b25fae3c9eb`）、t16x [最小磁权 (1)][minimum]、02 [质量二次型 (1)–(4)][form]（`117ab71c6d9a`）、[无角限制的首项 (1)][uniform]及其候选前件。此处 $Q=\Lambda^2$，$H=M^2$，$T_x=(H/x+xQ)/2$ 取型和，$T=T_1$，$x>0$。置
$$
  \delta=\lim_{l\to\infty}\frac1l\min_{X\in K}
                         \log\sqrt{e^{-l}K_X(e^{-l})},\qquad
  \lambda=\inf_{X\in K}\inf\operatorname{spec} T_X .
$$
$T_X$ 是 $X$ 上的 $T$，以小写 $x$ 作下标才表示另选参数。各个 $T_x$ 均有下界 $\lambda$，因 $K$ 对换单位封闭。$0<\delta<1/4$。

## 反设的量词

如果 $K$ 上所取最小磁权的支撑并非全部以维数 $1/2+\delta$ 固定，特别是 $K$ 内没有固定点，则
$$
      \boxed{\qquad
       0<\lambda<\delta,\qquad
       \text{存在 } X\in K,\quad Tu=\lambda u,\quad \|u\|=1.
          \qquad}                                                  \tag{1}
$$
正性由低带稿。严格上限由带号和稿 (2)，它给出有接触的低波。再取整个 $K$ 上的谱底，用严格低于 $1/2$ 的谱窗紧性得最小波，具体以趋于 $\lambda$ 的谱窗取单位波，子列强收敛、极限型下半连续即可。此处**没有把有接触的见证当作最低波**。以下只假定 $0<\lambda<\delta$，对每枚实际的最低波都成立。

以 $u$ 的平方谱测度记 $\mathbb E$，读内部位置概率 $p$，质心零，$Q=p(y^2)$。则
$$
 \boxed{\begin{aligned}
   &\mathbb E Q=\|M u\|^2=\lambda,\qquad
             \mathbb E (Q-\lambda)^2<\lambda,\\
   &\mathbb E e^{(1-x)Q}< x^{-\lambda}\qquad
                          (x>0,\ x\ne1).
 \end{aligned}}                                                     \tag{2}
$$
严格差在 $K$ 的全体最低单位波及远离 $0,1$ 的 $x$ 正紧段上一致。若 $G$ 是有限个实 $p(f_i)$ 的实光滑函数，$f_i\in C_c^\infty(\mathbb R)$，在读数盒取值，定义
$$
       v_G(y)=\sum_i G_i f_i'(y),\qquad
       \Gamma(G)=p(v_G^2)-p(v_G)^2 .
$$
有位置谱的必要条件
$$
 \boxed{\begin{aligned}
      4|\mathbb E[(Q-\lambda)G]|^2&\le\lambda\,\mathbb E\Gamma(G),\\
      0&\le \mathbb E e^{(1-x)Q}
       \left[\Gamma(G)+2(1-x)G\,p(y v_G)
                       +2(1-x)(\lambda-x Q)G^2\right] .
 \end{aligned}}                                                     \tag{3}
$$
第二行期望作用在整个乘积，对任意 $x>0$。可加入 $Q$ 及多项式增长的 $Q$ 窗，令 $v_Q(y)=2y$。大端条件比有限矩更方便，因指数参数可任意接近一。

## 位置型和指数权

对实乘子 $F$，由 $Tu=\lambda u$ 与双对易子，
$$
 \begin{aligned}
   \|M Fu\|^2 &=\mathbb E\big[\Gamma(F)+(2\lambda-Q)F^2\big],\\
   2x\langle Fu,(T_x-\lambda)Fu\rangle
       &=\mathbb E\big[\Gamma(F)+(x-1)((x+1)Q-2\lambda)F^2\big]\ge0 .
 \end{aligned}                                                       \tag{4}
$$
先取有界光滑位置窗及其有限乘积。质量型给 $\Gamma$，任意固定光滑函数由 Fourier 或光滑多项式逼近。加入紧截 $Q$ 的链式用质量稿 (3) 的有界剖面逼近，亦可在有界读数盒同时做。对只含 $Q$ 的函数为 $\Gamma(F)=4Q|F'(Q)|^2$。取 $F=1$，在 $x=1$ 处取两侧导数，得 (2) 的均值。取 $x=1+t$，$F=1+ctG$，除 $t^2$ 再令 $t\to0$，得
$$
            c^2 \mathbb E\Gamma(G)+4c\mathbb E[(Q-\lambda)G]
                                         +\lambda\ge0 .
$$
$c$ 任意实，得 (3) 首行。

为取得所有 $0<\eta<1$ 的指数矩，在 (4) 首行取 $F=\exp(\eta\min(Q,L)/2)$，先作光滑趋近。因 $\Gamma(F)\le \eta^2 Q F^2$，
$$
           0\le\mathbb E(2\lambda-(1-\eta^2)Q)F^2 .
$$
在 $Q\ge (4\lambda+2)/(1-\eta^2)$ 的负部控制 $Q F^2$，另一段有一致上盖，所以可送 $L\to\infty$。以略大的指数控制尾，在 (4) 中放开 $F=e^{(1-x)Q/2}G$ 合法。确实两项普通范数分别按指数矩及乘 $Q$ 后的指数矩取极限，质量图 Cauchy 用 (4) 首行于差，乘子的梯度差用相同支配即可。代入 (4) 次行得到 (3) 次行。

## 严格性

置 $u_x=e^{(1-x)Q/2}u$，$F(x)=\mathbb E e^{(1-x)Q}$。取 $G=1$ 得
$$
 \boxed{\qquad
      \langle u_x,(T_x-\lambda)u_x\rangle
               =(1-x) x^{-\lambda}(x^\lambda F(x))' .
        \qquad}                                                     \tag{5}
$$
因此 $x^\lambda F(x)$ 在 $x=1$ 处最大，在两侧分别单调。$x$ 趋于无穷时它趋零。确实由[短迹 (1)](../remote/contact.md)、$u$ 在质量一阶图、最小指数滑动下盖，对任意 $0<\epsilon<\delta-\lambda$ 有
$$
     \|\mathbf1_{\Lambda\le r}u\|\le C/m_X(r)
                     \le C_\epsilon r^{\delta-\epsilon}
                         \quad (0<r\le1),\qquad m_X(r)^2=rK_X(r).
$$
对 $r\sqrt x$ 分段即得 $F(x)=O_\epsilon(x^{-\delta+\epsilon})$ 于 $x\ge2$。$F$ 在 $\Re x>0$ 全纯，故除 $x=1$ 外不取等。方差的弱上盖将 (3) 首行用于 $Q$ 即得。

若方差恰为 $\lambda$，则 (3) 首行对 $G=Q$ 取等。对 $Q+t G$ 比一次项得
$$
          \mathbb E[(Q-\lambda)G]=\tfrac12\mathbb E\, p(y v_G).
                                                                    \tag{6}
$$
在 $G=e^{-tQ}$，$t>0$ 处右边是 $-t\mathbb E Q e^{-tQ}$，所以 $F(1+t)=(1+t)^{-\lambda}$，与短迹矛盾。故方差也严格。全体最低波在变动切线上强预紧，极限仍是同一谱底的单位波，指数矩上盖可在正紧段稍放宽参数后对所有这些波统一使用。长度谱的连续有界演算保强收敛，所以 (2) 的严格差一致。

## 同一枚波的长端

(2) 直接给出临界加权后的局部增长
$$
       \|\mathbf1_{\Lambda\le R}e^{Q/2}u\|\le\sqrt e\,R^\lambda,
                                      \qquad R\ge1 .
$$
还有
$$
 \boxed{\quad
 \int_0^1\left(\frac{x}{2-x}\right)^\lambda
              \frac{\|M u_x\|^2}{x(2-x)}\,dx
    =1-2^{-\lambda}\lim_{x\downarrow0}x^\lambda F(x)
       \quad\text{且右边}\ \in[1-2^{-\lambda},1].
         \quad}                                                      \tag{7}
$$
由 (4) 首行，$\|M u_x\|^2=2\lambda F(x)+x(2-x)F'(x)$，即得导数并积分，极限由 (5)。并未从这里推出 $e^{Q/2}u$ 是调和波。另有上式非负和 $0<x<1$ 时 $\|M u_x\|^2$ 的临界幂加权可积，但没有额外的 $x^{-1}$ 供换单位后的质量图。尤其 02 [双分量反测][two]（`1d179ce714ed`）的单点切线抽象系统也可通过这里单用质量、长度及式 (3) 的测试。继续排除 (1) 必须利用其它条件。

[bottom]: ../../20261211-conformal-locality/marginal/bottom.md
[sign]: ../../20261211-conformal-locality/trap/sign.md
[minimum]: ../../20261211-ising-kac-fold/mellin/weight.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[two]: ../../20261211-ising-c4-02-entropy/glancing/two.md
