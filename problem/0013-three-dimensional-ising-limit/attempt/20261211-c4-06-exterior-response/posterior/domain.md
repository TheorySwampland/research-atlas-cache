# 线段读数通过时间生成元后仍在二次空间

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 使用[带相位法向通量 (1)、(7)](normal.md)、[投影稿 (1)、(5)–(10)](projection.md)、[线段稿 (1)–(2)](line.md)及其候选输入。这里只用普通的真面二次空间、正时间生成元及其水平动量分解，最后一节才另用[非定常测度][average]。

## 结论

取 $r=|k|>0$，$B(k)$ 是[投影稿](projection.md)中 $H_a+2q_a$ 消去正高度以后的极限。写 $\mathfrak a_X(s)=\sup_{u>0}\min(u/s,s/u)^\delta\sqrt{u^6 b_X(u)}$，$\delta>0$ 固定充分小。存在 $\sigma>0$ 使
$$
     \boxed{\qquad
       \|\Lambda_k^{1+\sigma} B(k)\|_k
               \le C r^{1+\sigma}\mathfrak a_X(1/r).
     \qquad}                                                       \tag{1}
$$
故对所有 $0\le v\le1+\sigma$，
$$
       \|A^v B(f)\|_2^2
           \le C\int |k|^{2v}\mathfrak a_X(1/|k|)^2
                              |\widehat f(k)|^2\,\frac{d^2k}{(2\pi)^2}.
                                                                    \tag{2}
$$
先对 $H^v$ 的 $f$ 使用。特别地
$$
                             N_X(f)=A B(f)
$$
延拓为 $\dot H^1(\mathbb R^2)\to L^2(\pi_X)$ 的有界映射，在 $\dot H^1$ 中常数按零处理。对支撑分离的两枚光滑紧支实面磁窗 $\phi,\psi$ 和任意光滑紧支实面窗 $f$，
$$
  \boxed{\quad
       E[N_X(f)\xi(\phi)\xi(\psi)]
          =\iint \phi(y)\psi(z)\int_0^1 P_X(|z-y|,w)
            \partial_w^2[f((1-w)y+wz)]\,dw\,d^2y\,d^2z .
  \quad}                                                           \tag{3}
$$
这里 $P_X$ 是 t16w [磁质量的热核][single]，不再有 $a\downarrow0$ 的时间逼近。$N_X$ 与 03 端只投到给定外记录的逆质量法向导数不同，它是**整面**上的实际二次读数。

## 单层法向通量

按单位换元先取 $r=1$，省略 $X$。沿用[投影稿](projection.md)中的 $V(k,t)=J_k\Lambda_k^{1/2}U_{t,k}$，$U_t$ 为高度 $t$ 的迹点预测。记
$$
          Y(k,t)=\Lambda_k^{1/2}J_k^* V(0,t).
$$
按[带相位稿 (7)](normal.md)，它存在，且是将 $L_{\exp(-ik\cdot z)}$ 作用到位于 $(0,t)$ 的迹点预测后取动量 $k$。该迹点可用半径 $t/8$ 的有界壳代表，上确界至多 $C t^{-3}\mathfrak a(t)$。取 (1) 对应的正幂更小一些，使 $0<\sigma<\epsilon$，$\epsilon$ 表带相位稿 (1) 中的增益。则
$$
 \begin{aligned}
   \left\|(1+t\Lambda_k)^\sigma
          [Y(k,t)-(\Lambda_k+t)U_{t,k}]\right\|_k
                 &\le C t^{-3}\mathfrak a(t)t^{1+\epsilon},
                                                 &&0<t\le1,\\
   \left\|(1+t\Lambda_k)^\sigma Y(k,t)\right\|_k
                 &\le C t^{-3}\mathfrak a(t)t^{1-\epsilon},
                                                 &&t\ge1 .
 \end{aligned}                                                      \tag{4}
$$
确实把 $t$ 作长度单位后，水平动量为 $tk$，而真面水平平均的尺度因子抵消了 $L$ 的一次逆长度。小端仿射项是 $A-i\sum k_i L_{z_i}$。由[刚体转动式][frame]，迹点没有张量偏振旋转，在水平原点 $L_{z_i}U_t=t\partial_i U_t$，纤维中 $\partial_i$ 作用为 $ik_i$，给出 $+t|k|^2 U_{t,k}$。水平导数也可先在有固定余量的壳上取，再按平移相位计算。因为两个位置的差商在同一壳有二次收敛，投影到纤维可按[动量稿 (3)](momentum.md)传递。

## 在两端各留一个正幂

由[05 余项式][defect]，
$$
      D(k)=\int_0^\infty
               \big[\sinh(t) V(k,t)-t V(0,t)\big]\,dt .
$$
我们要对整份差作用 $\Lambda_k^{1/2+\sigma}J_k^*$。用迹质量谱，$0<t\le1$ 时
$$
          \|\Lambda_k^u U_{t,k}\|_k
                     \le C_u t^{-2-u}\mathfrak a(t)
                                      \qquad(0\le u\le2).
$$
例如先由 $\|U_{t/2,k}\|_k^2\le2\pi\int_t^\infty v b_X(v)dv$，再付剩余半时间的谱乘子。小端被积向量作用后的范数至多
$$
 \begin{aligned}
    &(\sinh t-t)\|\Lambda_k^{1+\sigma}U_{t,k}\|_k
       +t^2\|\Lambda_k^\sigma U_{t,k}\|_k
       +t\|\Lambda_k^\sigma[Y(k,t)-(\Lambda_k+t)U_{t,k}]\|_k\\
    &\hspace{20mm}\le C\mathfrak a(t)
                              (t^{-\sigma}+t^{-1+\epsilon-\sigma}).
 \end{aligned}                                                      \tag{5}
$$
这是以 (4) 首行控制第三项，真正花掉 $t^{-\sigma}$。若只知道通量在小频率有一次上盖，则该处会遇到临界积分。

当 $t\ge1$，按[投影稿 (7)](projection.md)的质量估计，
$$
          e^t\|\Lambda_k^{1+\sigma}U_{t,k}\|_k
                          \le C\mathfrak a(1)t^{-5/4+\delta/2}.
$$
具体平方的质量权为 $m^4\lambda^{1+2\sigma}e^{-2t\lambda}/2$，$\lambda=\sqrt{1+m^2}$。在 $m\le1$ 多出的 $\lambda$ 固定幂有界，更大的 $m$ 由指数支付。剩下一项 $t\|\Lambda_k^\sigma Y(k,t)\|_k$ 按 (4) 次行至多 $C t^{-1-\epsilon-\sigma}\mathfrak a(t)$。取 $\delta<\min(\epsilon-\sigma,1/2)$，所有上盖绝对可积，和至多 $C\mathfrak a(1)$。因为 $\Lambda_k^{1/2+\sigma}J_k^*$ 是闭算子，得
$$
       \Lambda_k B(k)=2\int_0^\infty
               [\sinh(t)\Lambda_k U_{t,k}-tY(k,t)]\,dt
                                \quad\text{于 }\operatorname{Dom}\Lambda_k^\sigma .
                                                                    \tag{6}
$$
$V$ 连续，固定谱截断后的作用强连续，去截断后在图中强可测。换回原长度单位，得到 (1)。由 $\Lambda_k\ge|k|$ 得各较低阶上盖，按水平谱反演得 (2)。最后由[线段稿 (2)](line.md)的 Abel 极限取值和 (2) 的 $v=1$ 强收敛，得 (3)。在每个固定 $k$ 上，[线段稿 (1)](line.md)也已是 $\Lambda_k B(k)$ 与磁积的普通内积。

## 一个正高度误差和凸分隔时的零值

[投影稿 (1)](projection.md)给出
$$
                  S_a(f)+2A q_a(f)=e^{-aA}N_X(f) .
$$
所以 $f$ 光滑紧支时，左边随 $a\downarrow0$ 以 $O(a^\sigma\|f\|_{\dot H^{1+\sigma}})$ 的二次误差趋于 $N_X(f)$。若 $F$ 是只读一份开面片 $D$ 的真面二次读数，则
$$
                   E[N_X(f)F]=0
      \quad\text{当 }\operatorname{supp} f
                       \text{ 与 }\overline{\operatorname{conv}}D\text{ 隔正距}.
                                                                    \tag{7}
$$
更一般地，若只与 $D$ 自身隔正距，则有
$$
                    E[N_X(f)\mid\xi_D]=-2w_D(f),
                                                                    \tag{8}
$$
$w_D$ 为 t16w [逆质量的真面外导数 (1)][boundary]，导数按高度增加方向取。

核实 (8)。对于支在 $D$ 内、各窗互隔正距的面磁积 $P$，[带相位单腿接触 (2)–(4)](frequency.md)的证明给
$$
                       \lim_{a\downarrow0}\langle S_a(f),P\rangle=0 .
$$
具体，零高度所有环带的静态项逐一为零，因为一端有 $f$。小档以 $\int\omega_s(x-u)d^2u=1$ 在第一端分片。起始密度 $f(x)\omega_s(x-u)$ 在 $s$ 单位有统一的固定阶光滑上盖，且非零时中心 $u$ 与所有磁腿仍有固定正距，$s$ 为该档尺度。因此可以直接用[逐腿接触稿的远端证明][contact]，费用 $C s^\eta a^\eta$，不用消去近腿主项。中心只在固定紧集内积分。大档按[动量稿 (6)](momentum.md)有可和范数，故可先趋零再求和。由于 $A q_a$ 与 $F$ 的外读数配对强趋 $-w_D$，而 $S_a+2Aq_a$ 已有整面强极限，得到 (8) 在这类磁积上的配对。任意面窗乘积可按 Wick 上盖删去碰撞，磁多项式在真面二次空间稠密。给定 $D$ 不必连通，取内含片穷尽即可。由[外导数的直线分隔性][boundary]，(7) 随之成立。

## 非定常平均中的三个系数

采用[仿射转动 (7)][rotation]的 $m,c_B,c_\parallel$，$\int b_X(1)dm=1$。存在 $0<c_N<\infty$，使对任意实光滑紧支面窗 $f,g$，
$$
     \boxed{\begin{aligned}
         \int E[N_X(f)N_X(g)]\,dm(X)
                       &= c_N \int \nabla f\cdot\nabla g\,d^2x,\\
         \int E[B_X(f)N_X(g)]\,dm(X)
                       &=4c_\parallel \langle f,|\mathbf P|g\rangle,\\
      c_B c_N &>16c_\parallel^2,\qquad 4c_\parallel>c_B .
     \end{aligned}}                                                 \tag{9}
$$
这里 $B_X(f)$ 表相加后的读数，$\nabla f$ 为普通水平梯度。由于 $\int \mathfrak a_X(s)^2 dm\le C_\delta$，由 (1)–(2) 及[仿射转动稿 (7)][rotation]所用伸缩换元，所有积分有意义，前两行成立。严格比较的核验如下。

在动量环 $1<|k|<2$ 内，对 $B_X(k)$ 和 $|k|^{-1}\Lambda_k B_X(k)$ 以 $dm(X)d^2k$ 作内积。范数平方和交叉项分别为 $c_B,c_N,4c_\parallel$ 乘环面积。由 $\Lambda_k\ge |k|$ 与 Cauchy 可得两项非严格比较。若其中任一取等，则存在常数 $\lambda\ge1$ 使
$$
                         \Lambda_k B_X(k)=\lambda |k| B_X(k)
$$
在环上对几乎处处 $(X,k)$ 成立。对每个固定 $X$，迹的真空谱在变量 $(k,m)$ 使用 $d^2k\,d\rho_{0,X}(m)/(2\sqrt{|k|^2+m^2})$。这份谱在 $\sqrt{|k|^2+m^2}=\lambda |k|$ 上的质量为零，因 $m>0$ 固定时相应的圆面积为零，且 $\rho_0$ 无零原子。故对几乎处处的 $(X,k)$ 和一切 $a>0$，
$$
        (T_X(k,a),D_X(k))
             =\tfrac12(\Lambda_k^{1/2}q_{a,X}(k),\Lambda_k^{1/2}B_X(k))_k=0 .
$$
可先在有理高度作谱投影再用连续性。由[投影稿 (2)](projection.md)，$D_X(k)=0$ 在这个环上几乎处处，与 $c_\parallel>0$ 冲突。故 (9) 中两项严格。这里仅需迹列的质量谱，未使用整个偶扇区无零质量。$c_N$ 还不等于高斯性陈述，(9) 只给二次配对。

**边界**　(8) 将全部外导数实现为同一份有限真面读数的条件期望，但凸分隔的零值不能直接推广到包围情形。若要接[线段选择](line.md)，仍需排除 (3) 的内段值。上游版本用法向稿 6a7b651902cc、投影稿 3890173803ff、仿射转动 c83c6edb5df6、线段稿 f4d2c9c5101e。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[defect]: ../../20261211-ising-c4-05/evolution/defect.md
[single]: ../../20261211-conformal-locality/light/single.md
[boundary]: ../../20261211-conformal-locality/shellflux/boundary.md
[contact]: ../../20261211-ising-c4-05/energy/contact.md
[average]: ../../20261211-ising-c4-05/average.md
[rotation]: rotation.md
