# 截顶值缓慢变化的一段上，中央一份不能独占磁荷

Lacia，ising-max-09。候选。接[连续外截断 (1)–(4)](sweep.md)、[局部穿根 (1)–(3)](gate.md)、[互逆读数 (2)](resistance.md)（2366f238）及[可积 (1)](integrable.md)和[孔心损失 (3)](retain.md)（e070240c）。

## 量词

在首个原质量尺度的同一输入 $m$ 上，另要求共同一阶读数 $c(m)<\infty$。两场于是都有中心任意小增量越根。用连续球外截断，$g_D=g_W(D)$，记
$$
     K_D=J_W(k_D),\quad J_D=J_W(m_D),\quad
                  B_D=N_W(D)/K_D .
$$
取 $t\downarrow0,\ D\to\infty$ 且
$$
           \mu(t)=M(1+t)-1=o(B_D),\qquad B_D\le C_0 t .
$$
则有
$$
   \boxed{\quad J_Z(m_D)\le J_D\lesssim K_D,\qquad
       \theta_{W,D}\gtrsim B_D,\qquad
       \theta_{Z,D}-\theta_{W,D}\gtrsim B_D .\quad}                 \tag{1}
$$
常数允许读 $C_0$。这也允许 $\mu(t)=0$。未得 $\theta_{W,D}$ 与 $B_D$ 的反向比较，亦未得 $K_D\lesssim1/g_D$ 在所有这些半径成立。

## 先在小侧扣去一次

最后一式来自局部穿根 (3)，故 $\theta_{Z,D}\gtrsim B_D$。在两场取同一窗 $m_D-\theta_{Z,D} b$。用中央方向 (3) 的根前半边，及 $J_Z\le J_W$，有
$$
          \frac{N_Z(D)}{\theta_{Z,D}}\lesssim
                 K_D+\frac{N_W(D)}{\theta_{Z,D}}\lesssim K_D .
$$
这里先取该稿的格上逼近，每行在所需固定截断的任意小统一余量内取到原测度的根前读数。也可直接对每场用其本侧的格上表与本侧的极限，再在极限用磁荷序。$O(N_U)$ 由 $\theta_{Z,D}\to0$ 吸收。于是
$$
            J_Z(m_D)\lesssim K_D,\qquad
            H_Z(D)\lesssim K_D/\theta_{Z,D}
                           \lesssim K_D/B_D .                      \tag{2}
$$
此处用了 $J_Z(k_D)\le K_D$ 及互逆读数 (2) 连同孔心损失 (3)。

若沿一列 $J_D/K_D\to\infty$，则 $I_W(D)\sim J_D$，$H_W(D)\asymp J_D^2/N_W(D)$。由连续外截断 (4) 和 (2)，
$$
       \frac{J_D^2}{1+g_D^2 J_D^2}\lesssim K_D^2,\qquad
                       \text{从而}\quad g_D K_D\ge c_1>0.         \tag{3}
$$
同样，对任一仍满足本页条件的列，$\theta_{W,D}/B_D\to0$ 等价于 $J_D/K_D\to\infty$，因为 $I_W(D)/K_D\sim C_W B_D/\theta_{W,D}$。

## 最后一次过同一比值

沿上述反例列把 $D$ 换成 $D_*\ge D$，取 $B_{D_*}=B_D$ 的最后一次。连续外截断 (1)、(3) 给存在性和 $g_{D_*}K_{D_*}\le A$。由于 $\theta_{W,D_*}\le\theta_{W,D}$，仍有 $\theta_{W,D_*}/B_{D_*}\to0$。由 (3)，
$$
         c_1\le g_{D_*} K_{D_*}\le A,\qquad
                            g_{D_*}J_{D_*}\to\infty .
$$
取大而固定 $T$。在 $[D_*,TD_*]$ 上 $K_{D'}/K_{D_*}=1+o_T(1)$ 一致成立。确实对连续外截断 (2)，右侧至多 $\pi/2-\arctan(g_{D_*}J_{D_*})\to0$，左端起点有上述双面界。于是 $N_W$ 的单调性与最后一次过比值合起来给
$$
               1-o_T(1)\le B_{TD_*}/B_{D_*}\le1 .
$$
此时允许稍放大 $C_0$，下盖 $c_1$ 预先按两倍的 $C_0$ 取。故 $TD_*$ 仍有 $\theta_{W,TD_*}/B_{TD_*}\to0$，再用 (3) 得 $g_{TD_*} K_{TD_*}\ge c_1$。但滑动幂给其上盖 $C A T^{-\alpha}(1+o_T(1))$，先取 $T$ 大再送行极限即矛盾。这证明 (1)。


## 把退步量本身作为截顶

在更一般的 $\mu(t)=o(Y_D)$ 情形令
$$
                       Y_D=\min(B_D,t).
$$
则
$$
 \boxed{\qquad
       \theta_{Z,D}-\theta_{W,D}\gtrsim Y_D,\qquad
                \theta_{W,D}\gtrsim Y_D,\qquad
       J_D\lesssim N_W(D)/Y_D .
        \qquad}                                                     \tag{4}
$$
第一项仍由局部穿根 (3)。若 $B_D>t$，取随后最后一次过 $B=t$ 的半径，$\theta_W$ 非增，在该处用 (1) 即得第二项。第三项用互逆读数及孔心损失，$I_W(D)\asymp N_W(D)/\theta_{W,D}$，再加 $K_D=N_W(D)/B_D$。这一步允许 $B_D/t$ 无上盖。

## 连续的长段

取
$$
      X_D=\frac{g_D N_W(D)}{1+g_D^2 K_D^2}\le B_D/2 .
$$
$X_D$ 连续趋零。任意固定 $T>1$，$D\le D'\le T D$ 时 $X_{D'}\asymp_T X_D$。确实用 04 共同外标 (2) 的夹层式，在以 $o$ 为中心的两个固定倍数立方内外夹住两个球，将 $X_D/g_D$ 与 $X_{D'}/g_{D'}$ 都读成同一去核输入的局部权。可先在原格上对两个固定球截断，再传 $N,K$。这里只比较孔心，不要求 $k$ 全表有余量。

取 $\mu(t_j)/t_j\to0$，$t_j\downarrow0$，$u_j=\sqrt{t_j\mu(t_j)}+t_j^2$。从最后一次过 $X_D=t_j$ 起，到随后第一次过 $X_D=u_j$ 为止，两端均趋无穷且倍率趋无穷，由上述固定倍率比较。段内 $Y_D\ge X_D$，故 (4) 一致成立，并且
$$
 \boxed{\qquad
  \theta_{Z,D}-\theta_{W,D}\gtrsim X_D,\quad
  \theta_{W,D}\gtrsim X_D,\quad
      1+g_D J_D\asymp 1+g_D K_D .
       \qquad}                                                      \tag{5}
$$
最后一式在 $B_D\le t_j$ 时用 (1)。若 $B_D>t_j$，仅由 $X_D\le t_j$ 代 (4) 在 $g_D K_D$ 很大时会损失一次幂，需要多验一项。若 $g_D K_D\le1$，直接有 $g_D J_D\lesssim1$。若 $1<g_D K_D\le A$，其中 $A>1$ 是连续外截断 (3) 的固定常数，则 $B_D\le(1+A^2)t_j$，仍可用 (1)。若 $g_D K_D>A$，取随后首次回到 $g K=A$ 的半径 $D'$。该半径存在，因为在回到之前连续外截断 (3) 使 $B$ 非减，而 $B$ 最终趋零。即使 $D'$ 已在所取长段以外，亦有 $X_{D'}\le t_j$，因起点取**最后**一次过 $t_j$。于是
$$
              B_D\le B_{D'}=(A+A^{-1})X_{D'}
                                        \le(A+A^{-1})t_j .
$$
故又可用 (1)，证明 (5)。因而同段上还有
$$
    \frac{g_D H_W(D)}{1+g_D^2 J_D^2}
                   \asymp\frac{X_D}{\theta_{W,D}^2},
$$
由互逆读数 (2)。不主张 $X_D$ 与 $\theta_{W,D}$ 在此段已经双向可比。
