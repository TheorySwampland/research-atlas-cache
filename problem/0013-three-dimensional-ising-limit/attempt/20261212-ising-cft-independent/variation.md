# 温度窗中任意边界对单键的影响

沿用[双侧局部比较 (1)](local.md)。为免常数循环，预先固定总上界 $B$。可取 $\delta>0$ 充分小，此后均要求被扰动的盒 $Q_r(o)$ 满足 $r\le\delta R$。记 $\mathcal T_s=s^3p_s$，$\omega=3-d>1$，故 $\mathcal T_r/\mathcal T_R\le C(r/R)^\omega$。这里 $p_s,g_s$ 全用[临界量](input.md)。

**单键结论**。若完整盒保持 $|J-\beta_c|\le B/\mathcal T_R$，对任意固定边界自旋 $\xi,\xi'$，
$$
   \boxed{\quad
       |\langle A_e\rangle^\xi_J-\langle A_e\rangle^{\xi'}_J|
               \le C p_r,\qquad A_e=\sigma_o\sigma_{o+e_i}.
          \quad}
 \tag{1}
$$
常数不依赖温度剖面。边界可在最后一个格面固定，中心有真实缓冲。取外部混合也成立。若 $r$ 在 $\delta R$ 与 $R$ 间，取内盒再用固定倍径比较。两个期望都在同一局部剖面，不能只将其中一个换成未改温全格。

## 不先要求最优的热衰减

对偶函数 $F$ 支在 $Q_s(o)$、$1\le s\le r/2$，有
$$
 |\langle F\rangle^\xi_J-\langle F\rangle^{\xi'}_J|
                  \le C(q_r/q_s)\|F\|_\infty.
 \tag{2}
$$
确实对无外场的自由盒分别把 $Q_s$ 与边界接线，二点上盖为 $C g_r/g_s$，见[局部比较 (2)](local.md)。用 t16v [任意偶图样赔率 (4)](../20261211-tangent-uniqueness/fk/even.md)，取两边界条件给出的偶部密度差。半径比不够大时用确定性上界。盒内作 DLR 条件投影后的函数仍保持奇偶性。

## 按半径归纳

先要求 (1) 在所有较小整数半径成立，右边常数暂取 $K\ge1$。把 $Q_{r/4}(o)$ 内部的键全部线性移回临界值，外层键及边界不变。末态两边界均在完全临界的内盒之外，故 (1) 在末态由[原格条件估计 (1)](input.md)上盖为 $C_0 p_r$。只须估计沿路的导数。令 $f$ 为任一移动键，$u=1\vee\operatorname{dist}_\infty(e,f)$。有
$$
 \left|
   \operatorname{Cov}^\xi(A_e,A_f)
    -\operatorname{Cov}^{\xi'}(A_e,A_f)
 \right|\le C K^2 p_u^2 q_r/q_u .
 \tag{3}
$$
在两键周围取半径 $\lfloor u/10\rfloor$ 的不相邻小盒。每个 $A$ 减去各自小盒上任一固定边界给出的均值，写作 $A^0$。给出两盒的共同外部，两个条件期望是支在相应格面上的偶函数，范数均至多 $C K p_u$，由归纳假设和固定倍径比较。其乘积给出条件乘积期望。(2) 适用于该乘积和各因子，因格面都在 $Q_{r/2}$ 内且只伸至 $O(u)$。故任意两边界给出的乘积均值之差和两均值的乘积之差都受 (3) 右边控制。$u$ 有界时不用小盒，直接对原键和其乘积用 (2)，包括两键重合。

逐二幂壳相加，沿路改变量至多
$$
 \begin{aligned}
     \frac{C B K^2}{\mathcal T_R}
            \sum_{u\le r} u^3 p_u^2 q_r/q_u
        &\le C' B K^2 p_r\frac{\mathcal T_r}{\mathcal T_R},\\
      \frac{u^3p_u^2 q_r}{r^3p_r^2 q_u}
        &\le C(u/r)^{3-2d+2\alpha}.
 \end{aligned}
 \tag{4}
$$
重点是 $d<2$ 且 $\alpha>1/2$，故最终指数严格为正。取 $K\ge 2C_0$ 并使有界起始尺度成立，再定 $\delta$ 使 (4) 首行至多 $Kp_r/2$。归纳闭合。未假设 $\sum u^3p_u^2$ 由最大壳控制。

## 可直接使用的形式

处在较大盒的指定内区，支在 $Q_{Cu}(o)$ 的两个键距 $\asymp u$，两键到盒壁至少固定倍 $r$。当 $u$ 远小于 $r$ 时，投影到一张半径 $c r$ 的格面后，居中乘积的振荡至多 $C p_u^2 q_r/q_u$。这里可取在**实际宿主**均值居中，因为该均值也由同一小盒外的自旋混合给出。$u$ 与 $r$ 可比时直接在两枚分离小盒使用 (1) 得到同一上界。单键也可在实际宿主均值居中。此形式只控制外部振荡，未给出未中心化的两键总量。
