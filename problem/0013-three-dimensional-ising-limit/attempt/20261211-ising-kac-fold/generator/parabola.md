# 移动的自旋乘积窗可宽到平方根

Lacia，t16x。题定最近邻、单位耦合、精确临界、零场无限体积自由态。采用 t16w [角窗等于慢纵窗 (1)–(2)][radon]、[无自旋上盖 (1) 及原长度的约化][order]、[慢纵窗 (1)–(2)][slow]、05 [长窗 (1)][null]、t16v [反向旋转 (4)][drift]以及各自候选输入。允许实际切线逐项变化或用这些输入所允许的共同直积分。$M$ 是质量，$S$ 是整数静止自旋，$J=MS$，$\Lambda^2=\mu(x^2)$ 是内部真长度平方。先把 $J$ 的方向选成反向旋转稿的号，换号不改结论。

## 结论

对任意普通范数一致有界、$M_i,\Lambda_i$ 两个高端谱都紧的内部向量列 $h_i$，任意 $|p_i|\to\infty$ 及固定 $C<\infty$，
$$
        \boxed{\qquad
      \left\|\mathbf1_{\{|J_i-p_i|\le C\sqrt{|p_i|}\}} h_i\right\|
                             \longrightarrow0 .
              \qquad}                                               \tag{1}
$$
只要求两种上端谱尾分别可一致去掉，无需有共同的图矩，不要求 $J_i$ 与长度对易。结论对超滤极限同样成立。亦可只假定质量谱紧并在其超积中有可见总量一、有限绝对一阶矩及质心零。特别 (1) 适用于 t16w [远参考波 (5)][far] 的所有固定紧支连续长度切片，先用光滑切片及该稿的范数上盖，再作普通范数逼近。

## 移动中心后的角作用

取自由超滤子，令 $N_i\to\infty$，$p_i/N_i^2\to c\ne0$。在质量上端紧的内部超积 $\mathcal K$ 中置
$$
          T_i=(J_i-p_i)/N_i,\qquad
   \mathcal K_c=\{h=[h_i]\in\mathcal K:
            \lim_{L\to\infty}\lim_\omega
                 \|\mathbf1_{|T_i|>L}h_i\|=0\}.
$$
这里 $c$ 只标记移动中心，$\mathcal K_c$ 暂无长度条件。$T$ 表 $T_i$ 在该空间的极限演算，$e^{isT}$ 强连续。按 $2ab=k^2+M^2$，$Y=i\partial_k$，外波空间 $\mathcal H_e=L^2(db\,dk/b)$，在普通外波张量质量紧的部分
$$
                   H_g=b\,\mu_*(g(Y+x)),
             \qquad g\in C_0(\mathbb R).
$$
$\mu_*$ 是原列有界连续紧支内部位置乘子的极限，允许总量亏损。它们在 $\mathcal K$ 上强对易，因光滑乘子保质量谱紧，见原长度约化稿。上式在任意正紧 $b$ 带上成立。沿 $Y$ 作简单函数逼近即可知 $H_g$ 将普通外波张量 $\mathcal K$ 送到同一空间。此时没有说它保持 $\mathcal K_c$。

写 $U_i(\theta)$ 为 t16w 角窗稿的反向零旋转酉，定义
$$
       B_i(t)=U_i(t/N_i)\exp(-it p_i/(N_i b)).
$$
在 $b=0$ 相位取一。它对 $H_g$ 的共轭与 $U_i(t/N_i)$ 完全相同，因为 $b$ 与 $H_g$ 对易。在 $\mathcal R=\mathcal H_e\otimes\mathcal K_c$ 中有
$$
       \boxed{\quad
       [B_i(t)]\big|_{\mathcal R}
           =B(t)=\exp\left(itT/b-\frac{ic t^2 k}{2b^2}\right).
              \quad}                                                \tag{2}
$$
允许 $t_i\to t$。注意右边整体没有按 $t$ 的群律。

确实在输出坐标 $(b,k,M)$ 上令
$$
  \theta=t/N_i,\quad b_\theta=b-\theta k+\theta^2 a/2,\quad
  k_\theta=k-\theta a,\qquad
  \Phi_\theta=\int_0^\theta\frac{du}{b-u k+u^2a/2}.
$$
按 t16v 反向旋转 (4)，作用为在 $(b_\theta,k_\theta)$ 读外波，乘的相位角为
$$
       (J_i-p_i)\Phi_\theta+p_i(\Phi_\theta-\theta/b_\theta).
$$
在正紧 $b$、有界 $k,M$ 带上，$N_i\Phi_\theta\to t/b$，而第二项趋 $-ct^2 k/(2b^2)$，均在 $t$ 的任意固定紧段上含前两阶导数。先用固定紧支光滑外波、质量及 $T_i$ 的共同有界截断，即得 (2)，再用酉性撤限。极限是到 $\mathcal R$ 自身的酉，故伴随也有同样的变参连续性。能量紧空间中的这两份酉都保持该空间，因实群元在紧集且附加相位与物理能量对易。

另有单侧结论。若 $v_i$ 代表普通外波张量 $\mathcal K$ 中的任一向量，则
$$
        \left[\int w(t)B_i(t)v_i\,dt\right]\in\mathcal R
                                    \qquad(w\in L^1_c(\mathbb R)).
                                                                    \tag{3}
$$
取光滑紧支 $w$ 及前段同一外紧带、共同质量上截。对 $|T_i|\le L$ 用前段计算，带内可沿 $t$ 一致积分。对 $|T_i|>L$，完整相位的一阶导数模至少 $c_0|T_i|-C_0$，二阶导数至多 $C_0(1+|T_i|)$。支撑仍在共同紧片，按 $t$ 积分分部一次得 $O(1/L)$ 的普通范数上盖乘内波范数。这里须保留 $T_i N_i\Phi_\theta$，在高端不先用它的线性近似。送 $L\to\infty$，再作普通外波及 $L^1$ 逼近即证 (3)。

## 压缩与约化

用 $\rho_0(d\xi,dy)$ 表慢纵窗稿 (2) 的实验室测度，$\xi=v/N_i$，$y$ 为横位置。其总量至多 $b$，与 $b,H_g$ 强对易，且对非负 $g\in C_0$ 有 $\rho_0(g(y))\le H_g$。在每个有界 $b$ 带上有
$$
 \boxed{\begin{aligned}
       &\mathcal R\text{ 约化 }\rho_0(F),H_g,\\
       &\rho_0(g(y-t\xi))\big|_{\mathcal R}
                  = B(t) H_g\big|_{\mathcal R} B(t)^*
                            \qquad(t\in\mathbb R).
 \end{aligned}}                                                     \tag{4}
$$

先取 $w$ 光滑紧支、$\widehat g$ 光滑紧支在非零频率，按 t16w 角窗稿 (1)，$\rho_0(\int w(t)g(y-t\xi)dt)$ 是原列
$$
               \int w(t) B_i(t) H_{i,g} B_i(t)^*dt
$$
在共同物理能带间的极限。取 $\mathcal R$ 中共同能带输入。$B_i(t)^*$ 作用后按 (2) 有一致的 $t$ 连续模，保持在稍大共同能带，故可在积分中作有限小段常值逼近。$H_{i,g}$ 对此带有共同范数上盖，且每份常值的像在普通外波张量 $\mathcal K$ 中。于是 (3) 给整个积分的超积向量在 $\mathcal R$ 内。取共同能带上的双槽公式已足够，因为像向量能量紧。伴随用同一论证，得约化。再只在 $\mathcal R$ 的双槽上取极限，由 (2) 得 $B(t)(P_{\mathcal R}H_gP_{\mathcal R})B(t)^*$ 的相应平均。

令 $w$ 缩到任一点，左侧用有限测度的有界收敛，右侧用强连续性。按 Fourier 一次范数去掉横频离零和高端限制，再按一致范数取 $C_0$。这些方向确定全部二元有限测度，因为 $(q,-qt)$ 覆盖 $q\ne0$，再用特征函数的连续性。故所有 $\rho_0(F)$ 都被约化。取 $t=0$ 得 $H_g-\rho_0(g(y))$ 在 $\mathcal R$ 上压缩为零，对非负 $g$ 它本身非负，遂消去这整个子空间，得到 (4)。上述取共同能带输入不失一般性，$\mathcal R$ 先限 $b,k,M$ 的固定紧段再作张量逼近即可，物理能量截断本身在该空间上约化。这里没有用带外的转动连续性，也不必把纵坐标两端添进测度。

## 内部抛物线

(4) 在 $b,Y$ 表示上给出 $\mathcal K_c$ 约化 $\mu_*(f)$。可先将 $Y$ 限于小区间，对 $f(Y+x)$ 取一致极限，得固定 $f(x)$ 的约化。令 $\mu$ 是这份限制。存在内部交换正算子值测度 $\rho(d\zeta,dx)$，$\rho(1)\le1$，使
$$
 \boxed{\quad
     e^{isT}\mu(f)e^{-isT}
                  =\rho\left(f(x-s\zeta+c s^2/2)\right)
                              \quad(s\in\mathbb R).
       \quad}                                                       \tag{5}
$$
这里 $\zeta=b\xi$，$x=y-Y$，$f$ 可取有界 Borel 函数。

给出外变量的消去。$B(t)$ 的 $k$ 相位把 $Y$ 共轭到 $Y-ct^2/(2b^2)$，故 (4) 右端在 $b,Y$ 上是乘法。由同一方向唯一性，$\rho_0$ 的限制与 $b,Y$ 各自的有界演算对易。于是可在 $b$ 正紧带把 $\rho_0/b$ 换到 $(\zeta,x)$ 上，先用 $b,Y$ 的简单函数。具体对方向 $x-s\zeta$，在 (4) 取 $t=sb$ 并扣去 $Y$ 的平移，可在两份外变量的紧谱段以有限分片实现。左端先对有界 $\xi,y$ 作一致逼近，再用有限测度撤尾；右端按 (2) 的 $T$ 谱截断及强连续性。所得读数为
$$
       1\otimes e^{isT}\mu(f(\,\cdot-cs^2/2))e^{-isT}.
$$
因而此换元后的整份测度是外部恒等张量内部测度，可用普通外波单位向量取出 $\rho$，再用各方向唯一性恢复。严格地作换元时，对每个固定双槽可先将与 $\rho_0$ 对易的外投影和 $\rho_0$ 合为一份正算子值测度，矩形上取二者的乘积。对角槽由有限正测度的通常扩张，双槽再极化。于是上述有界函数代入只用有界收敛。换回平移即得 (5)。

由慢纵窗稿 (2)，$\rho_0(F)$ 与所有 $H_g$ 对易。故 (5) 的每个左端与所有 $\mu(g)$ 对易。再用 $e^{isT}$ 的真实群律，把任两枚左端同时共轭到其中一枚在零，即得两两对易。方向唯一性遂给 $\rho$ 的全部读数两两对易。对有界 Borel 测试沿用有限测度和单调类。

## 三个质心条件

在 $\mathcal K_c$ 上按共同交换谱读 $\rho$，逐点是次概率。只用可数个 $s$ 和有界连续窗时，可将正可分函数代数的谱表示逐点取出这些测度，再以单调极限读绝对矩。令
$$
       E=\mathbf1_{\{\mu(1)=1,\ \mu(|x|)<\infty,\ \mu(x)=0\}},
                    \qquad E_s=e^{isT}E e^{-isT}.
$$
由 (5) 它们两两对易。对每个固定 $s\ne0$，有 $E E_s E_{2s}=0$。事实上若 $E,E_s$ 同时取一，$x$ 与 $x-s\zeta+cs^2/2$ 都绝对可积，从而 $\zeta$ 也绝对可积。令 $m=\rho(\zeta)$，后两份质心条件便要求
$$
                  -s m+cs^2/2=0,\qquad -2s m+2cs^2=0 ,
$$
与 $c\ne0$ 矛盾。令 $s$ 沿一列正数下降到零，由强连续性必有 $E=0$。

回到 $\mathcal K$。真长度谱紧列有可见总量一及质心零，这是在 $\Lambda_i\le L$ 上先用 $|x|>D$ 的尾一阶矩至多 $L^2/D$，再穷尽 $L$。因 $\mathcal K_c$ 约化有界横读数，它的投影也保持上述事件。故这些列在 $\mathcal K_c$ 上的投影必为零。取 $N_i=\sqrt{|p_i|}$，沿超滤固定 $p_i$ 的号，得 (1)。没有从此结论排除跨越许多此类窗口的分散逃逸。

[radon]: ../../20261211-conformal-locality/disk/radon.md
[order]: ../../20261211-conformal-locality/disk/order.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md
[null]: ../../20261211-ising-c4-05/action/null.md
[drift]: ../../20261211-tangent-uniqueness/harnack/rotation/drift.md
[far]: ../../20261211-conformal-locality/marginal/far.md
