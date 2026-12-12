# 移动带的角级数与端点通量

Lacia，ising-max-02。用[两参数稿](kernel.md)和[相邻角 (1)–(4)](angle.md)的双号输入。t16v 的四份工作稿已提交为 `ede363bd`，以该版的 [inner (1)–(6)](../../20261211-tangent-uniqueness/shell/arrival/inner.md)、[pencil (1)–(4)](../../20261211-tangent-uniqueness/shell/arrival/pencil.md)为准。采用其中的实际切线、增广网和全部候选前提。本文的 $D$ 是移动带内的输出速度。下文不把它直接当作未取平均的速度。只须固定一条实际切线。

## 各个普通角的输出

先固定输入静止角 $j$，输入 $f$ 限于正紧质量带，记 $a=\sqrt{2M}$。取 $\ell=-m-j\in\mathbb Z$，$U_\ell(z)$ 把 $f$ 放到普通角 $m=-j-\ell$ 后用 $U(z)$。各行在输出上仍按 $m$ 正交。确实平均空间允许同时保留普通实转动的强连续部分。四个紧性条件及生成该可分空间的群在实转动下不变或协变，输入在普通转动下连续，故所取生成空间上强连续。转动与两份 Weyl 酉交换，于是只在 $\mathcal O$ 上作用。实频率上有角交织，解析唯一性给复频率。下式
$$
   C_+(z)U_\ell(z)=U_{\ell+1}(z)
          \begin{cases} z-ia & \ell\ge0,\\ z+ia&\ell<0,\end{cases}
   \qquad C_\pm=C_1\pm i C_2
$$
直接用输入相位。$C_-$ 将角逆移，在同一条边上的系数交换两种符号。$D_\pm$ 按相同方向移行。

对 $\Im z>0$ 和 $\epsilon=+1,-1$ 写
$$
    \beta_a(z)=\frac{z-ia}{z+ia},\qquad
          g_\ell^\epsilon(z)=\beta_a(z)^{(\epsilon\ell)_+},
         \qquad L=1-D_1 .
$$
取实光滑截断 $h$，支于 $(-2,2)$，在 $[-1,1]$ 等于一。置
$$
       w_N^\epsilon(z) f=
           \sum_{\ell\in\mathbb Z}h(\ell/N)\,U_\ell(z)g_\ell^\epsilon(z) f .
$$
定义正核
$$
     J^\epsilon(w,z)=\lim_{l\to\infty}
                     U_{-\epsilon l}(w)^* U_{-\epsilon l}(z)
                     \quad\text{按弱算子极限}.                    \tag{1}
$$
存在性由相邻角稿的对角强极限和极化。具体地，对任意两输入，写 $\bar w,z$ 两个独立变量，矩阵元在紧子集上一致有界，任两解析聚点在 $w=z$ 相同，按局部双幂级数唯一。对角上与 $a$ 的交换亦传到 (1)。单位是上界，即 $J^\epsilon(z,z)\le1$。

## 两条半线

在普通输出空间存在向量值全纯函数
$$
     W_\epsilon(z) f=\lim_{N\to\infty}\sqrt L\, w_N^\epsilon(z)f,
$$
且有
$$
 \boxed{\quad
      W_\epsilon(w)^* W_{\epsilon'}(z)
              =\mathbf1_{\epsilon=\epsilon'}
                    \frac{i}{z-\bar w}\,a\,J^\epsilon(w,z).
        \quad}                                                       \tag{2}
$$
特别
$$
       \|W_\epsilon(z)f\|^2
           =\frac{\langle f,a J^\epsilon(z,z) f\rangle}{2\Im z}
           \le\frac{\|\sqrt a f\|^2}{2\Im z}.
                                                                    \tag{3}
$$
可由闭包取任意 $f\in\operatorname{Dom}\sqrt a$。不能省掉 $\sqrt L$，未加权的级数一般不收敛。左右半线对应同一轴上两种临界横动量，标签 $\epsilon$ 与有号频率的正负独立。

### 直接求和

各方向有
$$
 \begin{aligned}
   (C_1(z)-z) w_N^\epsilon(z) f
   =\sum_\ell U_\ell(z)g_\ell^\epsilon(z)
       \left[\frac z2(h_{\ell-1}+h_{\ell+1}-2h_\ell)
                  +\frac{i\epsilon a}2(h_{\ell-1}-h_{\ell+1})\right] f ,
                                                               \tag{4}
 \end{aligned}
$$
$h_\ell=h(\ell/N)$。这是上述移行逐项相加。例如 $\epsilon=+$ 时，从左到右移行所得系数与 $g_\ell^+$ 的积即为 $g_{\ell+1}^+(z+ia)$，包括跨过零行的一步。没有在 $z=ia$ 除以可能为零的因子。类似地 $(C_2(z) w_N^\epsilon-\epsilon w_N^\epsilon a)f$ 的范数为 $O(N^{-1/2})$。式 (4) 的同样上盖源自各行正交，按 $\ell^2$ 范数加一次差分。

对同一个 $z$ 用
$$
    (\Im z)\|\sqrt L\, w_N^\epsilon f\|^2
                   =-\Im\langle w_N^\epsilon f,(C_1(z)-z)w_N^\epsilon f\rangle .
$$
(4) 中二阶差分贡献 $O(1/N)$，$\epsilon\ell>0$ 一侧因 $|\beta_a|$ 在质量紧段严格小于一而指数小。在另一侧，将行配对换成 (1) 的极限。误差趋零，因为所有系数绝对值之和一致有界，且只用 $|\ell|\ge N-1$。剩余常数为
$$
   \lim_{N\to\infty}\sum_{\epsilon\ell<0}
                 \frac{\epsilon}2 h_\ell(h_{\ell+1}-h_{\ell-1})=\frac12 .
$$
这给 (3) 的范数极限。对两个不同截断尺度的差仍用 (4)，将 $h_\ell$ 换成两截断之差。二阶差分的总绝对值为 $O(1/N+1/N')$。一阶差分的总绝对值一致有界，换成极限后的求和恰为零，由两侧各自移一格相消及零点附近为零。故是强 Cauchy 列。局部一致有界和逐点强收敛保证全纯。两符号交叉项可用 (4) 分别移到两端后相减，左侧为 $2i\Im z$ 乘加权交叉项。右侧每个截断边必有一份几何衰减，故趋零。最后按 (1) 所用的极化即得 (2)。

## 频率表示

取正核 (1) 的 Hilbert 空间分解
$J^\epsilon(w,z)=V_\epsilon(w)^*V_\epsilon(z)$。可对符号 $[z,f]$ 的有限线性组合用此核作内积，商去零向量后完备化。由 (1)，$V_\epsilon(z)$ 是全纯收缩。式 (2) 表明存在固定等距映射，定义在下列向量的闭张成上，把
$$
          \mathbf1_{u>0}\, e^{i z u}\,
                   V_\epsilon(z)\sqrt a f
              \quad\longmapsto\quad W_\epsilon(z) f               \tag{5}
$$
从两份正半轴的正交和搬入 $\mathcal O$。这只是 Gram 矩阵恒等。没有把它延拓为满射，也未得 $J^\epsilon(z,z)=1$。在 [横向跃变 (3)](jump.md) 的临界面，体积因子也是 $a$，该式给的是原始相位的整份积分。式 (5) 则只对移动带保留的普通角行求和，不能以两个系数相同直接断言无逃逸。
