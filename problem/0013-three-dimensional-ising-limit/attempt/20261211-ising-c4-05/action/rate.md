# 改变板厚时法向 Fisher 信息的耗散下界

**ising-05，条件证明。** 固定一条实际磁切线。用[局部得分 (1)–(3)](score.md)、[两端配对 (1)](cross.md)、[常权平衡 (1)](balance.md)、[板厚变化 (1)–(3)](../information/gap.md)、[真面链式 (1)](../energy/chain.md)与[光滑性 (1)](smooth.md)。记 $F=J-\int R$ 为法向平移 Fisher 密度，$D=-S'$。这两个量均为正。

## 结论

所有正厚度都有
$$
   \boxed{\qquad
       -F'(t)\ \ge\ \frac{2F(t)^2}{D(t)},\qquad
       \frac1{F(t)}\ \ge\ 2\int_0^t\frac{du}{D(u)} .
   \qquad}                                                          \tag{1}
$$
若该切线有尺度律，则 $D(t)=D(1)t^{-3}$，$J(t)=3D(t)/(2t)$，故 $F(t)\le 2D(t)/t=4J(t)/3$。这与一般切线的尺度选择问题仍有距离。

更一般地，实光滑紧支 $g$，$0<a<b$，用 $W_g^0(t)$ 标出底面得分的板厚，置
$$
        A_g(t)=E[W_g^0(t)^2],\qquad
        B_g(t)=(K-R_\times)(t,\cdot)*g .
$$
则
$$
    \boxed{\qquad
       A_g(a)-A_g(b)\ \ge\ 2\int_a^b
                                  \frac{\|B_g(t)\|_{L^2(d^2x)}^2}{D(t)}\,dt .
    \qquad}                                                        \tag{2}
$$
无需 $A_g$ 的先验可微性。

## 有限分类下的型不等式

先取 $s<a$、有限局部底面分类 $C$ 和一份只读高度不超过 $s$ 的有界局部变量 $X$。对顶面 $\eta_t$ 记
$$
       u_c=E[\mathbf1_c\mid\eta_t],\quad
       v_c=E[X\mathbf1_c\mid\eta_t],\quad
       m_c=v_c/u_c,\quad
       V_C(t)=\sum_c E[v_c^2/u_c].
$$
$V_C$ 是 $X$ 投到 $(C,\eta_t)$ 的平方范数。由正距和固定片相对表，各正概率类的 $u_c$ 有正下盖。按[板厚变化 (2)](../information/gap.md)中的商求导，
$$
            -V_C'(t)=2\sum_c E\int u_c |D_y m_c|^2 M_t(dy).
$$
$D_y$ 为顶端梯度。用[顶端得分](score.md)和真面链式，
$$
 \begin{aligned}
      E[W_f^{t,C} X]&=\sum_c E[m_c L_f u_c]\\
          &=\sum_c E\int f(y) D_y m_c\,D_yu_c\,M_t(dy).
 \end{aligned}
$$
两式中使用同一顶面 $M_t$ 和同一归一。由 Cauchy，
$$
       |E[W_f^{t,C} X]|^2
       \le -\tfrac12 V_C'(t)
                \sum_c E\int f(y)^2 (D_yu_c)^2 M_t(dy)/u_c
       \le -\tfrac12 V_C'(t)D(t)\int f^2\,d^2y .                   \tag{3}
$$
末行按[面积稿 (2)–(3)](../information/area.md)的条件方差序，揭示整底面时第二因子为 $D(t)\int f^2$。这个不等式先对有限宽窗再对能量测度配对取极限，故没有在鞅极限中使用一个依分类的随机权。

取光滑紧支 $L^2$ 单位球的一枚可数稠密集 $\mathcal D$，先对 $f\in\mathcal D$ 求上确界，再在 $[a,b]$ 积分。令分类增细至整个底面，左端用[得分鞅](score.md)和 Fatou，右端两端点用条件期望强收敛。所得为
$$
   2\int_a^b\frac{\sup_{f\in\mathcal D}|E[W_f^t X]|^2}{D(t)}\,dt
        \le \|E[X\mid\xi,\eta_a]\|_2^2-\|E[X\mid\xi,\eta_b]\|_2^2 .
                                                                    \tag{4}
$$
在 (4) 中可取任意高度不超过 $s$ 的二次可积变量，用有界局部逼近和相同的 Fatou。各参数配对可取可测版本，因为有限分类和严格正高度的预测由半群给出，得分的各个配对又可从这些有限分类取限。

令 $X=W_g^0(s)$，$0<s<a$。按[中面投影 (3)](score.md)，$E[X\mid\xi,\eta_t]=W_g^0(t)$。由[两端配对 (1)](cross.md)得 $E[W_f^t X]=\int f B_g(t)\,d^2y$，$B_g(t)$ 属于平方可积空间。故 (4) 即 (2)。

## 取单位面积

取 $g_L(x)=L^{-1}\varphi(x/L)$，$\varphi$ 为实光滑紧支单位向量。由[局部得分 (1)](score.md)及 $H-R$ 的绝对二次矩，
$$
          A_{g_L}(t)=F(t)+O_t(L^{-2}).
$$
另一方面 $K-R_\times$ 绝对可积且总量为 $F(t)$，见[常权平衡 (1)](balance.md)。故
$$
              \|B_{g_L}(t)-F(t)g_L\|_2\longrightarrow0,
$$
用 $g_L$ 的每个固定平移差趋零和核的绝对可积性即可。对 (2) 用 Fatou 得
$$
              F(a)-F(b)\ge 2\int_a^b F(t)^2/D(t)\,dt .
$$
由 $D,F$ 的连续及 $F$ 光滑性给 (1) 第一式。除以 $F^2$ 后从零积分，$F(t)^{-1}\to0$ 由[单位面积范数 (2)](current.md)，得次式。
