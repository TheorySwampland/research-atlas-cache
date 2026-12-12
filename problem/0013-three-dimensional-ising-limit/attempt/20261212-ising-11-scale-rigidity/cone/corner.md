# 四角条件互信息给模差的幂上界

Lacia，ising-11，2026-12-12 UTC。模型同[菱形稿](mean.md)。在 02 [余循环 (1)–(3)](../../20261211-ising-c4-02-entropy/cocycle.md)与[共同域 (1)](../../20261211-ising-c4-02-entropy/domain.md)（均 `d19b3b2f`）的候选输入下，将 02 [四角期望](../../20261211-ising-c4-02-entropy/seam/weak.md)（`d1fd14a0`）改为有正幂的误差界。不要求某一张给定表的条件互信息已趋零。

## 条件及结论

四个真空标准代数满足 $M_{00}\subset M_{10}\subset M_{11}$ 和 $M_{00}\subset M_{01}\subset M_{11}$，$\Omega$ 表真空。固定 $\rho>0$，要求 $M_{00}$ 与 $M_{11}'$ 各含一枚半径 $2\rho$ 的标准朝向小菱形代数，中心留在给定紧集。取
$$
     \xi=\sum_j e^{-\tau_j H}U(y_j)A_j\Omega ,
$$
其中和有限，$\tau_j>0$，每个 $A_j$ 是半径小于 $\rho$ 的标准朝向小菱形内有界元。令四角矩阵表为
$$
  B_l,\quad X_l B_l,\quad B_l Y_l,\quad X_l B_l Y_l ,
$$
三个矩阵因子共同张量表示，各角满足 02 余循环稿的内含和有界强星逼近，写 $d=\liminf_l I_\omega(X_l:Y_l\mid B_l)$。$K_{ij}=-(2\pi)^{-1}\log\Delta_{ij}$。则有 $C<\infty$ 和 $0<\gamma<1$，使
$$
  \boxed{\quad
  |\langle\xi,(K_{11}+K_{00}-K_{10}-K_{01})\xi\rangle|
                   \le C\min(1,d^\gamma).\quad}                     \tag{1}
$$
常数只用共同内外几何和波的表示参数。在内外菱形中心、$y_j$ 及 $A_j$ 的定位中心留在紧集、$\tau_j$ 留在正紧段、项数及算子范数有界的表上可统一。$\gamma$ 的明确选择见 (2) 和末段。如需无界自伴局部波，先对谱截断逐份使用，不能宣称常数对截断一致。

## 同时取得内外有界代表

对每个 $0<\delta<1$ 能取 $a\in M_{00}$、$b\in M_{11}'$，使
$$
   \max(\|\xi-a\Omega\|,\|\xi-b\Omega\|)\le\delta,
   \quad \|a\|+\|b\|\le C\delta^{-m},\qquad
                  m=(1-\vartheta)/\vartheta .                     \tag{2}
$$
其中 $0<\vartheta<1$ 取下述调和测度的共同下界。以 $M_{00}$ 为例。对任一向量 $\zeta$，置
$$
        p(\zeta)=\sup_{A\in M_{00},\ \|A\|\le1}
                                  |\langle\zeta,A\Omega\rangle|.
$$
对每个局部波，按 02 共同域证明取三个未来类时基矢 $u_i$，和为 $e_0$。在三份上半平面中，函数
$$
  \left\langle\zeta,\prod_{i=1}^3 U(\rho z_i u_i) A_j\Omega\right\rangle
$$
有界于 $\|A_j\|\|\zeta\|$，实边界上在一枚固定边长的实长方体内至多 $\|A_j\|p(\zeta)$。这里将 $A_j$ 所在菱形的中心移到共同内菱形中心，小菱形尺寸的余量用于三个方向的实长方体。依次用两常数定理，在 $\rho\sum z_i u_i=y_j+i\tau_j e_0$ 处得到
$$
            |\langle\zeta,\xi\rangle|
                   \le C\|\zeta\|^{1-\vartheta}p(\zeta)^\vartheta .
$$
$\vartheta$ 取各项所用的三个实区间调和测度乘积的统一正下界，外部也取相同或更小下界。几何和虚时间的紧性保证此值为正。Young 不等式把右边上盖为 $\delta\|\zeta\|+C'\delta^{-m}p(\zeta)$。由实分离定理，$\xi$ 属于半径 $\delta$ 的闭球加 $M_{00}$ 中范数至多 $C'\delta^{-m}$ 的元作用于 $\Omega$ 所得集合。两集合均弱紧，第二个集合平衡，故支撑函数恰为所写上盖。外部同理，得到 (2)。

## 余循环的第一阶消去

以子列实现有限的 $d$，否则用共同域粗界。取 $a_l\in B_l$ 强星逼近 $a$，范数至多 $C\delta^{-m}$，可用连续矩阵截断。固定 $0<h<1/4$，在 $[h,2h]$ 按均匀概率平均，记为 $\mathbb E_t$。用 02 余循环稿的两酉 $U_l(t),V_l(t)$，令 $d_l=I_\omega(X_l:Y_l\mid B_l)$，则
$$
   \epsilon_l(t)=\|(U_l(t)-V_l(t))\Omega\|,\qquad
   \mathbb E_t\epsilon_l(t)\le C\sqrt{h d_l},\qquad
   \|(U_l(t)-V_l(t))\xi\|\le2\delta+C\delta^{-m}\epsilon_l(t).
                                                                    \tag{3}
$$
前一界由该稿 (1) 和 Cauchy，后一界因 $b$ 与两酉对易。

设 $x_{ij}=\sigma_{ij,l}^t(a_l)\Omega$，$z_{ij}=\Delta_{ij}^{it}\xi$。固定 $h,\delta$ 先送 $l\to\infty$，由模图收敛和有界收敛，
$$
     \limsup_l\mathbb E_t\|x_{ij}-z_{ij}\|\le\delta .
$$
此处 $\|x_{ij}\|=\|a_l\Omega\|$ 一致有界，界可取与 $\delta$ 无关。按 02 余循环的有限矩阵计算，
$$
   |\langle U_l x_{11},V_l x_{01}\rangle-
                         \langle x_{10},x_{00}\rangle|
                       \le C\delta^{-2m}\epsilon_l(t).
$$
先把四份 $x$ 换成 $z$，平均后损失上极限至多 $C\delta$。再写 $z_{ij}=\xi+r_{ij}$，由共同模谱尾 $\|r_{ij}\|\le Ch$。将 $\langle U_l z_{11},V_l z_{01}\rangle$ 换成 $\langle z_{11},z_{01}\rangle$ 时，零次和一次项的误差至多 $C\|(U_l-V_l)\xi\|$。例如第一槽是 $r_{11}$ 而第二槽是 $\xi$，可在后一槽内把 $V_l\xi$ 换成 $U_l\xi$ 再消酉。二次项只付 $Ch^2$。因此
$$
    \left|\mathbb E_t(
        \langle z_{11},z_{01}\rangle-\langle z_{10},z_{00}\rangle)\right|
       \le C(\delta+h^2+\delta^{-2m}\sqrt{hd}).
$$
四份 $\xi$ 的模生成元二阶矩一致有限，括号在一阶上恰为 (1) 中未取绝对值的读数乘 $2\pi i t$，余项 $O(h^2)$。除以 $\mathbb E_t t=3h/2$，得到
$$
       |\langle\xi,(K_{11}+K_{00}-K_{10}-K_{01})\xi\rangle|
             \le C(h+\delta/h+\delta^{-2m}\sqrt{d/h}).
$$
取 $\delta=h^2$，$h=d^{1/(8m+3)}$，在 $d$ 充分小时得 (1) 的 $\gamma=1/(8m+3)$。$d=0$ 时送 $h\downarrow0$，大 $d$ 用共同谱粗界。此证明未对任何依赖 $l$ 的四角链逐层相乘。
